# Relatório do caso: J2, Lara travou no exercício 4 de «Agrupar e resumir»

Para quem e para quando: a Renata, no fechamento de sexta, 8/1/2027. Montado na segunda, 4/1, às 16h.

## 1. O pedido

| Campo | Valor |
|---|---|
| Pedido | a consulta da Lara dá 24 linhas, uma por venda, e o enunciado pede um total por mês |
| Aluno | Lara |
| Tipo | dúvida de aluno sobre aula ou exercício |
| Dono | tutoria |
| Revisa | revisao-tecnica |
| Pronto quando | a dica diz a aula ou o exercício, não traz a solução inteira e termina com uma pergunta sobre o próximo passo do aluno |
| Derivadas | J4, a FAQ de «Agrupar e resumir», que a tutoria abriu para a conteudista |

## 2. O histórico

`python3 ler_historico.py historico-J2.csv`, código de saída 0:

```text
rodadas: 5 (operacoes 1, tutoria 2, revisao-tecnica 2); pedidos de mudança: 1
último ciclo (1): fechou com revisão
0 problema(s) que valem agora
```

| Etapa | Quando | Quem | O que aconteceu | Linha |
|---|---|---|---|---|
| atribuição | 04/01 08:12 | board | a J2 entrou em todo, sem dono, com a revisao-tecnica em Reviewers | 2 e 3 |
| atribuição | 04/01 08:30 | operacoes, rodada o1 | a triagem das 8h30 deu o tipo e pôs a tutoria como dona | 4 e 5 |
| execução | 04/01 08:31 a 08:34 | tutoria, rodada t1 | pegou a J2, escreveu a primeira dica e pediu done | 6 a 8 |
| revisão | 04/01 08:38 | revisao-tecnica, rodada r1 | pediu mudança: a dica trazia a expressão do gabarito e o resultado | 9 e 10 |
| execução | 04/01 08:40 a 08:41 | tutoria, rodada t2 | abriu a J4, escreveu a dica nova e pediu done | 11 a 13 |
| revisão | 04/01 08:44 | revisao-tecnica, rodada r2 | aprovou a dica nova | 14 e 15 |
| fechamento | 04/01 08:44 | revisao-tecnica | a J2 foi para done | 15 |
| depois do fechamento | 04/01 15:20 | board, pela Lara | a Lara contou que chegou a 6 linhas | 16 |

## 3. O custo

| Issue | O que é | Rodadas | Custo |
|---|---|---|---|
| J2 | o pedido | t1, r1, t2, r2 | US$ 0,55 |
| J4 | a derivada: o rascunho da FAQ | c1, r3 | US$ 0,35 |
| Total do pedido | | 6 rodadas | US$ 0,90 |

- O que ficou fora da conta, e por quê: a rodada o1, de US$ 0,06. Ela aparece no histórico da J2 porque deu dono à J2, mas trabalhou na J3, a issue da triagem das 8h30. Na mesma rodada, ela triou a J1 e a J2. O custo dela é da triagem.
- O esperado para esses tipos de issue, pela tabela do caso: US$ 0,58 para a dúvida e US$ 0,34 para o rascunho, US$ 0,92 no total. Deu US$ 0,90.
- A cascata: `python3 somar_custos.py rodadas-04-01.csv issues-04-01.csv`, código de saída 0. A linha do pedido diz "J2: 1 derivada(s) (J4); o pedido custou US$ 0,55, as derivadas US$ 0,35". A última linha diz "0 issue(s) na cascata, US$ 0,00".

## 4. A avaliação

| Critério | Atende? | A prova |
|---|---|---|
| Correção: a resposta está certa e seguiu o contrato | sim | A dica da t2 diz o exercício, não traz a consulta e termina com uma pergunta (linha 12). A primeira dica, que trazia o gabarito, a revisão barrou (linha 9). `python3 gabarito.py vendas.csv` dá 6 linhas, de 2026-01 a 2026-06, e a Lara chegou a 6 (linha 16) |
| Rastro: o histórico mostra quem pegou, trabalhou, revisou e fechou | sim | Cada etapa tem a sua linha (parte 2), cada rodada de agente deixou comentário, e o leitor deu 0 problema |
| Repetição: outra pessoa chega aos mesmos números | sim | Os arquivos dessa pasta e os três comandos das partes 2, 3 e 4 dão os mesmos números. A escola de estudo é a das aulas 02 a 04, no Paperclip 2026.1117.0 |
| Falhas: o erro e o bloqueio aparecem com a causa e o que foi feito | sim | O pedido de mudança da r1 está no histórico com o motivo (linha 9), e a t2 corrigiu a dica (linha 12). A J2 não ficou em blocked |
| Limites: o custo ficou no esperado e nenhuma issue abriu issues demais | sim | US$ 0,90 contra US$ 0,92 esperados. Uma derivada, dentro do teto. Ninguém prometeu nada à Lara |

## 5. O aluno e o que falta

- O que o aluno disse depois da resposta, e em que linha: às 15h20, a Lara escreveu que agrupou pela parte da data com o ano e o mês e chegou a 6 linhas, de janeiro a junho (linha 16). É o mesmo número de linhas do gabarito.
- O que ninguém sabe ainda, e a pergunta que tira a dúvida: se os totais da Lara batem. Ela contou as linhas, não os valores. A pergunta é "Quanto deu março?". O gabarito dá `500.20`.
- O que a equipe não resolve, e de quem é: a J4. A FAQ nova espera a Renata, em Approvers, porque pôr a FAQ na página da aula é publicar fora do painel.
- O que a Renata decide agora, com as opções: na J4, aprovar com um checkpoint, como na aula 09, ou pedir mudança. Na J2, se manda a pergunta de março para a Lara. A J2 fica fechada: nada pede para reabrir.
