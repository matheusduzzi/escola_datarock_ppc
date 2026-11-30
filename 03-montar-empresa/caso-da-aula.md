# O caso da aula 03: um responsável para cada issue

## O pedido da Renata

Na quinta, 3/12/2026, a escola de estudo já estava no Paperclip, com os cinco agentes. A Renata abriu o painel e disse:

"Eu quero abrir uma issue e saber, sem perguntar a ninguém, quem cuida dela, o que tem que sair e quem olha antes de fechar."

A Renata coordena a escola e é o board. O Paulo é o professor dos projetos finais.

## O que tem nessa pasta

| Arquivo | Para que serve |
|---|---|
| `pacote-escola-estudo/` | o pacote da escola de estudo, agora com o contrato de cada agente |
| `contrato-modelo.md` | as seções do AGENTS.md de um agente, com o que vai em cada uma |
| `checar_contratos.py` | lê os contratos de um pacote, aponta os problemas e imprime a tabela de responsáveis |
| `checar_pacote.py` | o mesmo checador da aula 02: chave, e-mail, rotina, aprovação e a impressão digital |
| `pacote-banca/` | o pacote da banca de projetos que a coordenacao-banca montou (exercício) |
| `.gitignore` | deixa a cópia de segurança do Paperclip fora do Git |

## Os sete tipos de issue da escola

| Tipo de issue | Quem cuida, pelo organograma da aula 01 |
|---|---|
| reclamação de aluno | diretoria-academica |
| pedido que não é dúvida de aula | diretoria-academica |
| fechamento da semana | diretoria-academica |
| dúvida de aluno sobre aula ou exercício | tutoria |
| gabarito que parece errado | revisao-tecnica |
| rascunho de dica, FAQ ou exercício | conteudista |
| issue de aluno sem dono | operacoes |

## A banca de projetos (exercício)

O Paulo corrige os projetos finais. Ele pediu uma segunda empresa no Paperclip, só para a banca, e a coordenacao-banca montou o `pacote-banca/`. É assim que o Paulo quer a banca:

| Agente | Responde a | Cuida de |
|---|---|---|
| coordenacao-banca | Renata (board) | pedido de revisão de nota, que ela leva para o Paulo, e fechamento da semana da banca |
| triagem | coordenacao-banca | projeto entregue sem dono: olha se veio completo e entrega a um dono |
| avaliacao | coordenacao-banca | projeto para avaliar: a nota de cada critério da rubrica, com o trecho do projeto que justifica |
| devolutiva | coordenacao-banca | devolutiva ao aluno: o texto com a nota do parecer e o que melhorar |

Regras do Paulo para a banca:

- A nota é da avaliacao. A devolutiva só escreve o que o parecer diz.
- A nota final e o pedido de revisão de nota são decisão do Paulo.
- O fechamento da semana vai para a Renata.
- Ninguém olha a própria entrega.

A Renata pediu: "Antes de importar, me mostra quem responde por cada tipo de issue da banca e me diz se dá para saber quando cada entrega vale."
