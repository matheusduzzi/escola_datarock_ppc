# Checkpoint de revisão: E15, corrigir o enunciado do exercício 4 de «Agrupar e resumir»

Para a Renata, na quarta, 16/12/2026, às 9h50.

## 1. O pedido

A E15 troca o enunciado do exercício 4 de «Agrupar e resumir». O enunciado de hoje manda somar pela coluna `mes`, e a tabela `vendas` não tem essa coluna. Quem decide é a Renata: trocar o enunciado na página da aula é publicar fora do painel.

Pronto quando:

1. o rascunho diz a aula e o exercício;
2. diz o que muda para o aluno e por quê;
3. o enunciado novo usa só colunas que a tabela `vendas` tem;
4. o enunciado novo pede o que o gabarito dá.

## 2. O resultado

| Arquivo | Versão (SHA256) | De quando | O que é |
|---|---|---|---|
| `enunciado-E15.md` | `54f946b07ae3` | 16/12, 9h08 | o enunciado novo, como a conteudista deixou |
| `enunciado-antes.md` | `3c5e08356a5d` | hoje na página | o enunciado que vai sair |

O que mudou, pelo `diff enunciado-antes.md enunciado-E15.md`: só a primeira frase. Saiu "usando a coluna `mes` da tabela `vendas`". Entrou "da tabela `vendas`. O mês sai da coluna `data`." A frase do total por mês ficou igual.

## 3. As provas

| Item | O que eu rodei ou li | O que saiu | Bate? |
|---|---|---|---|
| 1. a aula e o exercício | li o título do `enunciado-E15.md` | «Agrupar e resumir», exercício 4 | sim |
| 2. o que muda e por quê | li o comentário da conteudista, das 9h08 | troca a coluna `mes` pela `data`, porque a tabela tem `data` | sim |
| 3. só colunas da tabela | `head -1 vendas.csv` e o enunciado novo | a tabela tem `id`, `data`, `cliente` e `valor`; o enunciado cita `vendas` e `data` | sim |
| 4. pede o que o gabarito dá | `python3 gabarito.py vendas.csv` | 6 totais, um por mês, de 2026-01 a 2026-06 | sim |

A revisao-tecnica aprovou às 9h12 com "O enunciado não fala mais da coluna mes". Isso cobre o item 3. Ela não disse que rodou o gabarito: o item 4 é a prova que faltava.

## 4. O que ninguém olhou e o custo

- A página da aula ainda mostra o enunciado antigo. A troca só acontece depois da decisão, e com essa versão.
- Eu não li a consulta do gabarito linha por linha. Eu rodei a consulta e olhei o resultado.
- Custo da E15: US$ 0,34 em 2 rodadas (conteudista US$ 0,23, revisao-tecnica US$ 0,11). Nenhuma issue saiu da E15.

## 5. A decisão pedida

A Renata decide se a versão `54f946b07ae3` vai para a página da aula.

- **Aprovar:** a E15 fecha, e o enunciado da página troca por essa versão.
- **Pedir mudança:** a E15 volta para a conteudista, com o motivo. Quando ela entregar de novo, a E15 volta direto para a Renata, sem passar pela revisao-tecnica. Aí o checkpoint precisa ser feito de novo.

## 6. A decisão

| Campo | |
|---|---|
| Quem decidiu | Renata |
| Quando | quarta, 16/12, 10h05 |
| Decisão | aprovado |
| Versão que vale | `enunciado-E15.md`, `54f946b07ae3` |
| O que olhou | o diff, a saída do gabarito e as colunas da tabela |
| O que acontece agora | a Renata troca o enunciado na página da aula por essa versão. Se o arquivo mudar antes, a troca espera um checkpoint novo |

O comentário que vai junto com a decisão, no Paperclip:

> Aprovo o enunciado-E15.md na versão 54f946b07ae3. Olhei o diff: só a primeira frase mudou, e o mês agora sai da coluna data. Rodei o gabarito na tabela vendas: 6 totais, de 2026-01 a 2026-06. A tabela tem id, data, cliente e valor. Vale essa versão. Se o arquivo mudar, a troca na página espera um checkpoint novo.
