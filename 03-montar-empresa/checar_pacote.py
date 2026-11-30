"""Olha um pacote de empresa do Paperclip antes do import e diz se ele pode virar a cópia de estudo.

Uso, de dentro da pasta da aula:  python3 checar_pacote.py pacote-escola-estudo

Só lê os arquivos; não fala com o Paperclip nem com a internet. Procura cinco coisas:
  estrutura   COMPANY.md, .paperclip.yaml e uma pasta agents/<slug>/AGENTS.md para cada agente
              do .paperclip.yaml; cada chefe (reportsTo) existe no pacote; só o CEO fica sem chefe
  segredo     chave escrita no pacote (sk-ant-..., sk-...) ou variável *_KEY, *_TOKEN, *_SECRET,
              *_PASSWORD com valor no .paperclip.yaml
  contato     e-mail que não termina em .exemplo: é alguém de verdade
  rotina      rotina do pacote que não está "paused"
  aprovacao   requireBoardApprovalForNewAgents diferente de true: agente novo entraria sem o board

No fim imprime a impressão digital do pacote: um SHA-256 de todos os arquivos, em ordem de nome.
Quebra de linha do Windows (CRLF) conta como LF, para dar o mesmo número em qualquer sistema.
Sai com 0 quando não acha problema, 1 quando acha e 2 quando a pasta não existe.
Usa só o que vem com o Python 3.
"""
import hashlib
import re
import sys
from pathlib import Path

CHAVE = re.compile(r'sk-ant-[A-Za-z0-9_-]+|\bsk-[A-Za-z0-9]{20,}')
VAR_SECRETA = re.compile(r'^\s*([A-Z][A-Z0-9_]*(?:KEY|TOKEN|SECRET|PASSWORD)[A-Z0-9_]*)\s*:\s*(\S.*)$')
EMAIL = re.compile(r'[\w.+-]+@([\w-]+(?:\.[\w-]+)+)')
IGNORAR = {'.DS_Store'}


def arquivos(pasta):
    return sorted((p for p in pasta.rglob('*') if p.is_file() and p.name not in IGNORAR),
                  key=lambda p: p.relative_to(pasta).as_posix())


def impressao_digital(pasta):
    h = hashlib.sha256()
    for p in arquivos(pasta):
        h.update(p.relative_to(pasta).as_posix().encode('utf-8') + b'\0')
        h.update(p.read_bytes().replace(b'\r\n', b'\n') + b'\0')
    return h.hexdigest()


def bloco(linhas, chave):
    """Linhas do bloco de primeiro nível `chave:` do .paperclip.yaml, com o número de cada uma."""
    dentro, saida = False, []
    for n, linha in enumerate(linhas, 1):
        if re.match(r'^\S', linha):
            dentro = linha.split('#')[0].strip() == chave + ':'
            continue
        if dentro:
            saida.append((n, linha))
    return saida


def frontmatter(texto):
    m = re.match(r'^---\n([\s\S]*?)\n---\n', texto.replace('\r\n', '\n'))
    campos = {}
    for linha in (m.group(1).splitlines() if m else []):
        if re.match(r'^[A-Za-z]\w*:', linha):
            k, v = linha.split(':', 1)
            campos[k.strip()] = v.strip().strip('"')
    return campos


def checar(pasta):
    problemas = []

    def achou(tipo, onde, msg):
        problemas.append(f'{tipo:<10} {onde}: {msg}')

    yaml_p, company_p = pasta / '.paperclip.yaml', pasta / 'COMPANY.md'
    if not company_p.is_file():
        achou('estrutura', 'COMPANY.md', 'arquivo não existe')
    if not yaml_p.is_file():
        achou('estrutura', '.paperclip.yaml', 'arquivo não existe')
        return problemas
    linhas = yaml_p.read_text(encoding='utf-8').replace('\r\n', '\n').splitlines()

    agentes = {}
    for n, linha in bloco(linhas, 'agents'):
        m = re.match(r'^  ([a-z0-9][a-z0-9-]*):\s*$', linha)
        if m:
            agentes[m.group(1)] = None
        m = re.match(r'^    role:\s*"?(\w+)"?', linha)
        if m and agentes:
            agentes[list(agentes)[-1]] = m.group(1)
    if not agentes:
        achou('estrutura', '.paperclip.yaml', 'nenhum agente no bloco agents')
    pastas = {p.parent.name for p in (pasta / 'agents').glob('*/AGENTS.md')}
    for slug in sorted(set(agentes) - pastas):
        achou('estrutura', f'agents/{slug}/AGENTS.md', 'agente do .paperclip.yaml sem pasta')
    for slug in sorted(pastas - set(agentes)):
        achou('estrutura', f'agents/{slug}/AGENTS.md', 'pasta de agente que o .paperclip.yaml não lista')
    for slug in sorted(pastas & set(agentes)):
        chefe = frontmatter((pasta / 'agents' / slug / 'AGENTS.md').read_text(encoding='utf-8')).get('reportsTo')
        if agentes[slug] == 'ceo':
            if chefe:
                achou('estrutura', f'agents/{slug}/AGENTS.md', 'o CEO responde ao board, não a um agente')
        elif not chefe:
            achou('estrutura', f'agents/{slug}/AGENTS.md', 'agente sem chefe (reportsTo)')
        elif chefe not in agentes:
            achou('estrutura', f'agents/{slug}/AGENTS.md', f'chefe "{chefe}" não existe no pacote')

    aprov = [l for _, l in bloco(linhas, 'company') if 'requireBoardApprovalForNewAgents' in l]
    if not aprov or aprov[0].split(':', 1)[1].strip() != 'true':
        valor = aprov[0].split(':', 1)[1].strip() if aprov else 'não escrito'
        achou('aprovacao', '.paperclip.yaml', f'requireBoardApprovalForNewAgents = {valor}; precisa ser true')

    rotina = None
    for n, linha in bloco(linhas, 'routines'):
        m = re.match(r'^  ([a-z0-9][a-z0-9-]*):\s*$', linha)
        if m:
            rotina = m.group(1)
        m = re.match(r'^    status:\s*"?(\w+)"?', linha)
        if m and m.group(1) != 'paused':
            achou('rotina', f'.paperclip.yaml linha {n}', f'rotina {rotina} com status {m.group(1)}; precisa ser paused')

    for p in arquivos(pasta):
        rel = p.relative_to(pasta).as_posix()
        try:
            texto = p.read_text(encoding='utf-8')
        except UnicodeDecodeError:
            continue
        for n, linha in enumerate(texto.splitlines(), 1):
            if CHAVE.search(linha):
                achou('segredo', f'{rel} linha {n}', 'chave de acesso escrita no pacote')
            elif p == yaml_p and VAR_SECRETA.match(linha):
                achou('segredo', f'{rel} linha {n}', f'{VAR_SECRETA.match(linha).group(1)} com valor escrito no pacote')
            for m in EMAIL.finditer(linha):
                if not m.group(1).lower().endswith('.exemplo'):
                    achou('contato', f'{rel} linha {n}', f'e-mail de verdade: {m.group(0)}')
    return problemas


def main(argv):
    if len(argv) != 2:
        print('uso: python3 checar_pacote.py <pasta do pacote>')
        return 2
    pasta = Path(argv[1])
    if not pasta.is_dir():
        print(f'pasta não encontrada: {pasta}')
        return 2
    problemas = checar(pasta)
    print(f'pacote: {pasta.name} ({len(arquivos(pasta))} arquivos)')
    for p in problemas:
        print('PROBLEMA', p)
    print(f'{len(problemas)} problema(s)')
    print(f'impressão digital: {impressao_digital(pasta)}')
    return 1 if problemas else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
