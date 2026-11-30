# O caso da aula 04: a fila da escola

## O pedido da Renata

Na segunda, 7/12/2026, a escola de estudo tinha os cinco agentes com contrato. E tinha oito pedidos parados desde quinta. A Renata abriu a lista e disse:

"Antes de qualquer agente rodar, eu quero ver a fila. O que vai primeiro, o que espera o quê, quem pega e quando cada um vale."

A Renata coordena a escola e é o board.

## O que tem nessa pasta

| Arquivo | Para que serve |
|---|---|
| `fila-escola.csv` | a fila da semana de 7/12, que a aula monta |
| `fila-rascunho.csv` | o rascunho da fila da semana de 14/12, que a diretoria-academica montou (exercício) |
| `checar_fila.py` | lê uma fila com os contratos do pacote, aponta os problemas e mostra a ordem de trabalho |
| `checar_contratos.py` | o checador da aula 03; o `checar_fila.py` usa ele para saber o dono e quem revisa cada tipo |
| `pacote-escola-estudo/` | o pacote da escola de estudo com os contratos da aula 03 |

## As colunas da fila

| Coluna | O que vai nela |
|---|---|
| id | o id da issue na fila: F1, F2 na semana de 7/12, E1, E2 na de 14/12 |
| titulo | o pedido em uma linha |
| tipo | um dos sete tipos de issue do `COMPANY.md`, escrito do mesmo jeito |
| prioridade | critical, high, medium ou low, pela regra abaixo |
| dono | o dono do tipo no contrato |
| revisa | quem revisa o tipo no contrato |
| bloqueada_por | as issues que essa espera, separadas por ponto e vírgula; vazio se não espera nenhuma |
| pai | a issue que agrupa essa; vazio se não tem |
| status | todo se entra na rodada quando a fila abrir, backlog se fica parada até alguém mudar |
| pronto_quando | o que quem revisa olha nessa issue para saber que a entrega vale |

Texto com vírgula vai entre aspas. Edite o arquivo num editor de texto: a planilha pode mudar as aspas.

## As regras da Renata para a fila

Prioridade:

| Prioridade | Quando |
|---|---|
| critical | erro que pode chegar a todos os alunos de uma aula agora, como um gabarito que parece errado |
| high | aluno parado esperando resposta: dúvida e reclamação |
| medium | pedido de aluno que não trava o estudo, como certificado ou prazo |
| low | trabalho da escola que nenhum aluno espera: rascunho de dica, FAQ ou exemplo, e o fechamento da semana |

Espera:

- Uma issue espera outra quando precisa do resultado dela para valer. Dúvida e rascunho sobre um exercício com o gabarito em dúvida esperam o parecer.
- Dúvida de aluno não espera rascunho: a tutoria responde com o que a aula tem hoje.
- Pedido que vai para a Renata não espera o fechamento da semana.
- Quem é esperado fica com prioridade pelo menos igual à de quem espera.

Status:

- O fechamento da semana fica em backlog até sexta. O resto entra como todo.

## Os pedidos da semana de 7/12 (aula)

| Pedido | De quem |
|---|---|
| travou no exercício 2 de «Juntar tabelas» | Bruno, aluno |
| o gabarito do exercício 3 de «Agrupar e resumir» dá 412, e ela chegou em 409 | Carla, aluna |
| travou no exercício 3 de «Agrupar e resumir» | Diego, aluno |
| a dúvida dela ficou dois dias sem resposta | Elisa, aluna |
| quer a segunda via do certificado | Fábio, aluno |
| uma dica nova para o exercício 3 de «Agrupar e resumir», porque dois alunos travaram nele | revisao-tecnica |
| a pergunta do Bruno na FAQ de «Juntar tabelas», com a dica aprovada | Renata |
| o fechamento da semana, na sexta 11/12 | Renata |

## Os pedidos da semana de 14/12 (exercício)

| Pedido | De quem |
|---|---|
| o gabarito do exercício 1 de «Filtrar linhas» dá 57, e ela chegou em 75 | Helena, aluna |
| travou no exercício 1 de «Filtrar linhas» | Igor, aluno |
| travou no exercício 4 de «Juntar tabelas» | Júlia, aluna |
| uma dica nova para o exercício 1 de «Filtrar linhas», que use o parecer sobre o gabarito | revisao-tecnica |
| a dica nova do exercício 1 na FAQ de «Filtrar linhas», depois de aprovada | Renata |
| a resposta da tutoria não dizia de que aula era | Lucas, aluno |
| mais uma semana para entregar o projeto final | Marina, aluna |
| um exemplo novo para o exercício 4 de «Juntar tabelas» | revisao-tecnica |
| o fechamento da semana, na sexta 18/12 | Renata |

Na sexta, 11/12, a Renata cancelou um pedido repetido do Lucas, a E10. A diretoria-academica tirou essa linha do rascunho.

A Renata pediu: "Antes de criar qualquer issue, me mostra a ordem da semana e me diz o que você mudou no rascunho e por quê."
