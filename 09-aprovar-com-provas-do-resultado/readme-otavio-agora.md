# Vendas por produto, primeiro semestre

## 1. A pergunta

Quais produtos vendem mais em cada mês, de janeiro a junho.

## 2. Limpeza dos dados

- Removi 38 pedidos repetidos, com o mesmo id. Eles contavam a mesma venda duas vezes.
- Tirei 12 pedidos com o valor vazio. Sem valor, o pedido não entra no total do mês.
- Troquei as datas de dd/mm/aaaa para aaaa-mm-dd. Assim o mês sai dos sete primeiros caracteres.

## 3. O painel

O painel tem um gráfico por mês, com os cinco produtos que mais venderam.
