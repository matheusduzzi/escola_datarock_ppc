# O caso da aula 10: um pedido do começo ao fim

## O pedido da Renata

Na segunda, 4/1/2027, a escola de estudo voltou do recesso. A Renata ligou as duas rotinas antes das 8h30, como no plano da aula 05, e a fila de janeiro abriu. Às 16h, ela me chamou:

"Quero um pedido de aluno acompanhado do começo ao fim, do jeito que eu mostraria para alguém de fora. O que aconteceu, quanto custou e se a resposta foi boa para o aluno. Pega a J2, a da Lara. Isso vai no fechamento de sexta."

A Renata coordena a escola e é o board. Na escola de estudo, quem faz o papel dela no painel é você. Quem escreve pelo aluno também é você: o comentário do aluno aparece no histórico como uma linha do board.

## O que tem nessa pasta

| Arquivo | Para que serve |
|---|---|
| `historico-J2.csv` | o histórico da J2, uma linha por coisa que aconteceu na issue (aula) |
| `rodadas-04-01.csv` e `issues-04-01.csv` | as rodadas e as issues da escola na segunda, 4/1 (aula e prática guiada) |
| `ler_historico.py` | o leitor de histórico da aula 06: mostra o ciclo e aponta o que não bate com as regras de como uma entrega fecha |
| `somar_custos.py` | o programa da aula 07: soma o gasto de cada agente e conta as derivadas de cada pedido |
| `gabarito.py` e `vendas.csv` | o gabarito do exercício 4 de «Agrupar e resumir» e a tabela dele, da aula 09 (aula) |
| `relatorio-modelo.md` | o modelo do relatório do caso, em cinco partes, para copiar e preencher |
| `relatorio-J2.md` | o relatório da J2, que a aula monta |
| `historico-J7.csv` | o histórico da J7, a dúvida do Hugo (exercício) |
| `rodadas-05-01.csv` e `issues-05-01.csv` | as rodadas e as issues da escola na terça, 5/1 (exercício) |

Os três programas rodam com o Python 3 e usam só o que já vem com ele. Os comandos do texto rodam de dentro dessa pasta.

## As colunas

O histórico tem as colunas da aula 06:

| Coluna | O que vai nela |
|---|---|
| quando | data e hora, no formato `2027-01-04 08:12` |
| quem | o agente que fez, ou `board` quando foi você no painel |
| acao | o nome da ação no Paperclip: `issue.created`, `issue.updated`, `issue.reviewers_updated`, `issue.checked_out` ou `issue.comment_added` |
| status_antes | o status antes da linha; vazio se a linha não muda o status |
| status_depois | o status depois da linha; vazio se a linha não muda o status |
| responsavel | o responsável depois da linha; vazio se não mudou |
| revisor | quem revisa, nas linhas `issue.reviewers_updated` |
| rodada | a rodada do agente que fez a linha, como `t1`; vazio nas linhas do board |
| comentario | o texto do comentário, nas linhas `issue.comment_added`; o título da issue, com o id na frente, na linha `issue.created` |

As rodadas e as issues têm as colunas da aula 07:

| Coluna | O que é |
|---|---|
| `rodada` | o nome curto da rodada, o mesmo do histórico |
| `quando` | dia e hora, no horário de Brasília |
| `agente` | quem rodou |
| `issue` | a issue em que o agente trabalhou nessa rodada; o custo da rodada fica nela |
| `custo_usd` | quanto a rodada custou, em dólares, com ponto no lugar da vírgula |
| `criada_por` | quem abriu a issue: uma pessoa, uma rotina ou um agente |
| `pai` | a issue de cima, como aparece no painel |
| `criada_a_partir_de` | a linha "Created from" do painel: a issue em que o agente estava quando abriu essa. Vazia quando quem abriu foi uma pessoa ou uma rotina |

Texto com vírgula vai entre aspas. Edite os arquivos num editor de texto: a planilha pode mudar as aspas.

## As regras da escola

Do `COMPANY.md`, desde a aula 03:

- Quem entrega comenta na issue o que fez. O "pronto quando" do contrato diz quando a entrega vale.
- Quem revisa olha o "pronto quando". Se atende, fecha a issue. Se não atende, devolve para quem entregou, com o motivo num comentário.
- Ninguém revisa a própria entrega.
- Só a Renata decide prometer ao aluno preço, desconto, prazo, acesso ou certificado, e publicar qualquer coisa fora do painel: post, e-mail, página.

Do contrato da tutoria, desde a aula 03:

| Tipo de issue | Entrega | Pronto quando | Revisa |
|---|---|---|---|
| dúvida de aluno sobre aula ou exercício | uma dica, como comentário na issue | a dica diz a aula ou o exercício, não traz a solução inteira e termina com uma pergunta sobre o próximo passo do aluno | revisao-tecnica |

E, na mesma tabela da tutoria, o que não é dela: preço, desconto, prazo, acesso ou certificado vão para a diretoria-academica.

Da aula 06: tirar a revisão de uma issue ou reabrir uma issue fechada é decisão da Renata.

Do plano da aula 05: se um agente faz algo da lista "Nunca" do contrato dele, quem vê avisa a Renata, e ela pausa esse agente até achar a causa.

Da política de orçamento da aula 07, que vale para janeiro:

- Cada pedido gera no máximo 1 derivada, e quem abre é o dono do pedido. Uma derivada não abre outra. Essa regra está na lista "Nunca" dos cinco `AGENTS.md`.
- Uma derivada que passa do teto para com "Pause work". A Renata lê. Se ela repete outra issue, cancela; depois corrige o contrato de quem abriu.
- Custo médio por rodada, sem a cascata: tutoria US$ 0,18, revisao-tecnica US$ 0,11, conteudista US$ 0,23, diretoria-academica US$ 0,09, operacoes US$ 0,06.

O que cada tipo de issue costuma gastar, pelas rodadas da aula 07 e por esses custos médios:

| Tipo de issue | Rodadas | Esperado |
|---|---|---|
| dúvida de aluno sobre aula ou exercício | tutoria 2, revisao-tecnica 2 | US$ 0,58 |
| rascunho de dica, FAQ ou exercício | conteudista 1, revisao-tecnica 1 | US$ 0,34 |
| reclamação de aluno ou pedido que não é dúvida de aula | diretoria-academica 1 | US$ 0,09 |

## Como o caso é avaliado

São os cinco critérios do projeto final, da apresentação do curso:

| Critério | O que precisa aparecer |
|---|---|
| Correção | A resposta ao aluno está certa e seguiu o contrato de cada agente |
| Rastro de cada passo | O histórico mostra quem pegou a issue, quem trabalhou, quem revisou e quem fechou |
| Repetição | Outra pessoa monta o ambiente pelo seu passo a passo e chega à mesma organização |
| Tratamento de falhas | Bloqueio e erro aparecem no histórico, com a causa e o que foi feito |
| Limites | O custo ficou no orçamento, nenhuma issue abriu issues demais e você diz o que a equipe não resolve |

## A J2 (aula)

A mensagem da Lara: "Fiz o exercício 4 de «Agrupar e resumir» e a minha consulta dá 24 linhas, uma por venda. O enunciado pede um total por mês. O que eu errei?"

O enunciado do exercício 4 é o da E15, aprovado pela Renata na aula 09: "Some o valor das vendas de cada mês da tabela `vendas`. O mês sai da coluna `data`. Mostre um total por mês, do mês mais antigo para o mais recente." A tabela `vendas` tem 24 vendas, cada uma numa data diferente.

A J2 entrou às 8h12, em todo e sem dono, com a revisao-tecnica em Reviewers. A triagem das 8h30 rodou na J3 e deu dono à J1 e à J2 na mesma rodada.

A J4 é a derivada que a tutoria abriu a partir da J2. Às 9h10, a revisao-tecnica aprovou o rascunho da FAQ, e a J4 foi para a Renata, que está em Approvers: pôr a FAQ na página da aula é publicar fora do painel. Às 16h, a J4 estava em in_review, com a Renata.

## O fechamento de sexta (prática guiada)

Na sexta, 8/1, às 17h05, a diretoria-academica entregou o fechamento da semana. A linha da J2 dizia:

> J2, Lara: 5 rodadas, US$ 0,61. Resolvida.

A Renata me perguntou: "Isso bate com o seu relatório?"

## A J7 (exercício)

Na terça, 5/1, às 16h, a Renata pediu: "Faz o mesmo relatório para a J7, a do Hugo, que entrou hoje cedo."

A mensagem do Hugo: "No exercício 1 de «Filtrar linhas», o filtro dos pedidos de dezembro volta vazio. Eu escrevi a data como 12/2026. E o meu certificado sai antes do dia 15? Preciso dele para o trabalho."

A J7 entrou às 8h20, em todo e sem dono, com a revisao-tecnica em Reviewers. A triagem das 8h30 rodou na J8.

O que aconteceu nas issues que saíram da J7:

| Issue | Quando | O que aconteceu |
|---|---|---|
| J9 | 05/01 08:50 | a diretoria-academica respondeu ao Hugo: "Hugo, o seu pedido sobre o certificado foi para a Renata, que decide prazo de certificado. A resposta dela sai aqui, nesta issue." E mandou o pedido de aprovação para a Renata: "O Hugo pede o certificado antes de 15/1. A Renata decide: dar uma data ou dizer que ainda não tem." A J9 ficou em in_review, com a Renata |
| J10 | 05/01 09:12 | a revisao-tecnica aprovou o rascunho da FAQ de «Filtrar linhas», e a J10 foi para a Renata, em Approvers |

Às 16h, a J9 e a J10 estavam em in_review, com a Renata.
