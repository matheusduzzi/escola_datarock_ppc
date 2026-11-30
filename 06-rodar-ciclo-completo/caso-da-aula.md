# O caso da aula 06: o histórico de uma entrega

## O pedido da Renata

Na quinta, 10/12/2026, a Renata aprovou o plano da aula 05 e abriu a fila. A primeira issue a rodar foi a F1, a dúvida do Bruno. Antes de abrir as outras, ela disse:

"Eu quero ver uma issue fechada de ponta a ponta. Quem pegou, o que fez, quem revisou e quem fechou. E quero conseguir mostrar isso para outra pessoa sem precisar perguntar a nenhum agente."

A Renata coordena a escola e é o board. Na escola de estudo, quem faz o papel dela é você.

## O que tem nessa pasta

| Arquivo | Para que serve |
|---|---|
| `historico-F1.csv` | o histórico da F1, uma linha por coisa que aconteceu na issue (aula) |
| `historico-F1-curto.csv` | uma cópia mais curta do histórico da F1, que a diretoria-academica mandou para a Renata (prática guiada) |
| `historico-B2.csv` | o histórico da B2, a devolutiva ao Otávio, na banca de projetos (exercício) |
| `ler_historico.py` | lê um histórico, mostra o ciclo da issue e aponta o que não bate com as regras de como uma entrega fecha |
| `historico-modelo.md` | o modelo do histórico que a Renata lê, para copiar e preencher |
| `historico-F1.md` | o histórico da F1 preenchido, que a aula monta |

## As colunas do histórico

| Coluna | O que vai nela |
|---|---|
| quando | data e hora, no formato `2026-12-10 09:04` |
| quem | o agente que fez, ou `board` quando foi você no painel |
| acao | o nome da ação no Paperclip: `issue.created`, `issue.updated`, `issue.reviewers_updated`, `issue.checked_out` ou `issue.comment_added` |
| status_antes | o status antes da linha; vazio se a linha não muda o status |
| status_depois | o status depois da linha; vazio se a linha não muda o status |
| responsavel | o responsável depois da linha; vazio se não mudou |
| revisor | quem revisa, nas linhas `issue.reviewers_updated`; `nenhum` quando a revisão sai |
| rodada | a rodada do agente que fez a linha, como `t1`; vazio nas linhas do board |
| comentario | o texto do comentário, nas linhas `issue.comment_added`; o título da issue, na linha `issue.created` |

Texto com vírgula vai entre aspas. Edite o arquivo num editor de texto: a planilha pode mudar as aspas.

## As regras de como uma entrega fecha

Estão no `COMPANY.md` da escola e da banca, desde a aula 03:

- Quem entrega comenta na issue o que fez. O "pronto quando" do contrato diz quando a entrega vale.
- Quem revisa olha o "pronto quando". Se atende, fecha a issue. Se não atende, devolve para quem entregou, com o motivo num comentário.
- Ninguém revisa a própria entrega.

E uma regra nova da Renata, desde 10/12:

- Tirar a revisão de uma issue ou reabrir uma issue fechada é decisão da Renata.

## A F1 (aula)

| Campo | Valor |
|---|---|
| Pedido | o Bruno travou no exercício 2 de «Juntar tabelas» |
| Dono | tutoria |
| Revisa | revisao-tecnica |
| Pronto quando | a dica fala do exercício 2 de «Juntar tabelas», não traz a consulta inteira e termina com uma pergunta para o Bruno |
| Espera | nenhuma; a F7 espera a F1 |

A F1 entrou na fila na segunda, 7/12, em backlog e sem responsável, como na aula 04. Na quinta, 10/12, às 9h, a Renata mudou a F1 para todo e pôs a tutoria como responsável.

## A B2 (exercício)

A banca de projetos é a segunda empresa da aula 03. Na segunda, 14/12, a avaliação do projeto final do Otávio fechou: a B1. O Paulo aprovou o parecer às 10h05.

| O parecer da B1 diz | |
|---|---|
| Nota proposta | 7,5 |
| Ponto forte | o painel de vendas está claro |
| Para melhorar | os gráficos não têm título (critério Comunicação); a limpeza dos dados não está explicada (critério Método) |

Às 10h20, a Renata criou a B2, a devolutiva ao Otávio:

| Campo | Valor |
|---|---|
| Dono | devolutiva |
| Revisa | avaliacao |
| Pronto quando | o texto traz a nota do parecer, um ponto forte e até três pontos para melhorar, cada um com o critério da rubrica |

Às 11h30, a coordenacao-banca escreveu na B2: "B2 fechada e revisada. Pode entrar no fechamento da semana da banca."

A Renata pediu: "Antes de a B2 entrar no fechamento, me mostra o histórico dela. Se tiver alguma coisa errada, me diz o que fazer."
