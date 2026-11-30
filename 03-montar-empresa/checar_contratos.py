"""Lê o contrato de cada agente de um pacote do Paperclip e mostra quem responde por cada tipo de issue.

Uso, de dentro da pasta da aula:  python3 checar_contratos.py pacote-escola-estudo

Só lê os arquivos; não fala com o Paperclip nem com a internet. Lê:
  COMPANY.md               as listas "## Pessoas" (- Nome: o que faz) e "## Tipos de issue"
  agents/<slug>/AGENTS.md  "## Papel", "## O que é seu" (tabela Tipo de issue | Entrega |
                           Pronto quando | Revisa), "## O que não é seu" (tabela Pedido | Vai para),
                           "## Nunca", para quem revisa "## O que você revisa" (- tipo: o que olha)
                           e, para quem entrega issue sem dono, "## Para quem vai cada tipo"
                           (tabela Tipo de issue | Dono)
Procura sete coisas:
  secao      falta uma seção, ou "O que é seu" está sem linha
  dono       tipo de issue da lista da escola sem dono ou com mais de um dono
  tipo       agente que cuida de um tipo que a lista da escola não tem
  vazio      linha de "O que é seu" sem entrega ou sem "pronto quando"
  revisor    quem revisa não existe no pacote, é o próprio dono, ou é um agente que não tem
             o tipo em "O que você revisa" (e o contrário: revisa um tipo que o dono não deu a ele)
  destino    "Vai para" que não existe no pacote ou é o próprio agente
  rota       "Para quem vai cada tipo" com dono diferente do dono real, tipo fora da lista
             ou tipo da lista faltando (menos os tipos do próprio agente)
Existe no pacote: cada agente (o nome da pasta) e cada pessoa da lista de pessoas.
Revisa e Vai para levam um nome só. Os tipos são comparados sem diferença de maiúscula e espaço.
No fim imprime a tabela de responsáveis: tipo, dono e quem revisa.
Sai com 0 sem problema, 1 com problema e 2 quando a pasta ou o COMPANY.md não existe.
Usa só o que vem com o Python 3.
"""
import re
import sys
from pathlib import Path

SECOES = ['papel', 'o que é seu', 'o que não é seu', 'nunca']


def norm(t):
    return ' '.join(t.replace('`', '').replace('**', '').strip().rstrip('.').lower().split())


def secoes(texto):
    """{nome da seção em minúsculas: [linhas]} das seções de nível 2."""
    saida, atual = {}, None
    for linha in texto.replace('\r\n', '\n').splitlines():
        m = re.match(r'^##\s+(.+?)\s*$', linha)
        if m:
            atual = norm(m.group(1))
            saida[atual] = []
        elif atual is not None:
            saida[atual].append(linha)
    return saida


def tabela(linhas):
    """Linhas de dados de uma tabela Markdown, sem o cabeçalho e o separador."""
    rows = [l.strip() for l in linhas if l.strip().startswith('|')]
    dados = []
    for r in rows[1:]:
        cels = [c.strip() for c in r.strip('|').split('|')]
        if all(set(c) <= set('-: ') for c in cels):
            continue
        dados.append(cels)
    return dados


def itens(linhas):
    return [l.strip()[2:].strip() for l in linhas if l.strip().startswith('- ')]


def checar(pasta):
    problemas = []

    def achou(tipo, onde, msg):
        problemas.append(f'{tipo:<10} {onde}: {msg}')

    sec_co = secoes((pasta / 'COMPANY.md').read_text(encoding='utf-8'))
    pessoas = {norm(i.split(':', 1)[0]): i.split(':', 1)[0].strip() for i in itens(sec_co.get('pessoas', []))}
    nomes = {norm(i): i.replace('`', '').strip().rstrip('.') for i in itens(sec_co.get('tipos de issue', []))}
    tipos = list(nomes)
    if not tipos:
        achou('secao', 'COMPANY.md', 'sem a lista "## Tipos de issue"')
    agentes = sorted(p.parent.name for p in (pasta / 'agents').glob('*/AGENTS.md'))
    existe = set(agentes) | set(pessoas)

    donos = {}       # tipo -> [agentes]
    revisor = {}     # (tipo, dono) -> revisor
    revisa = {}      # agente -> {tipos que ele diz revisar}
    vistos = {}      # tipo -> como o agente escreveu
    for slug in agentes:
        onde = f'agents/{slug}/AGENTS.md'
        sec = secoes((pasta / 'agents' / slug / 'AGENTS.md').read_text(encoding='utf-8'))
        for s in SECOES:
            if s not in sec:
                achou('secao', onde, f'falta a seção "## {s[0].upper() + s[1:]}"')
        linhas = tabela(sec.get('o que é seu', []))
        if 'o que é seu' in sec and not linhas:
            achou('secao', onde, '"O que é seu" sem nenhuma linha')
        for cels in linhas:
            cels = (cels + [''] * 4)[:4]
            tipo, entrega, pronto, rev = norm(cels[0]), cels[1].strip(), cels[2].strip(), norm(cels[3])
            donos.setdefault(tipo, []).append(slug)
            vistos.setdefault(tipo, cels[0].replace('`', '').strip().rstrip('.'))
            if tipo not in tipos:
                achou('tipo', onde, f'"{cels[0]}" não está na lista de tipos do COMPANY.md')
            if not entrega or not pronto:
                achou('vazio', onde, f'"{cels[0]}" sem {"entrega" if not entrega else "pronto quando"}')
            if rev not in existe:
                achou('revisor', onde, f'"{cels[0]}": quem revisa, "{cels[3]}", não existe no pacote')
            elif rev == slug:
                achou('revisor', onde, f'"{cels[0]}": {slug} revisa a própria entrega')
            revisor[(tipo, slug)] = rev
        revisa[slug] = {norm(i.split(':', 1)[0]) for i in itens(sec.get('o que você revisa', []))}
        for cels in tabela(sec.get('o que não é seu', [])):
            destino = norm((cels + [''])[1])
            if destino not in existe:
                achou('destino', onde, f'"{cels[0]}" vai para "{(cels + [""])[1]}", que não existe no pacote')
            elif destino == slug:
                achou('destino', onde, f'"{cels[0]}" vai para o próprio agente')

    for slug in agentes:
        sec = secoes((pasta / 'agents' / slug / 'AGENTS.md').read_text(encoding='utf-8'))
        for i in itens(sec.get('o que você revisa', [])):
            vistos.setdefault(norm(i.split(':', 1)[0]), i.split(':', 1)[0].replace('`', '').strip())
    nome = lambda t: nomes.get(t) or vistos.get(t, t)  # noqa: E731
    for slug in agentes:
        sec = secoes((pasta / 'agents' / slug / 'AGENTS.md').read_text(encoding='utf-8'))
        if 'para quem vai cada tipo' not in sec:
            continue
        onde = f'agents/{slug}/AGENTS.md'
        rotas = {}
        for cels in tabela(sec['para quem vai cada tipo']):
            tipo, dono = norm(cels[0]), norm((cels + [''])[1])
            rotas[tipo] = dono
            real = donos.get(tipo, [])
            if tipo not in tipos:
                achou('rota', onde, f'"{cels[0]}" não está na lista de tipos do COMPANY.md')
            elif real and dono not in real:
                achou('rota', onde, f'"{cels[0]}" vai para "{(cels + [""])[1]}", mas o dono é {", ".join(real)}')
        for tipo in tipos:
            if tipo not in rotas and slug not in donos.get(tipo, []):
                achou('rota', onde, f'"{nomes[tipo]}" falta em "Para quem vai cada tipo"')
    for (tipo, dono), rev in sorted(revisor.items()):
        if rev in agentes and rev != dono and tipo not in revisa[rev]:
            achou('revisor', f'agents/{rev}/AGENTS.md', f'revisa "{nome(tipo)}" de {dono}, mas não tem esse tipo em "O que você revisa"')
    for slug in agentes:
        for tipo in sorted(revisa[slug]):
            if not any(t == tipo and r == slug for (t, _), r in revisor.items()):
                achou('revisor', f'agents/{slug}/AGENTS.md', f'diz que revisa "{nome(tipo)}", mas nenhum dono deu essa revisão a ele')
    for tipo in tipos:
        quem = donos.get(tipo, [])
        if not quem:
            achou('dono', 'COMPANY.md', f'"{nomes[tipo]}" sem dono')
        elif len(quem) > 1:
            achou('dono', 'COMPANY.md', f'"{nomes[tipo]}" com {len(quem)} donos ({", ".join(quem)})')
    return problemas, agentes, pessoas, nomes, donos, revisor


def main(argv):
    if len(argv) != 2:
        print('uso: python3 checar_contratos.py <pasta do pacote>')
        return 2
    pasta = Path(argv[1])
    if not (pasta / 'COMPANY.md').is_file():
        print(f'pacote não encontrado (sem COMPANY.md): {pasta}')
        return 2
    problemas, agentes, pessoas, nomes, donos, revisor = checar(pasta)
    print(f'pacote: {pasta.name} ({len(agentes)} agentes, {len(pessoas)} pessoas, {len(nomes)} tipos de issue)')
    for p in problemas:
        print('PROBLEMA', p)
    print(f'{len(problemas)} problema(s)')
    print()
    print('| Tipo de issue | Dono | Revisa |')
    print('|---|---|---|')
    for tipo, nome in nomes.items():
        quem = donos.get(tipo, [])
        revs = sorted({pessoas.get(revisor[(tipo, d)], revisor[(tipo, d)]) for d in quem})
        print(f'| {nome} | {", ".join(quem) or "(sem dono)"} | {", ".join(revs) or "(ninguém)"} |')
    return 1 if problemas else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
