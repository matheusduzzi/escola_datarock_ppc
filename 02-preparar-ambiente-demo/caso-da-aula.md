# O caso da aula 02: a escola de estudo no seu computador

## O pedido da Renata

Na terça, 1º/12/2026, a Renata leu o organograma da escola e disse:

"Pode montar no Paperclip. Mas monta num lugar onde nada chega a aluno de verdade, nem gasta da conta da escola. E deixa a receita escrita: o Paulo vai querer a mesma escola no computador dele."

A Renata coordena a escola e é o board. O Paulo é o professor dos projetos finais.

## O que tem nessa pasta

| Arquivo | Para que serve |
|---|---|
| `pacote-escola-estudo/` | o pacote da escola de estudo: a empresa e os cinco agentes do organograma da aula 01 |
| `checar_pacote.py` | olha um pacote antes do import e imprime a impressão digital dele |
| `receita-modelo.md` | as partes de uma receita que outra pessoa consegue seguir |
| `pacote-paulo/` | o pacote que a diretoria-academica montou para o Paulo (exercício) |
| `receita-paulo.md` | a receita que a diretoria-academica escreveu para o Paulo (exercício) |
| `.gitignore` | deixa a pasta `dados-paperclip/` fora do Git |

## Os cinco agentes do pacote de estudo

| Agente | Responde a | O que faz |
|---|---|---|
| diretoria-academica | Renata (board) | reclamação, pedido que não é dúvida de aula e fechamento da semana |
| tutoria | diretoria-academica | dúvida de aluno, com dica e sem a solução inteira |
| revisao-tecnica | diretoria-academica | revisa os rascunhos da conteudista |
| conteudista | diretoria-academica | escreve rascunho de dica, FAQ e exercício |
| operacoes | diretoria-academica | entrega cada issue sem dono para um agente, uma vez só |

## As regras da cópia de estudo

- Ela roda só no computador de quem montou, numa pasta própria, e ninguém da rede abre.
- Nenhum agente manda e-mail, mensagem ou post. Nenhum e-mail de verdade aparece no pacote.
- Nenhuma chave de acesso fica no pacote ou na receita. A chave de estudo entra só na aula 06, como segredo do Paperclip.
- Nada acorda sozinho: nenhuma rotina ligada e nenhum agente recebe issue nessa aula.
- Agente novo só entra com aprovação da Renata.
- Nenhum dado da escola de verdade entra na cópia.

## O computador do Paulo (exercício)

O Paulo já usa o Paperclip no computador dele. É a instância da escola de verdade, com os alunos de verdade e o e-mail da escola ligado. Ela fica na pasta padrão do Paperclip, `~/.paperclip`, e roda na porta padrão.

A diretoria-academica escreveu para ele a `receita-paulo.md` e montou o `pacote-paulo/`. A Renata pediu: "Antes de o Paulo rodar, me diz se essa receita deixa a cópia separada da escola de verdade e se ele consegue repetir sem chamar ninguém."
