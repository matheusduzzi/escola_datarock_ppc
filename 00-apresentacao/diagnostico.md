# Por onde começar

Leia o [caso](caso.md) e escreva suas respostas numa cópia de [minhas-respostas.md](minhas-respostas.md). Pode responder em tópicos. Não tem nota: as respostas mostram o que você precisa praticar primeiro.

Faça as tarefas sem perguntar a uma IA. O objetivo é ver como você pensa uma equipe de agentes antes de aprender o jeito do curso. Só a tarefa 1 usa o terminal. Nas outras, abra os arquivos num editor de texto ou numa planilha.

## Tarefa 1: terminal, arquivos e Python

Abra o terminal e entre na pasta `00-apresentacao` do kit. Se nunca usou o terminal, siga antes a [preparação](preparacao.md). Rode estes três comandos, um de cada vez:

```
python3 --version
ls
python3 contar_fila.py
```

Anote:

- a versão do Python que apareceu;
- quantos arquivos o `ls` listou;
- quantas issues estão na fila e quantas estão em cada status;
- quantas issues estão sem dono.

## Tarefa 2: o que a tutoria pode fazer

Leia P1 a P5. Para cada permissão, diga se você libera, nega ou libera só com a aprovação da Renata. Diga o motivo em uma frase.

## Tarefa 3: quem decide

Leia D1 a D6. Para cada decisão, diga quem decide: um agente (qual) ou a Renata. Depois diga o que as decisões da Renata têm em comum.

## Tarefa 4: a cópia está separada da escola de verdade?

Leia C1 a C6. Diga quais itens ligam a cópia de estudo a alguém de verdade ou expõem um segredo. Para cada um, diga o que você troca.

## Tarefa 5: contratos dos agentes

Leia K1 a K3. Ache o escopo que invade o trabalho de outro agente e o contrato que não diz quando a entrega vale. Reescreva os dois em uma linha cada.

## Tarefa 6: a fila

Abra `issues.csv`. Responda:

- quais issues em `todo` esperam outra issue terminar;
- qual issue não tem dono;
- quais issues não dizem quando a entrega vale;
- qual issue você começaria primeiro e por quê.

## Tarefa 7: o que acorda cada agente

Leia J1 a J3. Para cada trabalho, diga o que faz o agente começar: a chegada de uma issue, um horário fixo ou olhar de tempos em tempos. Diga qual dos três você trocaria e por quê. Diga também uma situação em que você pausaria a rotina J2.

## Tarefa 8: o histórico de uma entrega

Use `issues.csv` e `eventos.csv`. Ache a issue que foi fechada como pronta sem passar pela revisão técnica. Diga como você achou.

## Tarefa 9: custo e cascata

Some o custo de cada agente na semana, a partir de `eventos.csv`. Diga qual agente passou do orçamento e por quanto. Depois ache a issue de aluno que gerou mais issues derivadas do que a regra deixa.

## Tarefa 10: a issue travada

Olhe a DEMO-9 nos dois arquivos. Diga por que ela travou, quantas vezes trocou de dono e o que você faria primeiro para destravar.

## Tarefa 11: aprovar ou devolver

Leia E1 e E2. Para cada fechamento, diga se a Renata aprova agora ou devolve. Se devolve, diga o que falta.

## Tarefa 12: do pedido do aluno à resposta revisada

O pedido do Bruno é a DEMO-1, e a revisão da resposta é a DEMO-2. Responda:

- quantas vezes algum agente acordou e trabalhou nessas duas issues;
- quanto custou, somando as duas;
- uma pergunta que você faria para saber se a resposta foi boa para o Bruno.

## Como usar suas respostas

| Se você travou na | Estude primeiro |
|---|---|
| Tarefa 1 | a [preparação](preparacao.md), antes da aula 01 |
| Tarefa 2 | a aula «Permissões e isolamento» do curso Agentes autônomos na prática, ou o curso Agentes de IA em produção |
| Tarefa 3 | a aula 01, Empresa, agentes e issues |
| Tarefa 4 | a aula 02, Preparar ambiente demo |
| Tarefa 5 | a aula 03, Montar empresa |
| Tarefa 6 | a aula 04, Planejar fila de trabalho |
| Tarefa 7 | a aula 05, Rotinas e heartbeats |
| Tarefa 8 | a aula 06, Rodar ciclo completo |
| Tarefa 9 | a aula 07, Custo e cascata |
| Tarefa 10 | a aula 08, Investigar bloqueio e falha |
| Tarefa 11 | a aula 09, Aprovar com provas do resultado |
| Tarefa 12 | a aula 10, Escola Datarock em ambiente demo |

Se acertou quase tudo, comece pela aula 01 do mesmo jeito: ela monta a escola de agentes que o curso inteiro usa.
