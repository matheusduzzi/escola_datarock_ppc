"""Soma o gasto de cada agente e conta as issues que cada pedido gerou.

Uso, de dentro da pasta da aula:

    python3 somar_custos.py rodadas-escola.csv issues-escola.csv
    python3 somar_custos.py rodadas-banca.csv issues-banca.csv --teto 1

O primeiro arquivo tem uma linha por rodada: rodada, quando, agente, issue, custo_usd.
O segundo tem uma linha por issue: id, quando, titulo, criada_por, pai, criada_a_partir_de,
dono, status. A coluna criada_a_partir_de é a linha "Created from" do Paperclip: a issue em que
o agente estava quando abriu essa. Vazia quando quem abriu foi uma pessoa ou uma rotina.

O programa segue o criada_a_partir_de até a issue de quem pediu e conta as derivadas de cada
pedido. Ele não usa a coluna pai: o Paperclip põe a issue nova de um agente no máximo um
nível abaixo do topo, e o pai mostrado no painel pode ser outro pedido.

Uma derivada entra na cascata quando passa do teto (as primeiras, em ordem de criação, ficam
dentro) ou quando saiu de outra derivada. A média por rodada de cada agente é calculada sem as
rodadas da cascata.

Sai com 0 se nada passou do teto, 1 se achou cascata e 2 se um arquivo não dá para ler.
Usa só o que vem com o Python 3.
"""
import argparse
import csv
import sys
from collections import defaultdict
from decimal import Decimal, InvalidOperation
from pathlib import Path

COLUNAS_RODADAS = ['rodada', 'quando', 'agente', 'issue', 'custo_usd']
COLUNAS_ISSUES = ['id', 'quando', 'titulo', 'criada_por', 'pai', 'criada_a_partir_de', 'dono', 'status']


class ArquivoRuim(Exception):
    pass


def dolar(valor):
    texto = f'{valor:.2f}'.replace('.', ',')
    return f'US$ {texto}'


def ordem_data(quando):
    """'10/12 09:01' vira (12, 10, '09:01') para ordenar no mesmo ano."""
    try:
        data, hora = quando.split()
        dia, mes = data.split('/')
        return (int(mes), int(dia), hora)
    except ValueError:
        raise ArquivoRuim(f'data que não dá para ler: "{quando}" (use dd/mm hh:mm)')


def ler(caminho, colunas):
    caminho = Path(caminho)
    if not caminho.is_file():
        raise ArquivoRuim(f'{caminho}: arquivo não encontrado')
    with caminho.open(encoding='utf-8', newline='') as f:
        leitor = csv.DictReader(f)
        faltam = [c for c in colunas if c not in (leitor.fieldnames or [])]
        if faltam:
            raise ArquivoRuim(f'{caminho.name}: faltam as colunas {", ".join(faltam)}')
        linhas = list(leitor)
    if not linhas:
        raise ArquivoRuim(f'{caminho.name}: o arquivo não tem nenhuma linha')
    return linhas


def ler_rodadas(caminho, ids_issues):
    rodadas = []
    vistas = set()
    for n, linha in enumerate(ler(caminho, COLUNAS_RODADAS), start=2):
        nome = Path(caminho).name
        rodada = linha['rodada'].strip()
        if not rodada or rodada in vistas:
            raise ArquivoRuim(f'{nome}, linha {n}: rodada vazia ou repetida ("{rodada}")')
        vistas.add(rodada)
        if not linha['agente'].strip():
            raise ArquivoRuim(f'{nome}, linha {n}: rodada {rodada} sem agente')
        if linha['issue'] not in ids_issues:
            raise ArquivoRuim(f'{nome}, linha {n}: a issue {linha["issue"] or "(vazia)"} não está no arquivo de issues')
        bruto = linha['custo_usd'].strip()
        try:
            custo = Decimal(bruto)
        except InvalidOperation:
            raise ArquivoRuim(f'{nome}, linha {n}: custo "{bruto}" não é um número (use ponto: 0.18)')
        if custo < 0:
            raise ArquivoRuim(f'{nome}, linha {n}: custo negativo ({bruto})')
        ordem_data(linha['quando'])
        rodadas.append({'rodada': rodada, 'quando': linha['quando'], 'agente': linha['agente'].strip(),
                        'issue': linha['issue'], 'custo': custo})
    return rodadas


def ler_issues(caminho):
    issues = {}
    nome = Path(caminho).name
    for n, linha in enumerate(ler(caminho, COLUNAS_ISSUES), start=2):
        if not linha['id'] or linha['id'] in issues:
            raise ArquivoRuim(f'{nome}, linha {n}: id vazio ou repetido ("{linha["id"]}")')
        ordem_data(linha['quando'])
        issues[linha['id']] = linha
    for i in issues.values():
        origem = i['criada_a_partir_de']
        if origem and origem not in issues:
            raise ArquivoRuim(f'{nome}: a {i["id"]} diz que saiu da {origem}, que não está no arquivo')
    return issues


def pedido_de(issue_id, issues):
    """Segue o criada_a_partir_de até a issue que uma pessoa ou rotina abriu."""
    caminho = [issue_id]
    atual = issue_id
    while issues[atual]['criada_a_partir_de']:
        atual = issues[atual]['criada_a_partir_de']
        if atual in caminho:
            raise ArquivoRuim(f'o "criada_a_partir_de" dá uma volta: {" → ".join(caminho + [atual])}')
        caminho.append(atual)
    return atual


def cascata(issues, teto):
    """Devolve as derivadas de cada pedido e o que passou do teto."""
    derivadas = defaultdict(list)
    for i in sorted(issues.values(), key=lambda x: ordem_data(x['quando'])):
        if i['criada_a_partir_de']:
            derivadas[pedido_de(i['id'], issues)].append(i['id'])
    fora = {}
    for pedido, lista in derivadas.items():
        for pos, d in enumerate(lista, start=1):
            motivos = []
            if pos > teto:
                motivos.append(f'passou do teto de {teto} derivada(s) da {pedido}')
            origem = issues[d]['criada_a_partir_de']
            if origem != pedido:
                motivos.append(f'saiu de outra derivada, a {origem}')
            if motivos:
                fora[d] = motivos
    return derivadas, fora


def main(argv=None):
    p = argparse.ArgumentParser(description='Soma o gasto por agente e conta a cascata de cada pedido.')
    p.add_argument('rodadas')
    p.add_argument('issues')
    p.add_argument('--teto', type=int, default=1, help='derivadas que cada pedido pode gerar (padrão 1)')
    args = p.parse_args(argv)
    if args.teto < 0:
        print('ERRO: o teto não pode ser negativo', file=sys.stderr)
        return 2
    try:
        issues = ler_issues(args.issues)
        rodadas = ler_rodadas(args.rodadas, set(issues))
        derivadas, fora = cascata(issues, args.teto)
    except ArquivoRuim as e:
        print(f'ERRO: {e}', file=sys.stderr)
        print('Nada foi somado. Corrija o arquivo e rode de novo.', file=sys.stderr)
        return 2

    datas = sorted(rodadas, key=lambda r: ordem_data(r['quando']))
    print(f'rodadas: {Path(args.rodadas).name} ({len(rodadas)} rodadas, '
          f'{datas[0]["quando"].split()[0]} a {datas[-1]["quando"].split()[0]})')
    print(f'issues: {Path(args.issues).name} ({len(issues)} issues)')
    print()

    por_agente = defaultdict(lambda: {'n': 0, 'total': Decimal(0), 'n_fora': 0, 'fora': Decimal(0)})
    for r in rodadas:
        a = por_agente[r['agente']]
        a['n'] += 1
        a['total'] += r['custo']
        if r['issue'] in fora:
            a['n_fora'] += 1
            a['fora'] += r['custo']
    print('gasto por agente')
    print(f'  {"agente":<20} {"rodadas":>7} {"total":>10} {"na cascata":>11} {"média sem a cascata":>20}')
    for nome in sorted(por_agente, key=lambda k: (-por_agente[k]['total'], k)):
        a = por_agente[nome]
        n_sem = a['n'] - a['n_fora']
        media = (a['total'] - a['fora']) / n_sem if n_sem else None
        texto_media = dolar(media) if media is not None else '(só cascata)'
        print(f'  {nome:<20} {a["n"]:>7} {dolar(a["total"]):>10} {dolar(a["fora"]):>11} {texto_media:>20}')
    total = sum((r['custo'] for r in rodadas), Decimal(0))
    print(f'  total: {dolar(total)}')
    print()

    print(f'derivadas por pedido (teto {args.teto}), contadas pelo criada_a_partir_de')
    if not derivadas:
        print('  nenhuma issue aberta por agente')
    for pedido in sorted(derivadas, key=lambda k: ordem_data(issues[k]['quando'])):
        lista = derivadas[pedido]
        custo = sum((r['custo'] for r in rodadas if r['issue'] in lista), Decimal(0))
        proprio = sum((r['custo'] for r in rodadas if r['issue'] == pedido), Decimal(0))
        print(f'  {pedido}: {len(lista)} derivada(s) ({", ".join(lista)}); '
              f'o pedido custou {dolar(proprio)}, as derivadas {dolar(custo)}')
    print()

    for d in sorted(fora, key=lambda k: ordem_data(issues[k]['quando'])):
        i = issues[d]
        custo = sum((r['custo'] for r in rodadas if r['issue'] == d), Decimal(0))
        print(f'CASCATA {d} ({i["criada_por"]} abriu para {i["dono"]}, {i["status"]}, {dolar(custo)}): '
              + '; '.join(fora[d]))
    custo_fora = sum((r['custo'] for r in rodadas if r['issue'] in fora), Decimal(0))
    print(f'{len(fora)} issue(s) na cascata, {dolar(custo_fora)}')
    return 1 if fora else 0


if __name__ == '__main__':
    sys.exit(main())
