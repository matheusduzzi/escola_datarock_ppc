# Histórico da issue F1: Bruno travou no exercício 2 de «Juntar tabelas»

## 1. A issue

| Campo | Valor |
|---|---|
| Pedido | o Bruno travou no exercício 2 de «Juntar tabelas» |
| Dono | tutoria |
| Revisa | revisao-tecnica |
| Pronto quando | a dica fala do exercício 2 de «Juntar tabelas», não traz a consulta inteira e termina com uma pergunta para o Bruno |
| Arquivo do histórico | `historico-F1.csv` |

## 2. O ciclo

| Etapa | Quando | Quem | O que aconteceu | Linha |
|---|---|---|---|---|
| atribuição | 07/12 15:10 | board | a F1 entrou na fila em backlog, sem responsável | 2 |
| atribuição | 07/12 15:42 | board | a revisao-tecnica entrou como revisor | 3 |
| atribuição | 10/12 09:00 | board | a F1 foi para todo, com a tutoria como responsável | 4 |
| execução | 10/12 09:01 a 09:04 | tutoria, rodada t1 | pegou a issue, escreveu a primeira dica e pediu done; a issue foi para in_review, com a revisao-tecnica | 5 a 7 |
| revisão | 10/12 09:07 | revisao-tecnica, rodada r1 | pediu mudança: a dica dava o passo inteiro e o resultado; a issue voltou para a tutoria | 8 e 9 |
| execução | 10/12 09:11 | tutoria, rodada t2 | escreveu a segunda dica e pediu done; a issue foi para in_review | 10 e 11 |
| revisão | 10/12 09:15 | revisao-tecnica, rodada r2 | aprovou, dizendo as três partes do pronto quando | 12 |
| fechamento | 10/12 09:15 | revisao-tecnica, rodada r2 | done | 13 |

## 3. O que o leitor apontou

Última linha: `0 problema(s) que valem agora`, código de saída 0.

| Problema | Linha | O que quer dizer |
|---|---|---|
| nenhum | | o ciclo seguiu as regras: quem pegou foi o responsável, cada rodada comentou, a revisão foi de outro agente e quem fechou foi quem revisa |

## 4. O que eu li e o leitor não vê

O último comentário da tutoria é o da linha 10.

| Parte do pronto quando | Atende? | Linha |
|---|---|---|
| a dica fala do exercício 2 de «Juntar tabelas» | sim | 10 |
| não traz a consulta inteira | sim: não tem consulta nem resultado | 10 |
| termina com uma pergunta para o Bruno | sim: "Que tipo de junção guarda os clientes que não têm par em pedidos?" | 10 |

O pedido de mudança da linha 8 diz o que faltou (a dica dava o resultado, 17 clientes). A aprovação da linha 12 diz as três partes que a revisao-tecnica olhou. A primeira dica, da linha 6, não atendia: ela dava o passo inteiro e o resultado. Ela continua no histórico, e é por isso que dá para ver por que houve um pedido de mudança.

## 5. A resposta para a Renata

- A entrega vale? Sim: a dica da linha 10 atende as três partes do pronto quando, e quem fechou foi a revisao-tecnica, depois de revisar.
- Quantas rodadas, de quem, e quantos pedidos de mudança: 4 rodadas (tutoria 2, revisao-tecnica 2) e 1 pedido de mudança.
- O que fazer agora, e quem decide: nada na F1. Com a F1 em done, a F7 não espera mais nada. A Renata decide quando abrir as outras issues da fila.
