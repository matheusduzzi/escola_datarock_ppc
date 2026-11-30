# O caso da aula 08: a issue que parou

## O pedido da Renata

Na terça, 15/12/2026, às 9h, a Renata abriu a lista de issues paradas da escola. A E10, a dúvida da Nina, estava em blocked desde a manhã de segunda. A Nina não tinha recebido nada. A Renata me chamou:

"A E10 está parada desde ontem e ninguém me avisou. Quero saber por que ela parou, o que precisa acontecer para andar e o que a gente muda para isso não voltar. E quero isso escrito, para eu mostrar no fechamento de sexta."

A Renata coordena a escola e é o board. Na escola de estudo, quem faz o papel dela é você.

## O que tem nessa pasta

| Arquivo | Para que serve |
|---|---|
| `historico-E10.csv` | o histórico da E10 até a manhã de terça (aula) |
| `issues-escola.csv` | as issues que chegaram à escola na semana de 14/12 depois da fila da aula 04 (aula) |
| `historico-E10-proposta.csv` e `issues-escola-com-E15.csv` | a proposta da diretoria-academica para destravar a E10 (prática guiada) |
| `historico-E10-depois.csv` | o histórico da E10 depois da correção (aula) |
| `investigar.py` | lê um histórico e a lista de issues e aponta troca de dono demais, vai e volta e espera que não anda |
| `registro-modelo.md` | o modelo do registro de causa, em cinco partes, para copiar e preencher |
| `registro-E10.md` | o registro de causa da E10, que a aula monta |
| `historico-B14.csv` e `issues-banca.csv` | o histórico da B14, na banca de projetos, e as issues da banca (exercício) |

## As colunas do histórico

São as colunas do histórico da aula 06, com duas a mais: `bloqueada_por` e `desbloqueio`.

| Coluna | O que vai nela |
|---|---|
| quando | data e hora, no formato `2026-12-14 08:30` |
| quem | o agente que fez, ou `board` quando foi você no painel |
| acao | o nome da ação no Paperclip: `issue.created`, `issue.updated`, `issue.reviewers_updated`, `issue.checked_out` ou `issue.comment_added` |
| status_antes | o status antes da linha; vazio se a linha não muda o status |
| status_depois | o status depois da linha; vazio se a linha não muda o status |
| responsavel | o dono depois da linha; vazio se não mudou |
| revisor | quem revisa, nas linhas `issue.reviewers_updated` |
| bloqueada_por | as issues do campo "Blocked by" depois da linha, separadas por espaço; `nenhum` quando o campo fica vazio; vazio se não mudou |
| desbloqueio | quem destrava e o que precisa fazer, como `tutoria: esperar a resposta do Paulo`; só nas linhas que põem a issue em blocked |
| rodada | a rodada do agente que fez a linha, como `t1`; vazio nas linhas do board |
| comentario | o texto do comentário, nas linhas `issue.comment_added`; o título da issue, com o id na frente, na linha `issue.created` |

Texto com vírgula vai entre aspas. Edite o arquivo num editor de texto: a planilha pode mudar as aspas.

## As colunas da lista de issues

| Coluna | O que vai nela |
|---|---|
| id | o id da issue, como `E10` |
| titulo | o título |
| prioridade | `critical`, `high`, `medium` ou `low` |
| dono | o dono agora; vazio se não tem |
| status | o status agora |

A lista mostra as issues como estão agora, não como estavam quando cada linha do histórico aconteceu.

## As regras da escola

Do `COMPANY.md`, desde a aula 03:

- Quem entrega comenta na issue o que fez. O "pronto quando" do contrato diz quando a entrega vale.
- Quem revisa olha o "pronto quando". Se atende, fecha a issue. Se não atende, devolve para quem entregou, com o motivo num comentário.
- Mudar quem cuida de cada tipo de issue é decisão da Renata. Tipo novo também.

Do contrato da operacoes, desde a aula 03: issue que já trocou de dono vai para a diretoria-academica. A Renata quer essa regra para todos os agentes, e o `investigar.py` usa ela assim: depois da primeira troca de dono entre agentes, a próxima vai para a diretoria-academica.

Da fila, desde a aula 04: quem é esperado fica com prioridade pelo menos igual à de quem espera. Dúvida de aluno não espera rascunho.

Da política de orçamento, desde a aula 07: cada pedido gera no máximo 1 derivada, e quem abre é o dono do pedido.

## A E10 (aula)

| Campo | Valor |
|---|---|
| Pedido | a Nina travou no exercício 4 de «Agrupar e resumir» |
| Tipo | dúvida de aluno sobre aula ou exercício |
| Prioridade | high |
| Dono | tutoria |
| Revisa | revisao-tecnica |
| Pronto quando | a dica diz a aula ou o exercício, não traz a solução inteira e termina com uma pergunta sobre o próximo passo do aluno |

O que a Nina escreveu: "O exercício 4 manda somar as vendas de cada mês pela coluna mes. A minha tabela não tem essa coluna. Travei."

O enunciado do exercício 4 diz: "Some o valor das vendas de cada mês, usando a coluna `mes` da tabela `vendas`." A tabela `vendas` tem as colunas `id`, `data`, `cliente` e `valor`. O gabarito dá 6 totais, de janeiro a junho, com o mês tirado da coluna `data`.

A E10 entrou na segunda, 14/12, às 8h05, em todo e sem dono, com a revisao-tecnica em Reviewers. A triagem das 8h30 deu o dono.

## A B14 (exercício)

A banca de projetos é a segunda empresa da aula 03. O parecer da B1, o projeto final do Otávio, deu 7,5. No critério Método, ele diz: "a limpeza dos dados não está explicada". A devolutiva ao Otávio, a B2, fechou na segunda, 14/12, com a nota 7,5.

Na quinta, 17/12, às 9h, a Renata abriu a B14 com o pedido do Otávio. O pedido está na linha 3 do `historico-B14.csv`.

Do `COMPANY.md` da banca:

- Só o Paulo decide a nota final de cada projeto e o pedido de revisão de nota.
- Mudar quem cuida de cada tipo de issue é decisão da Renata.

Dos contratos da banca, desde a aula 03:

| Contrato | O que diz |
|---|---|
| triagem, "Para quem vai cada tipo" | pedido de revisão de nota: coordenacao-banca |
| triagem, "O que não é seu" | projeto que já trocou de dono: coordenacao-banca |
| avaliacao, "O que não é seu" | aluno que contesta a nota: coordenacao-banca |
| devolutiva, "O que não é seu" | nota de um projeto: avaliacao; aluno que contesta a nota: coordenacao-banca |
| coordenacao-banca, pedido de revisão de nota | Entrega: a resposta ao aluno na issue, dizendo que o pedido foi para o Paulo, e o pedido de decisão para o Paulo com a nota, o critério contestado e o argumento do aluno. Pronto quando: nada foi prometido ao aluno e o pedido de decisão traz a nota, o critério da rubrica contestado e o argumento do aluno. Revisa: Paulo |

Na banca, a segunda troca de dono vai para a coordenacao-banca. Por isso o exercício roda o `investigar.py` com `--escala coordenacao-banca`.

Na sexta, 18/12, às 9h30, a Renata pediu: "A B14 está parada desde ontem à noite. Me diz por que, corrige e escreve o registro de causa, como o da E10."
