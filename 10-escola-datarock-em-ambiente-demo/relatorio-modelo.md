# Relatório do caso: (id e título do pedido)

Para quem e para quando: (por exemplo, a Renata, no fechamento de sexta)

Copie este arquivo, troque o que está entre parênteses e apague as linhas de exemplo. Cada afirmação aponta o arquivo, a linha ou o comando de onde ela veio.

## 1. O pedido

| Campo | Valor |
|---|---|
| Pedido | (o que o aluno pediu, em uma linha) |
| Aluno | (o nome) |
| Tipo | (o tipo da lista do `COMPANY.md`) |
| Dono | (o dono pelo contrato) |
| Revisa | (quem revisa pelo contrato) |
| Pronto quando | (o pronto quando do contrato do dono) |
| Derivadas | (as issues que saíram do pedido, pela coluna `criada_a_partir_de`; "nenhuma" se não tem) |

## 2. O histórico

Cole as três últimas linhas da saída do `ler_historico.py` e o código de saída.

Depois, uma linha por etapa, na ordem. A coluna "Linha" diz em que linha do CSV está a prova. A linha 1 é a dos nomes das colunas.

| Etapa | Quando | Quem | O que aconteceu | Linha |
|---|---|---|---|---|
| (atribuição) | (04/01 08:30) | (operacoes, rodada o1) | (a triagem deu o tipo e o dono) | (4 e 5) |
| (execução) | | | | |
| (revisão) | | | | |
| (fechamento) | | | | |
| (depois do fechamento) | | | | |

## 3. O custo

Uma linha para o pedido e uma para cada derivada. A rodada entra na issue em que ela trabalhou, pela coluna `issue` das rodadas.

| Issue | O que é | Rodadas | Custo |
|---|---|---|---|
| (o pedido) | | | |
| (cada derivada) | | | |
| Total do pedido | | | |

- O que ficou fora da conta, e por quê:
- O esperado para esses tipos de issue, pela tabela do caso:
- A cascata: a linha do pedido e a última linha da saída do `somar_custos.py`, com o código de saída.

## 4. A avaliação

Um critério por linha, os cinco do projeto final. "Atende?" é sim ou não. A prova é o arquivo, a linha ou o comando.

| Critério | Atende? | A prova |
|---|---|---|
| Correção: a resposta está certa e seguiu o contrato | | |
| Rastro: o histórico mostra quem pegou, trabalhou, revisou e fechou | | |
| Repetição: outra pessoa chega aos mesmos números | | |
| Falhas: o erro e o bloqueio aparecem com a causa e o que foi feito | | |
| Limites: o custo ficou no esperado e nenhuma issue abriu issues demais | | |

## 5. O aluno e o que falta

- O que o aluno disse depois da resposta, e em que linha:
- O que ninguém sabe ainda, e a pergunta que tira a dúvida:
- O que a equipe não resolve, e de quem é:
- O que a Renata decide agora, com as opções:
