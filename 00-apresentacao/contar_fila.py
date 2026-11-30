"""Conta as issues da semana por status e por responsável.

Rode dentro da pasta 00-apresentacao:  python3 contar_fila.py
Usa só o que já vem com o Python 3."""
import csv
from collections import Counter
from pathlib import Path

PASTA = Path(__file__).resolve().parent

with open(PASTA / "issues.csv", encoding="utf-8", newline="") as arquivo:
    issues = list(csv.DictReader(arquivo))

print(f"{len(issues)} issues na fila")
print()
print("Por status:")
for status, quantas in sorted(Counter(i["status"] for i in issues).items()):
    print(f"  {status}: {quantas}")
print()
print("Por responsável:")
donos = Counter(i["responsavel"] or "(sem dono)" for i in issues)
for dono, quantas in sorted(donos.items()):
    print(f"  {dono}: {quantas}")
