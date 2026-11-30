"""Investiga uma issue parada: a troca de dono, o vai e volta e o que ela espera.

Uso, de dentro da pasta da aula:
    python3 investigar.py historico-E10.csv issues-escola.csv
    python3 investigar.py historico-B14.csv issues-banca.csv --escala coordenacao-banca

O primeiro arquivo é o histórico de uma issue, uma linha por coisa que aconteceu, com as colunas
do caso-da-aula.md. O segundo é a lista de issues da empresa: id, titulo, prioridade, dono e
status de cada uma. --escala diz para quem vai a segunda troca de dono (o padrão é a
diretoria-academica, da escola).

O programa aponta:
- troca de dono entre agentes depois da primeira, quando não vai para quem escala;
- vai e volta: a issue volta para um dono que ela já teve;
- espera que não anda: issue que não está na lista, issue citada no comentário e fora do
  Blocked by, issue esperada cancelada, em backlog, sem dono ou com prioridade menor;
- issue que sai de blocked com uma issue ainda aberta no Blocked by;
- blocked sem motivo e agente que põe outro como dono do desbloqueio, que o Paperclip recusa;
- linha fora de ordem e buraco (linha que começa num status diferente do que a issue estava).

Cada linha do board que muda status, dono ou Blocked by abre um trecho novo. O código de saída
olha só o último trecho: 0 quando nada vale agora, 1 quando algo vale agora, 2 quando um arquivo
não dá para ler. Os problemas dos trechos anteriores continuam na saída: o histórico não se apaga.
Usa só o que já vem com o Python.
"""
import csv
import re
import sys
from datetime import datetime

COLUNAS = ['quando', 'quem', 'acao', 'status_antes', 'status_depois', 'responsavel', 'revisor',
           'bloqueada_por', 'desbloqueio', 'rodada', 'comentario']
COLUNAS_ISSUES = ['id', 'titulo', 'prioridade', 'dono', 'status']
ACOES = {'issue.created', 'issue.updated', 'issue.reviewers_updated', 'issue.checked_out',
         'issue.comment_added'}
STATUS = {'backlog', 'todo', 'in_progress', 'in_review', 'done', 'blocked', 'cancelled'}
PRIORIDADE = {'critical': 4, 'high': 3, 'medium': 2, 'low': 1}
ID = re.compile(r'\b([A-Z]\d{1,3})\b')


class Erro(Exception):
    pass


def ler_csv(caminho, colunas):
    try:
        with open(caminho, encoding='utf-8', newline='') as f:
            linhas = list(csv.reader(f))
    except OSError as e:
        raise Erro(f'não consegui abrir {caminho}: {e.strerror}')
    if not linhas or linhas[0] != colunas:
        raise Erro(f'{caminho}: as colunas precisam ser, nessa ordem: {",".join(colunas)}')
    registros = []
    for n, valores in enumerate(linhas[1:], start=2):
        if not any(v.strip() for v in valores):
            continue
        if len(valores) != len(colunas):
            raise Erro(f'{caminho}, linha {n}: {len(valores)} campos, eram {len(colunas)}')
        reg = {c: v.strip() for c, v in zip(colunas, valores)}
        reg['linha'] = n
        registros.append(reg)
    return registros


def ler_issues(caminho):
    issues = {}
    for r in ler_csv(caminho, COLUNAS_ISSUES):
        if r['prioridade'] not in PRIORIDADE:
            raise Erro(f'{caminho}, linha {r["linha"]}: prioridade "{r["prioridade"]}" não existe')
        if r['status'] not in STATUS:
            raise Erro(f'{caminho}, linha {r["linha"]}: status "{r["status"]}" não existe')
        issues[r['id']] = r
    return issues


def checar_linha(r, caminho):
    n = r['linha']
    try:
        r['hora'] = datetime.strptime(r['quando'], '%Y-%m-%d %H:%M')
    except ValueError:
        raise Erro(f'{caminho}, linha {n}: "{r["quando"]}" não está no formato 2026-12-14 08:30')
    if r['acao'] not in ACOES:
        raise Erro(f'{caminho}, linha {n}: ação "{r["acao"]}" não é uma das cinco do caso')
    for c in ('status_antes', 'status_depois'):
        if r[c] and r[c] not in STATUS:
            raise Erro(f'{caminho}, linha {n}: status "{r[c]}" não existe')
    if bool(r['status_antes']) != bool(r['status_depois']) and r['acao'] != 'issue.created':
        raise Erro(f'{caminho}, linha {n}: status_antes e status_depois andam juntos')
    if not r['quem']:
        raise Erro(f'{caminho}, linha {n}: falta quem fez')


def curto(quando):
    return quando.strftime('%d/%m %H:%M')


def dono_do_desbloqueio(texto):
    return texto.split(':', 1)[0].strip() if ':' in texto else texto.strip()


def investigar(historico, issues, escala):
    linhas = ler_csv(historico, COLUNAS)
    if not linhas:
        raise Erro(f'{historico}: o histórico está vazio')
    for r in linhas:
        checar_linha(r, historico)
    primeira = linhas[0]
    if primeira['acao'] != 'issue.created':
        raise Erro(f'{historico}: a primeira linha precisa ser a issue.created')
    m = re.match(r'([A-Z]\d{1,3}):', primeira['comentario'])
    if not m:
        raise Erro(f'{historico}: o comentário da issue.created começa com o id, como "E10: ..."')
    eu = m.group(1)
    if eu not in issues:
        raise Erro(f'a {eu} não está em {issues_nome}')
    minha = issues[eu]

    status, dono, bloqueios, desbloqueio = primeira['status_depois'], primeira['responsavel'], [], ''
    parada_desde = primeira['hora'] if status == 'blocked' else None
    trechos = [{'inicio': primeira['linha'], 'eventos': [], 'problemas': [], 'trocas': 0,
                'donos': [dono] if dono else []}]
    rodadas = {}
    anterior = primeira['hora']
    comentarios = {}
    for r in linhas:
        if r['acao'] == 'issue.comment_added':
            chave = (r['quem'], r['rodada'] or r['quando'])
            comentarios[chave] = comentarios.get(chave, '') + ' ' + r['comentario']

    def problema(tipo, r, texto):
        trechos[-1]['problemas'].append(f'PROBLEMA {tipo:<18} linha {r["linha"]}: {texto}')

    partes = []

    def evento(r, texto):
        partes.append(texto)

    def ver_espera(r):
        """A issue está em blocked depois dessa linha: o que ela espera anda?"""
        if not bloqueios and not desbloqueio:
            problema('sem_motivo', r, 'blocked sem Blocked by e sem dono do desbloqueio: o Paperclip recusa essa mudança')
            return
        citados = set(ID.findall(desbloqueio + ' ' + comentarios.get((r['quem'], r['rodada'] or r['quando']), '')))
        citados.discard(eu)
        for c in sorted(citados - set(bloqueios)):
            if c not in issues:
                problema('espera_inexistente', r, f'o texto fala da {c}, que não está na lista de issues: '
                         'ninguém vai fazer o que a issue espera')
            else:
                problema('espera_sem_link', r, f'o texto fala da {c}, mas ela não está no Blocked by: '
                         f'quando a {c} fechar, ninguém acorda')
        for b in bloqueios:
            if b not in issues:
                problema('espera_inexistente', r, f'a {b} está no Blocked by e não está na lista de issues: '
                         'o Paperclip recusa issue que não existe')
                continue
            o = issues[b]
            if o['status'] == 'cancelled':
                problema('bloqueio_cancelado', r, f'espera a {b}, que está cancelled: cancelada não libera quem espera')
            if o['status'] == 'backlog':
                problema('bloqueio_parado', r, f'espera a {b}, que está em backlog: ninguém pega issue em backlog')
            if not o['dono']:
                problema('bloqueio_sem_dono', r, f'espera a {b}, que não tem dono: ninguém vai trabalhar nela')
            if PRIORIDADE[o['prioridade']] < PRIORIDADE[minha['prioridade']]:
                problema('prioridade', r, f'a {eu} ({minha["prioridade"]}) espera a {b} ({o["prioridade"]}): '
                         f'a {b} vai para o fim da lista de {o["dono"] or "ninguém"}, e a {eu} espera junto')

    for r in linhas[1:]:
        partes.clear()
        if r['hora'] < anterior:
            problema('fora_de_ordem', r, f'{r["quando"]} vem antes da linha anterior')
        anterior = max(anterior, r['hora'])
        if r['rodada']:
            rodadas.setdefault(r['quem'], set()).add(r['rodada'])
        board = r['quem'] == 'board'
        muda_status = bool(r['status_depois']) and r['status_depois'] != r['status_antes']
        muda_dono = bool(r['responsavel']) and r['responsavel'] != dono
        muda_bloqueio = bool(r['bloqueada_por'])
        if board and (muda_status or muda_dono or muda_bloqueio):
            trechos.append({'inicio': r['linha'], 'eventos': [], 'problemas': [], 'trocas': 0,
                            'donos': [dono] if dono else []})
        if r['status_antes'] and r['status_antes'] != status:
            problema('buraco', r, f'a linha começa em {r["status_antes"]}, mas a issue estava em {status}: '
                     'falta linha antes dessa')
        if r['desbloqueio'] and r['quem'] != 'board' and dono_do_desbloqueio(r['desbloqueio']) != r['quem']:
            problema('desbloqueio', r, f'{r["quem"]} pôs {dono_do_desbloqueio(r["desbloqueio"])} como dono do '
                     'desbloqueio: agente só pode pôr a si mesmo, e o Paperclip recusa')
        revisao = r['status_depois'] == 'in_review' or r['status_antes'] == 'in_review'
        if muda_dono:
            t = trechos[-1]
            if not dono:
                evento(r, f'{r["quem"]} deu dono: {r["responsavel"]}')
            elif revisao:
                evento(r, f'{r["quem"]}: {r["status_antes"]} para {r["status_depois"]}, '
                          f'a issue foi para {r["responsavel"]} pela etapa de revisão')
            elif board:
                evento(r, f'board trocou o dono: {r["responsavel"]}')
            else:
                t['trocas'] += 1
                evento(r, f'{r["quem"]} trocou o dono: {r["responsavel"]} (troca {t["trocas"]})')
                if r['responsavel'] in t['donos']:
                    problema('vai_e_volta', r, f'a issue voltou para {r["responsavel"]}, que já tinha sido dono: '
                             + ' > '.join(t['donos'] + [r['responsavel']]))
                if t['trocas'] >= 2 and r['responsavel'] != escala:
                    problema('troca', r, f'troca {t["trocas"]} entre agentes: depois da primeira, '
                             f'a issue vai para {escala}')
            t['donos'].append(r['responsavel'])
            dono = r['responsavel']
        if r['bloqueada_por']:
            bloqueios = [] if r['bloqueada_por'] == 'nenhum' else r['bloqueada_por'].split()
            evento(r, f'{r["quem"]}: Blocked by ' + (', '.join(bloqueios) or 'nenhuma issue'))
        if r['desbloqueio']:
            desbloqueio = r['desbloqueio']
        if r['acao'] == 'issue.checked_out':
            evento(r, f'{r["quem"]} pegou a issue (rodada {r["rodada"] or "sem nome"}), '
                      f'{r["status_antes"]} para {r["status_depois"]}')
        elif muda_status and not (muda_dono and revisao):
            evento(r, f'{r["status_antes"]} para {r["status_depois"]}' if partes
                   else f'{r["quem"]}: {r["status_antes"]} para {r["status_depois"]}')
        if r['status_depois']:
            status = r['status_depois']
            if status != 'blocked':
                desbloqueio, parada_desde = '', None
            elif muda_status:
                parada_desde = r['hora']
        pendentes = [b for b in bloqueios if issues.get(b, {}).get('status') != 'done']
        saiu = muda_status and r['status_antes'] == 'blocked'
        if status in ('todo', 'in_progress') and pendentes and (saiu or r['bloqueada_por']):
            problema('espera_pendente', r, f'a issue está em {status}, mas o Blocked by ainda tem '
                     f'{", ".join(pendentes)}: os agentes tratam a issue como algo que não dá para começar')
        if status == 'blocked' and (muda_status or r['bloqueada_por'] or r['desbloqueio']):
            if desbloqueio:
                evento(r, f'dono do desbloqueio: "{desbloqueio}"')
            ver_espera(r)
        if partes:
            trechos[-1]['eventos'].append(f'  linha {r["linha"]:<3} {curto(r["hora"])}  ' + '; '.join(partes))

    return eu, minha, linhas, trechos, rodadas, status, dono, bloqueios, desbloqueio, parada_desde


def main(argv):
    global issues_nome
    args = list(argv[1:])
    escala = 'diretoria-academica'
    if '--escala' in args:
        i = args.index('--escala')
        if i + 1 >= len(args):
            print('uso: python3 investigar.py HISTORICO.csv ISSUES.csv [--escala AGENTE]')
            return 2
        escala = args[i + 1]
        del args[i:i + 2]
    if len(args) != 2:
        print('uso: python3 investigar.py HISTORICO.csv ISSUES.csv [--escala AGENTE]')
        return 2
    historico, issues_nome = args
    try:
        issues = ler_issues(issues_nome)
        eu, minha, linhas, trechos, rodadas, status, dono, bloqueios, desbloqueio, parada = \
            investigar(historico, issues, escala)
    except Erro as e:
        print(f'ERRO {e}')
        return 2

    print(f'historico: {historico} ({len(linhas)} linhas)')
    print(f'issue: {linhas[0]["comentario"]} ({minha["prioridade"]})')
    for n, t in enumerate(trechos, start=1):
        print()
        print(f'trecho {n} (desde a linha {t["inicio"]})')
        for e in t['eventos']:
            print(e)
        for p in t['problemas']:
            print('  ' + p)
    print()
    trocas = sum(t['trocas'] for t in trechos)
    total = sum(len(v) for v in rodadas.values())
    por_agente = ', '.join(f'{a} {len(v)}' for a, v in sorted(rodadas.items(), key=lambda x: (-len(x[1]), x[0])))
    print(f'trocas de dono entre agentes: {trocas}')
    print(f'rodadas: {total}' + (f' ({por_agente})' if por_agente else ''))
    agora = f'agora: {status}, com {dono or "ninguém"}'
    if status == 'blocked':
        agora += f', parada desde {curto(parada)}'
        if bloqueios:
            agora += '; espera ' + ', '.join(bloqueios)
        if desbloqueio:
            agora += f'; desbloqueio: "{desbloqueio}"'
    print(agora)
    antigos = sum(len(t['problemas']) for t in trechos[:-1])
    if antigos:
        print(f'trechos anteriores: {antigos} problema(s), que ficam no histórico')
    vale = len(trechos[-1]['problemas'])
    print(f'{vale} problema(s) que valem agora')
    return 1 if vale else 0


issues_nome = ''

if __name__ == '__main__':
    sys.exit(main(sys.argv))
