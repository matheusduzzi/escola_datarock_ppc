"""Roda o gabarito do exercício 4 de «Agrupar e resumir» numa tabela de vendas em CSV.

Uso, de dentro da pasta da aula:
    python3 gabarito.py vendas.csv

Carrega o CSV numa tabela vendas em memória e roda a consulta do gabarito: o total de vendas
de cada mês, com o mês tirado da coluna data, do mais antigo para o mais recente. Mostra as
colunas da tabela, a consulta e o resultado. Usa só o que já vem com o Python 3.
"""
import csv
import sqlite3
import sys

CONSULTA = """SELECT substr(data, 1, 7) AS mes, ROUND(SUM(valor), 2) AS total
FROM vendas
GROUP BY substr(data, 1, 7)
ORDER BY mes"""


def main():
    if len(sys.argv) != 2:
        print('uso: python3 gabarito.py vendas.csv')
        return 2
    try:
        with open(sys.argv[1], encoding='utf-8', newline='') as f:
            leitor = csv.DictReader(f)
            colunas = leitor.fieldnames or []
            linhas = list(leitor)
    except FileNotFoundError:
        print(f'ERRO arquivo: {sys.argv[1]} não existe nessa pasta')
        return 2
    faltam = [c for c in ('id', 'data', 'cliente', 'valor') if c not in colunas]
    if faltam:
        print(f'ERRO colunas: a tabela precisa de {", ".join(faltam)}; tem {", ".join(colunas)}')
        return 2
    banco = sqlite3.connect(':memory:')
    banco.execute('CREATE TABLE vendas (id INTEGER, data TEXT, cliente TEXT, valor REAL)')
    banco.executemany('INSERT INTO vendas VALUES (?, ?, ?, ?)',
                      [(int(l['id']), l['data'], l['cliente'], float(l['valor'])) for l in linhas])
    print(f'tabela vendas: {len(linhas)} linhas; colunas: {", ".join(colunas)}')
    print('consulta do gabarito:')
    for linha in CONSULTA.splitlines():
        print(f'  {linha}')
    resultado = banco.execute(CONSULTA).fetchall()
    print('resultado:')
    print('  mes      total')
    for mes, total in resultado:
        print(f'  {mes}  {total:.2f}')
    print(f'{len(resultado)} linha(s), de {resultado[0][0]} a {resultado[-1][0]}' if resultado else '0 linha(s)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
