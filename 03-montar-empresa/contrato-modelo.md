# Modelo do contrato de um agente

Salve uma cópia com outro nome e preencha a cópia. O contrato é o texto do `AGENTS.md` do agente, depois do bloco com `name`, `title` e `reportsTo`. O `checar_contratos.py` lê as seções pelo título: escreva os títulos do jeito que estão aqui.

## Papel

Duas ou três frases: o que o agente faz e a quem ele responde.

## O que é seu

Uma linha por tipo de issue que é do agente. O tipo é escrito igual à lista "Tipos de issue" do `COMPANY.md`.

| Tipo de issue | Entrega | Pronto quando | Revisa |
|---|---|---|---|
| (o tipo, igual à lista) | (o que sai, e onde fica) | (o que outra pessoa olha na issue para saber que vale) | (um agente ou uma pessoa, que não é o próprio agente) |

## O que você revisa

Só para quem revisa a entrega de outro agente. Uma linha por tipo: `- tipo: o que você olha`.

## Para quem vai cada tipo

Só para quem entrega issue sem dono. Uma linha por tipo, com o dono dele.

| Tipo de issue | Dono |
|---|---|

## O que não é seu

Pedidos que chegam ao agente e são de outro. "Vai para" leva um nome só.

| Pedido | Vai para |
|---|---|

## Nunca

O que o agente não faz, mesmo que alguém peça.
