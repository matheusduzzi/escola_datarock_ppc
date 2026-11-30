# O caso da aula 07: quanto cada agente pode gastar

## O pedido da Renata

Na quinta, 10/12/2026, depois da F1, a Renata abriu o resto da fila da semana de 7/12. Na sexta, 11/12, ela rodou uma vez a rotina "Triagem de issues" com "Run now", para testar. Na segunda, 14/12, de manhã, ela abriu Audit, na aba Costs, e me chamou:

"A conteudista gastou tanto quanto a revisao-tecnica, e trabalhou em três issues. Quero saber quanto cada agente pode gastar por mês, quantas issues um agente pode abrir para outro e quando a gente para. Antes de abrir a fila de janeiro."

A Renata coordena a escola e é o board. Na escola de estudo, quem faz o papel dela é você. O Paperclip mostra o custo em dólar, então a política também fala em dólar.

## O que tem nessa pasta

| Arquivo | Para que serve |
|---|---|
| `rodadas-escola.csv` | as rodadas da escola de 10/12 e 11/12, uma por linha, com o custo de cada uma (aula) |
| `issues-escola.csv` | as issues da escola, com quem abriu cada uma e de que issue ela saiu (aula) |
| `somar_custos.py` | soma o gasto de cada agente e conta as issues que cada pedido gerou |
| `politica-modelo.md` | o modelo da política de orçamento, em quatro partes, para copiar e preencher |
| `politica-escola.md` | a política da escola, que a aula monta |
| `rodadas-banca.csv` | as rodadas da banca de projetos de 14/12 a 16/12 (exercício) |
| `issues-banca.csv` | as issues da banca (exercício) |
| `rascunho-politica-banca.md` | o rascunho da política da banca, que a coordenacao-banca escreveu (exercício) |

## As colunas dos arquivos

| Coluna | O que é |
|---|---|
| `rodada` | o nome curto da rodada, como `t1` |
| `quando` | dia e hora, no horário de Brasília |
| `agente` | quem rodou |
| `issue` | a issue em que o agente trabalhou nessa rodada |
| `custo_usd` | quanto a rodada custou, em dólares, com ponto no lugar da vírgula |
| `criada_por` | quem abriu a issue: uma pessoa, uma rotina ou um agente |
| `pai` | a issue de cima, como aparece no painel |
| `criada_a_partir_de` | a issue em que o agente estava quando abriu essa; no painel, é a linha "Created from". Vazia quando quem abriu foi uma pessoa ou uma rotina |

Uma issue que um agente abre a partir de outra é uma **derivada**. A issue que uma pessoa ou uma rotina abriu é o **pedido**.

## A escola

### Rodadas de cada tipo de issue

Na semana de 7/12, cada tipo de issue gastou estas rodadas. A dúvida de aluno conta a volta da revisão, como na F1.

| Tipo de issue | Rodadas de cada agente | Veio da |
|---|---|---|
| dúvida de aluno sobre aula ou exercício | tutoria 2, revisao-tecnica 2 | F1 |
| gabarito que parece errado | revisao-tecnica 1, diretoria-academica 1 | F2 |
| reclamação de aluno, pedido que não é dúvida de aula | diretoria-academica 1 (quem revisa é a Renata) | F4, F5 |
| rascunho de dica, FAQ ou exercício | conteudista 1, revisao-tecnica 1 | F6, F7 |
| fechamento da semana | diretoria-academica 1 | estimativa da Renata |
| rodada da "Triagem de issues" | operacoes 1 | F12 |

### O que a Renata espera para janeiro

A escola volta do recesso na segunda, 4/1/2027. De 4/1 a 31/1 são 20 dias úteis e quatro sextas: 8, 15, 22 e 29.

| O que chega | Quantas em janeiro |
|---|---|
| dúvida de aluno sobre aula ou exercício | 40 |
| gabarito que parece errado | 4 |
| reclamação de aluno e pedido que não é dúvida de aula | 10, somando os dois |
| rascunho de dica, FAQ ou exercício | 8 |
| fechamento da semana | 4, um por sexta |
| rodada da "Triagem de issues" | 60: três por dia útil |

### As regras da Renata

- O orçamento de cada agente sai do custo médio por rodada, sem as rodadas da cascata, vezes as rodadas esperadas no mês. Em cima disso entra uma folga de 50%: multiplique por 1,5 e arredonde para cima, no dólar inteiro.
- O aviso fica em 80%, o padrão do Paperclip. A parada em 100% fica ligada em todos.
- O orçamento da empresa é a soma dos orçamentos dos agentes.
- A chave de estudo fica num workspace só da escola no Console do fornecedor. O limite mensal dessa chave fica 20% acima do orçamento da empresa, arredondado para cima no dólar.
- Cada pedido gera no máximo 1 derivada, e quem abre é o dono do pedido. Uma derivada não abre outra.
- Passar do orçamento é decisão da Renata. Está no `COMPANY.md` da escola.
- O recesso vai de quinta, 24/12, a domingo, 3/1. As rotinas param na quarta, 23/12, como no plano da aula 05.

## A banca de projetos (exercício)

### O pedido

Na quinta, 17/12, a Renata pediu a política da banca: "A banca rodou três dias. Quero a política dela no mesmo formato da escola, antes de janeiro. Me diz o que você mudou no rascunho da coordenacao-banca e por quê."

A banca é a outra empresa da aula 03, com quatro agentes: triagem, avaliacao, devolutiva e coordenacao-banca. Ela tem a chave de estudo dela, num workspace só da banca.

### Rodadas de cada projeto

| Trabalho | Rodadas de cada agente |
|---|---|
| projeto entregue | avaliacao 1 para avaliar e 1 para revisar a devolutiva; devolutiva 2: a primeira devolutiva e a resposta ao comentário do aluno |
| pedido de revisão de nota | avaliacao 1 |
| fechamento da semana da banca | coordenacao-banca 1 |
| rodada da "Triagem da banca" | triagem 1 |

### O que o Paulo espera para janeiro

| O que chega | Quantos em janeiro |
|---|---|
| projeto entregue | 30 |
| pedido de revisão de nota | 3 |
| fechamento da semana da banca | 4, um por sexta |
| rodada da "Triagem da banca" | 20: uma por dia útil, às 18h30 |

### As regras

As mesmas da escola, com duas diferenças. O pedido da banca é o projeto que o aluno entrega. A derivada que a banca espera de cada projeto é a devolutiva, que a avaliacao abre.

O pacote da aula 03 não traz orçamento. Na escola e na banca, nenhum agente tem cartão de orçamento ainda.
