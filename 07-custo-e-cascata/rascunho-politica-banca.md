# Política de orçamento: Banca de projetos (estudo)

Rascunho da coordenacao-banca, 17/12/2026. Valores em dólar, com vírgula.

Vale a partir de: segunda, 21/12/2026, e para janeiro de 2027
Quem aprova e quem decide passar do orçamento: Renata

## Parte 1. Orçamento de cada agente

Conta: custo médio por rodada, sem a cascata, vezes as rodadas esperadas em janeiro. Depois a folga: vezes 1,5, arredondado para cima no dólar inteiro.

| Agente | Custo médio por rodada (sem a cascata) | Rodadas esperadas no mês | Gasto esperado | Orçamento por mês | Aviso em 80% |
|---|---|---|---|---|---|
| avaliacao | US$ 0,30 | 63 | US$ 18,90 | US$ 19 | US$ 15,20 |
| devolutiva | US$ 0,13 | 30 | US$ 3,90 | US$ 6 | US$ 4,80 |
| coordenacao-banca | US$ 0,06 | 4 | US$ 0,24 | US$ 1 | US$ 0,80 |
| triagem | US$ 0,05 | 20 | US$ 1,00 | sem orçamento: gasta centavos | |

De onde vieram as rodadas esperadas:

- avaliacao: 30 projetos × 2, mais 3 pedidos de revisão de nota × 1 = 63.
- devolutiva: 30 projetos × 1 = 30.
- coordenacao-banca: 4 fechamentos × 1 = 4.
- triagem: 20 rodadas × 1 = 20.

## Parte 2. Empresa e chave do fornecedor

| Limite | Valor | Onde fica | O que faz quando chega |
|---|---|---|---|
| orçamento da empresa | US$ 26 por mês: a soma dos agentes | Audit, Budgets, Organization Budgets | aviso em US$ 20,80; em US$ 26 o Paperclip pausa a banca toda |
| limite da chave no fornecedor | US$ 20 por mês, abaixo da empresa, para o fornecedor cortar antes do Paperclip | Console do fornecedor, no workspace da banca | o fornecedor recusa as chamadas da chave |

Parada em 100% ligada em: todos, menos a avaliacao. Na semana do prazo, a avaliacao fica só com aviso, para nenhum projeto travar.
Uso sem preço: bloqueia (o padrão).

## Parte 3. Teto de cascata

| Regra | Quem segura |
|---|---|
| A avaliacao abre as issues que o projeto precisar. | o contrato da avaliacao |
| Agente não entrega issue para agente pausado. | o Paperclip recusa |
| Agente não manda trabalho de volta para quem abriu uma issue que continua aberta acima dele. | o Paperclip recusa (`delegation_cycle`) |

Como contar: olhando o painel quando a fila crescer.

## Parte 4. Quando parar

| O que você vê | O que para | Quem decide | Como volta |
|---|---|---|---|
| um agente passa de 80% do orçamento | nada: o Paperclip abre um aviso | Renata | ela olha Costs, By agent, no mesmo dia |
| um projeto gera issues demais | a avaliacao | coordenacao-banca | depois do fechamento da semana |
| um agente chega a 100% | o Paperclip pausa esse agente | coordenacao-banca | a coordenacao-banca sobe o orçamento e retoma, para não atrasar a nota |
| a empresa chega a 100% | o Paperclip pausa a banca toda | Renata | depois de achar a causa |
