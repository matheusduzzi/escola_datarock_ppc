"""Lê uma fila de issues em CSV, cruza com os contratos do pacote e mostra a ordem de trabalho.

Uso, de dentro da pasta da aula:  python3 checar_fila.py fila-escola.csv pacote-escola-estudo

Só lê os arquivos; não fala com o Paperclip nem com a internet. Usa o checar_contratos.py da
mesma pasta para saber o dono e quem revisa cada tipo de issue.

Colunas do CSV: id, titulo, tipo, prioridade, dono, revisa, bloqueada_por, pai, status,
pronto_quando. Em bloqueada_por, mais de uma issue vai separada por ponto e vírgula (F1;F2).
Texto com vírgula vai entre aspas.

Procura estes problemas:
  pacote      o pacote tem problema no checar_contratos.py (resolva lá primeiro)
  id          id vazio ou repetido
  campo       titulo, tipo, prioridade, dono, revisa, status ou pronto_quando vazio
  prioridade  prioridade fora de critical, high, medium, low (os valores do Paperclip)
  status      status fora de backlog, todo, done, cancelled (numa fila que ainda não abriu)
  tipo        tipo que não está na lista do COMPANY.md
  dono        dono diferente do dono do tipo nos contratos
  revisa      quem revisa diferente do contrato, ou o próprio dono
  bloqueio    bloqueada_por com issue que não está na fila, com a própria issue,
              ou com issue cancelada (no Paperclip, bloqueio cancelado não libera ninguém)
  pai         pai que não está na fila ou é a própria issue
  inversao    issue espera outra de prioridade menor
  parada      issue em todo que espera, direta ou indiretamente, uma issue em backlog
  ciclo       issues que esperam umas pelas outras
No fim imprime a ordem: o que pode começar quando a fila abrir, o que espera e o que está em
backlog. Dentro de cada grupo, a ordem é a prioridade e depois a ordem do arquivo.
Sai com 0 sem problema, 1 com problema e 2 quando um arquivo não existe ou falta coluna.
Usa só o que vem com o Python 3.
"""
import csv
import io
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from checar_contratos import checar as checar_contratos, norm  # noqa: E402

COLUNAS = ['id', 'titulo', 'tipo', 'prioridade', 'dono', 'revisa', 'bloqueada_por', 'pai', 'status', 'pronto_quando']
PRIORIDADES = ['critical', 'high', 'medium', 'low']
STATUS = ['backlog', 'todo', 'done', 'cancelled']


def ler_fila(arquivo):
    texto = Path(arquivo).read_text(encoding='utf-8-sig')
    leitor = csv.DictReader(io.StringIO(texto))
    faltam = [c for c in COLUNAS if c not in [norm(f) for f in (leitor.fieldnames or [])]]
    linhas = []
    for row in leitor:
        linhas.append({norm(k): (v or '').strip() for k, v in row.items() if k is not None})
    return linhas, faltam


def lista(campo):
    return [x.strip() for x in campo.split(';') if x.strip()]


def checar(linhas, pasta):
    problemas = []

    def achou(tipo, onde, msg):
        problemas.append(f'{tipo:<11} {onde}: {msg}')

    probs_pac, _agentes, pessoas, nomes, donos, revisor = checar_contratos(Path(pasta))
    if probs_pac:
        achou('pacote', Path(pasta).name, f'{len(probs_pac)} problema(s) no checar_contratos.py; resolva lá primeiro')
    issues, vistos = {}, set()
    for i, row in enumerate(linhas, start=2):
        iid = row.get('id', '')
        if not iid:
            achou('id', f'linha {i}', 'issue sem id')
            continue
        if iid in vistos:
            achou('id', iid, 'id repetido na fila')
            continue
        vistos.add(iid)
        issues[iid] = row
    for iid, row in issues.items():
        for c in ['titulo', 'tipo', 'prioridade', 'dono', 'revisa', 'status', 'pronto_quando']:
            if not row.get(c):
                achou('campo', iid, f'{c} vazio')
        pri, st = norm(row.get('prioridade', '')), norm(row.get('status', ''))
        if pri and pri not in PRIORIDADES:
            achou('prioridade', iid, f'"{row["prioridade"]}" não é critical, high, medium nem low')
        if st and st not in STATUS:
            achou('status', iid, f'"{row["status"]}": numa fila que ainda não abriu, use backlog ou todo')
        tipo = norm(row.get('tipo', ''))
        if tipo and tipo not in nomes:
            achou('tipo', iid, f'"{row["tipo"]}" não está na lista de tipos do COMPANY.md')
        elif tipo:
            certos = donos.get(tipo, [])
            dono = norm(row.get('dono', ''))
            if dono and len(certos) == 1 and dono != certos[0]:
                achou('dono', iid, f'"{row["tipo"]}" é de {certos[0]}, não de {row["dono"]}')
            rev = norm(row.get('revisa', ''))
            esperado = revisor.get((tipo, certos[0])) if len(certos) == 1 else None
            if rev and dono and rev == dono:
                achou('revisa', iid, f'{row["dono"]} revisa a própria entrega')
            elif rev and esperado and rev != esperado:
                quem = pessoas.get(esperado, esperado)
                achou('revisa', iid, f'"{row["tipo"]}" é revisado por {quem}, não por {row["revisa"]}')
        for b in lista(row.get('bloqueada_por', '')):
            if b == iid:
                achou('bloqueio', iid, 'espera a si mesma')
            elif b not in issues:
                achou('bloqueio', iid, f'espera {b}, que não está na fila')
            elif norm(issues[b].get('status', '')) == 'cancelled':
                achou('bloqueio', iid, f'espera {b}, que está cancelled: no Paperclip, bloqueio cancelado não libera')
        pai = row.get('pai', '')
        if pai and (pai == iid or pai not in issues):
            achou('pai', iid, f'pai {pai} não está na fila' if pai != iid else 'é pai de si mesma')
    for iid, row in issues.items():
        p = norm(row.get('prioridade', ''))
        for b in lista(row.get('bloqueada_por', '')):
            if b in issues and b != iid:
                pb = norm(issues[b].get('prioridade', ''))
                if p in PRIORIDADES and pb in PRIORIDADES and PRIORIDADES.index(pb) > PRIORIDADES.index(p):
                    achou('inversao', iid, f'{iid} ({p}) espera {b} ({pb})')
        if norm(row.get('status', '')) == 'todo':
            caminho = espera_backlog(iid, issues)
            if caminho:
                achou('parada', iid, f'espera {" -> ".join(caminho[1:])}, que está em backlog: ninguém pega')
    for c in ciclos(issues):
        achou('ciclo', ', '.join(c[:-1]), ' -> '.join(c))
    return problemas, issues, pessoas


def espera_backlog(iid, issues, visto=None):
    """Caminho de iid até a primeira issue em backlog que ele espera, ou None."""
    visto = visto or set()
    visto.add(iid)
    for b in lista(issues[iid].get('bloqueada_por', '')):
        if b not in issues or b in visto:
            continue
        if norm(issues[b].get('status', '')) == 'backlog':
            return [iid, b]
        resto = espera_backlog(b, issues, visto)
        if resto:
            return [iid] + resto
    return None


def ciclos(issues):
    achados, cor = [], {}

    def visita(n, pilha):
        cor[n] = 1
        pilha.append(n)
        for b in lista(issues[n].get('bloqueada_por', '')):
            if b not in issues or b == n:
                continue
            if cor.get(b) == 1:
                achados.append(pilha[pilha.index(b):] + [b])
            elif not cor.get(b):
                visita(b, pilha)
        pilha.pop()
        cor[n] = 2

    for n in issues:
        if not cor.get(n):
            visita(n, [])
    return achados


def ordem(issues):
    pos = {iid: k for k, iid in enumerate(issues)}

    def chave(iid):
        p = norm(issues[iid].get('prioridade', ''))
        return (PRIORIDADES.index(p) if p in PRIORIDADES else len(PRIORIDADES), pos[iid])

    agora, espera, backlog = [], [], []
    for iid, row in issues.items():
        st = norm(row.get('status', ''))
        abertas = [b for b in lista(row.get('bloqueada_por', ''))
                   if not (b in issues and norm(issues[b].get('status', '')) == 'done')]
        if st == 'backlog':
            backlog.append(iid)
        elif st == 'todo':
            (espera if abertas else agora).append(iid)
    return sorted(agora, key=chave), sorted(espera, key=chave), sorted(backlog, key=chave)


def main(argv):
    if len(argv) != 3:
        print('uso: python3 checar_fila.py <fila.csv> <pasta do pacote>')
        return 2
    arquivo, pasta = Path(argv[1]), Path(argv[2])
    if not arquivo.is_file():
        print(f'fila não encontrada: {arquivo}')
        return 2
    if not (pasta / 'COMPANY.md').is_file():
        print(f'pacote não encontrado (sem COMPANY.md): {pasta}')
        return 2
    linhas, faltam = ler_fila(arquivo)
    if faltam:
        print(f'faltam colunas no CSV: {", ".join(faltam)}')
        return 2
    problemas, issues, pessoas = checar(linhas, pasta)
    print(f'fila: {arquivo.name} ({len(issues)} issues), contratos de {pasta.name}')
    for p in problemas:
        print('PROBLEMA', p)
    print(f'{len(problemas)} problema(s)')
    agora, espera, backlog = ordem(issues)

    def quem(row):
        return pessoas.get(norm(row.get('revisa', '')), row.get('revisa', ''))

    print()
    print('Pode começar quando a fila abrir:')
    print('| Ordem | Issue | Prioridade | Dono | Revisa |')
    print('|---|---|---|---|---|')
    for k, iid in enumerate(agora, start=1):
        r = issues[iid]
        print(f'| {k} | {iid} | {r.get("prioridade", "")} | {r.get("dono", "")} | {quem(r)} |')
    print()
    print('Espera outra issue:')
    print('| Issue | Prioridade | Dono | Espera |')
    print('|---|---|---|---|')
    for iid in espera:
        r = issues[iid]
        print(f'| {iid} | {r.get("prioridade", "")} | {r.get("dono", "")} | {", ".join(lista(r.get("bloqueada_por", "")))} |')
    print()
    print('Em backlog (ninguém pega até virar todo):')
    print('| Issue | Prioridade | Dono |')
    print('|---|---|---|')
    for iid in backlog:
        r = issues[iid]
        print(f'| {iid} | {r.get("prioridade", "")} | {r.get("dono", "")} |')
    return 1 if problemas else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
