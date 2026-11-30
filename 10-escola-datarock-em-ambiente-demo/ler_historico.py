"""Lê o histórico de uma issue, uma linha por coisa que aconteceu, e conta o ciclo dela.

Uso, de dentro da pasta da aula:
    python3 ler_historico.py historico-F1.csv

Mostra a atribuição, cada rodada de execução, cada revisão e o fechamento, e aponta o que
não bate com as regras de como uma entrega fecha. Sai com 0 quando o último ciclo fechou com
revisão e o histórico não tem buraco; sai com 1 quando aponta algum problema que vale agora.

As colunas do arquivo estão no caso-da-aula.md. Usa só o que já vem com o Python 3.
"""
import csv
import sys
from datetime import datetime

COLUNAS = ['quando', 'quem', 'acao', 'status_antes', 'status_depois', 'responsavel',
           'revisor', 'rodada', 'comentario']
ACOES = {'issue.created', 'issue.updated', 'issue.reviewers_updated', 'issue.checked_out',
         'issue.comment_added'}
STATUS = {'backlog', 'todo', 'in_progress', 'in_review', 'done', 'blocked', 'cancelled'}
BOARD = 'board'


def curto(texto, n=60):
    texto = ' '.join(texto.split())
    return texto if len(texto) <= n else texto[:n - 3].rstrip() + '...'


def hora(quando):
    return quando.strftime('%d/%m %H:%M')


class Ciclo:
    def __init__(self, numero, inicio):
        self.numero = numero
        self.inicio = inicio
        self.executor = ''
        self.passos = []
        self.problemas = []
        self.fechou = False
        self.revisado = False


def ler(caminho):
    with open(caminho, encoding='utf-8', newline='') as f:
        leitor = csv.DictReader(f)
        if leitor.fieldnames != COLUNAS:
            print(f'ERRO colunas: o arquivo precisa ter, nesta ordem: {",".join(COLUNAS)}')
            sys.exit(2)
        return [(leitor.line_num, dict(linha)) for linha in leitor]


def analisar(linhas):
    """Devolve (titulo, ciclos, problemas que valem para o histórico todo)."""
    gerais = []
    ciclos = []
    status = ''
    responsavel = ''
    revisor = ''
    titulo = ''
    anterior = None
    rodadas = {}  # rodada -> {'quem', 'comentou', 'linha', 'ciclo'}
    ciclo = None
    ultimo_comentario = None  # (quem, quando) do último comentário

    for n, l in linhas:
        quem, acao = l['quem'].strip(), l['acao'].strip()
        antes, depois = l['status_antes'].strip(), l['status_depois'].strip()
        novo_resp, novo_rev = l['responsavel'].strip(), l['revisor'].strip()
        rodada, comentario = l['rodada'].strip(), l['comentario'].strip()
        try:
            quando = datetime.strptime(l['quando'].strip(), '%Y-%m-%d %H:%M')
        except ValueError:
            gerais.append((n, 'linha', f'data "{l["quando"]}" fora do formato AAAA-MM-DD HH:MM'))
            continue
        if not quem or acao not in ACOES:
            gerais.append((n, 'linha', f'falta quem fez ou a ação "{acao}" não é uma das cinco'))
            continue
        if (antes and antes not in STATUS) or (depois and depois not in STATUS):
            gerais.append((n, 'linha', f'status "{antes or depois}" não existe no Paperclip'))
            continue
        if anterior and quando < anterior:
            gerais.append((n, 'ordem', f'{hora(quando)} vem depois de {hora(anterior)}: '
                                       'linha fora de ordem'))
        anterior = quando

        if acao == 'issue.created':
            if ciclo is not None:
                gerais.append((n, 'linha', 'a issue foi criada duas vezes no mesmo histórico'))
                continue
            titulo = comentario
            status, responsavel, revisor = depois, novo_resp, novo_rev
            ciclo = Ciclo(1, quando)
            ciclos.append(ciclo)
            ciclo.passos.append(('atribuição', quando, f'{quem} criou a issue em {depois}'
                                 + (f', responsável {novo_resp}' if novo_resp else '')
                                 + (f', revisor {novo_rev}' if novo_rev else '')))
            continue
        if ciclo is None:
            gerais.append((n, 'linha', 'o histórico precisa começar pela criação da issue'))
            continue

        if rodada:
            r = rodadas.setdefault(rodada, {'quem': quem, 'comentou': False, 'linha': n,
                                            'ciclo': ciclo, 'inicio': quando, 'fim': quando})
            r['fim'] = quando
            if r['quem'] != quem:
                ciclo.problemas.append((n, 'rodada', f'a rodada {rodada} é de {r["quem"]}, '
                                                     f'mas a linha diz {quem}'))
            if quem == BOARD:
                ciclo.problemas.append((n, 'rodada', 'o board não roda: linha do board sem rodada'))

        if acao == 'issue.comment_added':
            ultimo_comentario = (quem, quando)
            if rodada:
                rodadas[rodada]['comentou'] = True
            if depois and antes == 'done':
                # comentário que reabre: começa outro ciclo
                pass
            elif not depois:
                ciclo.passos.append(('comentário', quando, f'{quem}: "{curto(comentario)}"'))

        if acao == 'issue.reviewers_updated':
            vazio = novo_rev in ('', 'nenhum')
            if not vazio and novo_rev == ciclo.executor:
                ciclo.problemas.append((n, 'revisor', f'{novo_rev} vai revisar a própria entrega'))
            if vazio and status in ('in_progress', 'in_review'):
                ciclo.problemas.append((n, 'revisor', f'{quem} tirou a revisão com a issue em '
                                                      f'{status}, depois que o trabalho começou'))
            revisor = '' if vazio else novo_rev
            ciclo.passos.append(('atribuição', quando, f'{quem}: revisor '
                                 + ('nenhum' if vazio else novo_rev)))

        if acao == 'issue.checked_out':
            if depois != 'in_progress':
                ciclo.problemas.append((n, 'pegou', 'quem pega a issue leva ela para in_progress'))
            if responsavel and quem != responsavel:
                ciclo.problemas.append((n, 'pegou', f'{quem} pegou a issue, mas o responsável '
                                                    f'é {responsavel}'))
            if not ciclo.executor:
                ciclo.executor = quem
            ciclo.passos.append(('execução', quando, f'{quem} pegou a issue'
                                 + (f' (rodada {rodada})' if rodada else '')))

        if depois or antes:
            if antes != status:
                gerais.append((n, 'buraco', f'a linha começa em {antes or "(vazio)"}, mas a '
                                            f'issue estava em {status}: falta linha antes dessa'))
            if depois == 'in_progress' and antes in ('todo', 'backlog') and acao != 'issue.checked_out':
                ciclo.problemas.append((n, 'pegou', 'a issue foi para in_progress sem ninguém '
                                                    'pegar (checked_out)'))
            if depois == 'in_review':
                if not revisor:
                    ciclo.problemas.append((n, 'revisao', 'foi para in_review sem revisor'))
                elif (novo_resp or responsavel) != revisor:
                    ciclo.problemas.append((n, 'revisao', f'em in_review a issue fica com '
                                                          f'{revisor}, não com {novo_resp or responsavel}'))
                ciclo.passos.append(('execução', quando, f'{quem} pediu done: a issue foi para '
                                     f'in_review, com {revisor or "ninguém"}'))
            if antes == 'in_review' and depois != 'in_review':
                if quem != revisor:
                    ciclo.problemas.append((n, 'revisao', f'{quem} decidiu a revisão, mas quem '
                                                          f'revisa é {revisor or "ninguém"}'))
                if quem == ciclo.executor:
                    ciclo.problemas.append((n, 'autorrevisao', f'{quem} revisou a própria entrega'))
                comentou = (rodadas[rodada]['comentou'] if rodada
                            else ultimo_comentario == (quem, quando))
                if not comentou:
                    ciclo.problemas.append((n, 'decisao', 'decisão de revisão sem comentário '
                                                          'de quem revisa na mesma rodada'))
                if depois == 'done':
                    ciclo.revisado = True
                    ciclo.passos.append(('revisão', quando, f'{quem} aprovou'))
                else:
                    destino = novo_resp or responsavel
                    if ciclo.executor and destino != ciclo.executor:
                        ciclo.problemas.append((n, 'volta', f'o pedido de mudança vai para '
                                                            f'{ciclo.executor}, não para {destino}'))
                    ciclo.passos.append(('revisão', quando, f'{quem} pediu mudança: a issue '
                                         f'voltou para {destino}'))
            if depois == 'done':
                if antes != 'in_review':
                    ciclo.problemas.append((n, 'revisao', f'{quem} fechou a issue direto de '
                                                          f'{antes}, sem passar pela revisão'))
                ciclo.fechou = True
                ciclo.passos.append(('fechamento', quando, f'done por {quem}'))
            if antes == 'done' and depois != 'done':
                ciclo = Ciclo(len(ciclos) + 1, quando)
                ciclos.append(ciclo)
                ciclo.passos.append(('reabertura', quando, f'{quem} reabriu a issue em {depois}'
                                     + (f': "{curto(comentario)}"' if comentario else '')))
            status = depois or status
        if novo_resp and acao in ('issue.updated', 'issue.comment_added', 'issue.checked_out'):
            if acao == 'issue.updated' and not depois:
                ciclo.passos.append(('atribuição', quando, f'{quem}: responsável {novo_resp}'))
            elif acao == 'issue.updated' and antes in ('backlog', 'todo') and depois == 'todo':
                ciclo.passos.append(('atribuição', quando, f'{quem}: {antes} para todo, '
                                     f'responsável {novo_resp}'))
            responsavel = novo_resp

    for rodada, r in rodadas.items():
        if r['quem'] != BOARD and not r['comentou']:
            r['ciclo'].problemas.append((r['linha'], 'comentario', f'a rodada {rodada} de '
                                                                   f'{r["quem"]} não deixou comentário'))
    return titulo, ciclos, gerais, rodadas, status


def main():
    if len(sys.argv) != 2:
        print('uso: python3 ler_historico.py ARQUIVO.csv')
        sys.exit(2)
    caminho = sys.argv[1]
    linhas = ler(caminho)
    titulo, ciclos, gerais, rodadas, status = analisar(linhas)
    print(f'historico: {caminho} ({len(linhas)} linhas)')
    if titulo:
        print(f'issue: {titulo}')

    for c in ciclos:
        print()
        print(f'ciclo {c.numero}')
        for etapa, quando, texto in c.passos:
            print(f'  {etapa:<11} {hora(quando)}  {texto}')
        for n, tipo, texto in sorted(c.problemas):
            print(f'  PROBLEMA {tipo:<12} linha {n}: {texto}')

    agentes = {}
    for r in rodadas.values():
        if r['quem'] != BOARD:
            agentes[r['quem']] = agentes.get(r['quem'], 0) + 1
    mudancas = sum(1 for c in ciclos for e, _, t in c.passos if e == 'revisão' and 'mudança' in t)
    print()
    if agentes:
        partes = ', '.join(f'{a} {q}' for a, q in agentes.items())
        print(f'rodadas: {sum(agentes.values())} ({partes}); pedidos de mudança: {mudancas}')
    for n, tipo, texto in gerais:
        print(f'PROBLEMA {tipo:<12} linha {n}: {texto}')

    if not ciclos:
        print('sem ciclo: o histórico não tem a criação da issue')
        sys.exit(1)
    ultimo = ciclos[-1]
    antigos = sum(len(c.problemas) for c in ciclos[:-1])
    agora = len(ultimo.problemas) + len(gerais)
    if ultimo.fechou and ultimo.revisado and not ultimo.problemas:
        fim = 'fechou com revisão'
    elif ultimo.fechou:
        fim = 'fechou, mas não do jeito certo'
    else:
        fim = f'não fechou: a issue está em {status}'
        agora += 1
    print(f'último ciclo ({ultimo.numero}): {fim}')
    if antigos:
        print(f'ciclos anteriores: {antigos} problema(s), que ficam no histórico')
    print(f'{agora} problema(s) que valem agora')
    sys.exit(1 if agora else 0)


if __name__ == '__main__':
    main()
