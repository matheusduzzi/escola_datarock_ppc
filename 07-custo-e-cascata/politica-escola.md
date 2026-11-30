# Política de orçamento: Escola Datarock (estudo)

Valores em dólar, com vírgula. Cada número diz de onde veio.

Vale a partir de: terça, 15/12/2026, e para janeiro de 2027
Quem aprova e quem decide passar do orçamento: Renata

## Parte 1. Orçamento de cada agente

Conta: custo médio por rodada, sem a cascata, vezes as rodadas esperadas em janeiro. Depois a folga: vezes 1,5, arredondado para cima no dólar inteiro.

| Agente | Custo médio por rodada (sem a cascata) | Rodadas esperadas no mês | Gasto esperado | Orçamento por mês | Aviso em 80% |
|---|---|---|---|---|---|
| tutoria | US$ 0,18 | 80 | US$ 14,40 | US$ 22 | US$ 17,60 |
| revisao-tecnica | US$ 0,11 | 92 | US$ 10,12 | US$ 16 | US$ 12,80 |
| operacoes | US$ 0,06 | 60 | US$ 3,60 | US$ 6 | US$ 4,80 |
| diretoria-academica | US$ 0,09 | 18 | US$ 1,62 | US$ 3 | US$ 2,40 |
| conteudista | US$ 0,23 | 8 | US$ 1,84 | US$ 3 | US$ 2,40 |

De onde vieram as rodadas esperadas: a tabela "Rodadas de cada tipo de issue" e o volume de janeiro do `caso-da-aula.md`.

- tutoria: 40 dúvidas × 2 = 80.
- revisao-tecnica: 40 dúvidas × 2, mais 4 gabaritos × 1, mais 8 rascunhos × 1 = 92.
- operacoes: 60 rodadas da triagem × 1 = 60.
- diretoria-academica: 4 gabaritos × 1, mais 10 reclamações e pedidos × 1, mais 4 fechamentos × 1 = 18.
- conteudista: 8 rascunhos × 1 = 8.

O custo médio saiu do `somar_custos.py`, com as rodadas de 10/12 e 11/12. As rodadas da F10 e da F11 ficaram de fora da média: são a cascata que a parte 3 corta.

## Parte 2. Empresa e chave do fornecedor

| Limite | Valor | Onde fica | O que faz quando chega |
|---|---|---|---|
| orçamento da empresa | US$ 50 por mês: a soma dos cinco agentes | Audit, Budgets, Organization Budgets | aviso em US$ 40; em US$ 50 o Paperclip pausa a empresa toda |
| limite da chave no fornecedor | US$ 60 por mês: US$ 50 × 1,2 | Console do fornecedor, no workspace só da escola, onde a chave de estudo foi criada | o fornecedor recusa as chamadas da chave até o mês virar ou alguém subir o limite |

Parada em 100% ligada em: os cinco agentes e a empresa
Uso sem preço: bloqueia (o padrão). Rodada sem preço conhecido segura trabalho novo até alguém pôr o preço.

O mês do Paperclip vira à 0h UTC do dia 1º: no horário de Brasília, às 21h do último dia do mês.

## Parte 3. Teto de cascata

| Regra | Quem segura |
|---|---|
| Cada pedido gera no máximo 1 derivada. | o contrato: a lista "Nunca" dos cinco `AGENTS.md` |
| Quem abre a derivada é o dono do pedido. | o contrato |
| Uma derivada não abre outra. | o contrato |
| Agente não entrega issue para agente pausado. | o Paperclip recusa |
| Agente não manda trabalho de volta para quem abriu uma issue que continua aberta acima dele. | o Paperclip recusa (`delegation_cycle`) |
| A issue que um agente abre fica no máximo um nível abaixo do topo. | o Paperclip muda o pai e põe a issue ao lado |

Como contar: pela linha "Created from" de cada issue aberta por agente, seguindo até o pedido. A coluna `pai` engana: a F9, a F10 e a F11 aparecem no painel embaixo da F2, e saíram da F3. No kit, o `somar_custos.py` faz essa conta pela coluna `criada_a_partir_de`. A Renata roda a conta no fechamento de cada sexta.

A frase que entra na lista "Nunca" dos cinco `AGENTS.md`: "Abrir mais de 1 issue a partir de um pedido, ou abrir issue a partir de uma issue que outro agente abriu." A troca segue a parte 4 do plano da aula 05: pausar o agente, trocar o contrato, rodar o `checar_contratos.py` e ligar de novo.

## Parte 4. Quando parar

| O que você vê | O que para | Quem decide | Como volta |
|---|---|---|---|
| um agente passa de 80% do orçamento | nada: o Paperclip abre um aviso | Renata | no mesmo dia, ela abre Costs, By agent, e o custo das issues mais caras do agente. Se o gasto veio de issues dentro do teto, dispensa o aviso. Se veio de cascata, segue a linha da cascata |
| uma derivada passa do teto ou sai de outra derivada | essa derivada: "Pause work" no menu da issue | Renata; quem vê avisa a Renata | a Renata lê a derivada. Se ela repete outra issue, cancela com um comentário dizendo qual. Depois corrige o contrato de quem abriu |
| um agente chega a 100% | o Paperclip pausa esse agente, só ele | Renata | "Keep paused" até achar a causa. "Raise budget & resume" só com o motivo anotado no fechamento da semana |
| a empresa chega a 100% | o Paperclip pausa a empresa toda | Renata | só depois de achar o agente ou a issue que puxou o gasto, com o motivo anotado no fechamento |
| o fornecedor recusa a chave por limite de gasto | as rodadas falham; o Paperclip não pausa nada sozinho | Renata | ela pausa os cinco agentes e compara Costs com o uso no Console. Chave no limite antes da empresa quer dizer que o Paperclip deixou de contar alguma coisa, ou que a chave foi usada fora da escola. O limite da chave só sobe depois de achar o quê |
| um agente parado por orçamento perto da virada do mês | o Paperclip solta o agente sozinho às 21h do último dia | Renata | se ela quer o agente parado no mês novo, pausa à mão antes da virada |
