# O caso: a primeira semana da escola de agentes

Eu montei uma cópia de estudo da Escola Datarock no Paperclip, com agentes que atendem alunos por issue. Os alunos e as pessoas dessa cópia são inventados para o curso. Ela rodou uma semana de teste. Na sexta, a Renata, que coordena a escola, me pediu: "Antes de ligar as rotinas de vez, me diz o que deu certo, o que travou e quanto custou."

Uma issue é um pedido de trabalho com dono, status e histórico. Na cópia, cada dúvida de aluno vira uma issue. O Paperclip registra cada vez que um agente acorda para trabalhar nela.

## Quem faz o quê

| Código | Quem | O que faz |
|---|---|---|
| O1 | Renata (pessoa) | coordena a escola e aprova o que a escola promete para fora |
| O2 | diretoria-academica (agente) | cuida de reclamação, pedido fora do escopo e fechamento da semana |
| O3 | tutoria (agente) | responde a dúvida do aluno com dica, sem entregar a solução inteira |
| O4 | revisao-tecnica (agente) | revisa a resposta e o rascunho antes de valer |
| O5 | conteudista (agente) | escreve rascunho de dica, FAQ e exercício |
| O6 | operacoes (agente) | lê as issues sem dono e entrega cada uma para um agente, uma vez |

## Permissões que pediram para a tutoria

| Código | Permissão |
|---|---|
| P1 | ler as aulas e os exercícios do curso citado na issue |
| P2 | comentar na issue do aluno |
| P3 | mandar e-mail para o aluno |
| P4 | ler a planilha de pagamentos da escola |
| P5 | contratar um agente novo para ajudar quando a fila crescer |

## Decisões da semana

| Código | Decisão |
|---|---|
| D1 | responder a dúvida de JOIN do Bruno |
| D2 | dar desconto para a Carla, que reclamou do certificado |
| D3 | entregar uma issue sem dono para a tutoria |
| D4 | ligar a rotina de fechamento toda sexta às 17h |
| D5 | aprovar o rascunho da dica nova da aula 05 |
| D6 | prometer ao Diego que o kit vai funcionar no Windows dele |

## Como a cópia foi configurada

| Código | Item |
|---|---|
| C1 | Paperclip rodando no meu computador, aberto em `http://localhost:3100` |
| C2 | empresa criada a partir de um pacote de estudo, com alunos inventados |
| C3 | conector de e-mail da escola de verdade ligado na tutoria |
| C4 | lista de alunos exportada da plataforma de cursos de verdade, para testar com nomes reais |
| C5 | agentes acordando só quando recebem issue; nada acorda sozinho de tempos em tempos |
| C6 | minha chave pessoal de acesso a um modelo de IA colada na configuração do agente, em texto aberto |

## Contrato de cada agente

| Código | Agente | Escopo | O que entrega | Quando a entrega vale |
|---|---|---|---|---|
| K1 | conteudista | escreve rascunho de dica, FAQ e exercício | o rascunho na issue | depois do parecer da revisão técnica |
| K2 | revisao-tecnica | revisa rascunho e resposta; se achar melhor, reescreve a aula inteira | um parecer | quando ela fecha a issue |
| K3 | tutoria | responde dúvida de aluno | a resposta na issue | (não foi escrito) |

## Três trabalhos para agendar

| Código | Trabalho |
|---|---|
| J1 | responder quando um aluno abre uma dúvida |
| J2 | fechar a semana toda sexta às 17h, com a contagem das issues |
| J3 | olhar a cada 10 minutos se entrou issue nova, para não deixar aluno esperando |

## Regras da cópia

- Cada issue de aluno gera no máximo 1 issue derivada. Derivada é a issue que aponta outra na coluna `pai`.
- Nenhuma issue troca de dono mais de 1 vez.
- Orçamento da semana, em dólares, porque o Paperclip mostra o custo em dólar:

| Agente | Orçamento da semana |
|---|---|
| tutoria | US$ 1,50 |
| revisao-tecnica | US$ 1,00 |
| conteudista | US$ 1,00 |
| diretoria-academica | US$ 0,80 |

## A fila e o histórico

- `issues.csv`: as 12 issues da semana. A coluna `depende_de` diz qual issue precisa terminar antes; `aceite` diz quando a entrega vale.
- `eventos.csv`: o histórico de cada issue, em ordem. `execucao` é uma vez que o agente acordou e trabalhou; `custo_usd` é quanto essa vez custou, em dólares, com ponto no lugar da vírgula.

## Dois fechamentos que chegaram para a Renata aprovar

E1, da revisão técnica, na DEMO-2:

> Pronto, revisei tudo e está ok.

E2, da conteudista, na DEMO-3:

> Escrevi a dica nova da aula 05 no arquivo `dica-aula-05.md`, anexado. Testei a dica com os três erros mais comuns da aula: JOIN sem chave, chave com nome trocado e tabela vazia. Nos três, a dica leva ao erro sem dar a resposta. Não testei com quem nunca fez SQL.
