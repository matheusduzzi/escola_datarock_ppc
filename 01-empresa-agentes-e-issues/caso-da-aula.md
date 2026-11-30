# O caso da aula 01: quem decide o quê na escola

Eu monto a cópia de estudo da Escola Datarock no Paperclip. Na segunda, 30/11/2026, eu mostrei para a Renata, que coordena a escola, os cinco agentes que eu ia criar. Ela pediu: "Antes de criar, me mostra numa página quem faz o quê, quem responde a quem e o que só eu decido. Se um aluno pedir desconto amanhã, eu quero saber para onde vai esse pedido."

## Os agentes e as regras da escola (seção 3 da aula)

Os cinco agentes:

| Agente | Cargo no Paperclip | O que sabe fazer |
|---|---|---|
| diretoria-academica | CEO | ler as issues, montar pedidos para a Renata, fechar a semana com a contagem das issues |
| tutoria | Tutoria | responder dúvida de aula com dica, sem entregar a solução inteira |
| revisao-tecnica | Revisão técnica | ler um rascunho contra a aula e o gabarito e dar um parecer |
| conteudista | Conteúdo | escrever rascunho de dica, FAQ e exercício |
| operacoes | Operações | ler as issues sem dono e passar cada uma para um agente |

As regras da escola:

- O aluno fala com a escola só por issue, no painel. A resposta vai como comentário na issue dele.
- Uma issue troca de dono no máximo uma vez.
- A Renata é o board da empresa no Paperclip.

## Os cinco pedidos da primeira semana (prática guiada)

S1 | A Júlia abriu uma issue: "Meu JOIN da aula 04 volta linhas repetidas. Já tirei o DISTINCT e piorou."
S2 | O Marcos pediu, numa issue, mais um mês de acesso ao curso, porque ficou doente.
S3 | A conteudista comentou numa issue: "A fila de rascunhos cresceu. Quero um agente tradutor para fazer as dicas em inglês."
S4 | Chegou uma issue sem dono: "O arquivo da pasta 07 do kit não abre."
S5 | Na sexta, a diretoria-academica fechou a semana e quer postar no blog da escola o resumo com a contagem de issues.

## Os projetos finais (exercício)

A escola vai começar a corrigir os projetos finais dos cursos. A Renata mandou este pedido:

"Quem aprova projeto final é o Paulo, o professor dos projetos. Ele decide a nota e responde quando o aluno discorda dela. Certificado e prazo sou eu que decido. A diretoria-academica me mandou a proposta abaixo. Antes de eu aprovar, quero o organograma da escola com os projetos finais dentro, do jeito certo."

O Paulo é uma pessoa. No Paperclip, ele pode ser dono de uma issue, como qualquer agente.

Os quatro tipos de issue que a frente de projetos finais traz:

- o aluno entrega o projeto final, com o link do projeto na issue;
- o aluno tem dúvida sobre o enunciado do projeto final;
- o aluno pede mais prazo para entregar;
- o aluno discorda da nota do projeto.

A proposta da diretoria-academica:

F1 | Criar o agente `avaliacao`, que lê o projeto final mandado na issue e escreve o parecer pela rubrica do curso.
F2 | A `avaliacao` responde à diretoria-academica e à revisao-tecnica, para a revisão acompanhar de perto.
F3 | A `avaliacao` dá a nota final e libera o certificado quando a nota passar de 7.
F4 | Criar o agente `acompanhamento`, que lê as issues de projeto final e passa cada uma para quem estiver com menos trabalho.
F5 | A dúvida sobre o enunciado do projeto fica com a `avaliacao` e com a `tutoria`: quem pegar primeiro responde.
F6 | O `acompanhamento` decide sozinho os pedidos de mais prazo, até 15 dias.
F7 | Quando a fila passar de 10 projetos esperando, a diretoria-academica contrata outro agente de avaliação.
