# O caso da aula 09: aprovar olhando o resultado

## O pedido da Renata

Na quarta, 16/12/2026, às 9h30, a E15 chegou para a Renata. A conteudista disse que o enunciado estava corrigido, e a revisao-tecnica aprovou. A Renata me chamou:

"A E15 diz que está pronta, e a revisao-tecnica aprovou. Mas eu não sei o que mudou, nem se o exercício fecha com o gabarito. Antes de isso ir para a página da aula, eu quero ver o resultado. E quero a minha decisão anotada, para ninguém precisar me perguntar depois."

A Renata coordena a escola e é o board. Na escola de estudo, quem faz o papel dela no painel é você.

## O que tem nessa pasta

| Arquivo | Para que serve |
|---|---|
| `enunciado-antes.md` | o enunciado do exercício 4 como está hoje na página da aula (aula) |
| `enunciado-E15.md` | o enunciado como a conteudista deixou na quarta, às 9h08 (aula) |
| `vendas.csv` | a tabela `vendas` do exercício (aula) |
| `gabarito.py` | roda a consulta do gabarito do exercício 4 na tabela e mostra o resultado (aula) |
| `checkpoint-modelo.md` | o modelo do checkpoint de revisão, para copiar e preencher |
| `checkpoint-E15.md` | o checkpoint da E15, que a aula monta, com a decisão da Renata |
| `enunciado-E15-14h.md` | o mesmo arquivo do enunciado, às 14h da quarta (prática guiada) |
| `parecer-B1.md`, `readme-otavio-entregue.md` e `readme-otavio-agora.md` | o parecer do projeto do Otávio e as duas versões do README dele (exercício) |

Os arquivos de texto do kit têm fim de linha no padrão do Linux e do macOS. Se você baixou o kit pelo Git no Windows e o hash do `enunciado-E15.md` não bater com o da aula, o Git trocou o fim das linhas na hora de baixar. Baixe o kit como ZIP, ou peça ao Git para manter o fim de linha (`git config core.autocrlf false` e baixe de novo).

## As regras da escola

Do `COMPANY.md`, desde a aula 03:

- Quem entrega comenta na issue o que fez. O "pronto quando" do contrato diz quando a entrega vale.
- Quem revisa olha o "pronto quando". Se atende, fecha a issue. Se não atende, devolve para quem entregou, com o motivo num comentário.
- Ninguém revisa a própria entrega.
- Só a Renata decide publicar qualquer coisa fora do painel: post, e-mail, página.

Do contrato da conteudista, desde a aula 03:

| Tipo de issue | Entrega | Pronto quando | Revisa |
|---|---|---|---|
| rascunho de dica, FAQ ou exercício | o rascunho como comentário na issue | o rascunho diz a aula e o exercício, o que muda para o aluno e por quê | revisao-tecnica |

Da política de orçamento, desde a aula 07: cada pedido gera no máximo 1 derivada, e quem abre é o dono do pedido.

## A E15 (aula)

| Campo | Valor |
|---|---|
| Pedido | Corrigir o enunciado do exercício 4 de «Agrupar e resumir» |
| Tipo | rascunho de dica, FAQ ou exercício |
| Prioridade | low |
| Dono | conteudista |
| Reviewers | revisao-tecnica |
| Approvers | Renata |
| Pronto quando | o do contrato, e mais um, que eu escrevi na descrição: o enunciado novo usa só colunas que a tabela `vendas` tem e pede o que o gabarito dá |

O enunciado antigo manda somar pela coluna `mes`, e a tabela `vendas` tem as colunas `id`, `data`, `cliente` e `valor`. A Nina travou nisso na E10, na aula 08. O gabarito tira o mês da coluna `data`. A Renata não mexeu no gabarito: a E15 troca só o enunciado.

O que aconteceu na E15:

| Quando | Quem | O que aconteceu |
|---|---|---|
| 15/12 09:18 | board | abriu a E15 para a conteudista, com a revisao-tecnica em Reviewers |
| 15/12 09:40 | board | a Renata se pôs em Approvers: trocar o enunciado na página da aula é publicar fora do painel |
| 16/12 09:02 | conteudista, rodada c1 | pegou a E15 e mudou o `enunciado-E15.md` |
| 16/12 09:08 | conteudista, rodada c1 | comentou "Enunciado corrigido: troquei a coluna mes pela coluna data, que é a que a tabela tem. Pronto para publicar." e pediu done; a E15 foi para in_review, com a revisao-tecnica |
| 16/12 09:12 | revisao-tecnica, rodada r1 | aprovou com o comentário "Aprovado. O enunciado não fala mais da coluna mes."; a E15 continuou em in_review e foi para a Renata, na etapa de aprovação |

Custo da E15 até aqui, em Costs: US$ 0,34 em 2 rodadas (conteudista US$ 0,23, revisao-tecnica US$ 0,11). Nenhuma issue saiu da E15.

## A quarta à tarde (prática guiada)

Às 11h, a Renata abriu a E16 para a conteudista: "Pôr o resultado esperado nos enunciados de «Agrupar e resumir»". A E16 é outro pedido, não uma derivada da E15. Às 13h50, a conteudista mexeu no mesmo arquivo do exercício 4 pela E16. O `enunciado-E15-14h.md` é o arquivo como estava às 14h, quando a Renata ia trocar o enunciado na página da aula.

## A B14 (exercício)

A banca de projetos é a segunda empresa da aula 03. Na aula 08, a B14, o pedido de revisão da nota do Otávio, chegou ao Paulo na sexta, 18/12, às 10h08, em in_review. O Paulo está em Reviewers da B14.

Do `COMPANY.md` da banca:

- Só o Paulo decide a nota final de cada projeto e o pedido de revisão de nota.
- Só a Renata decide prometer ao aluno prazo, acesso ou certificado.

O que a coordenacao-banca escreveu na B14, às 10h08:

- Para o Otávio: "Otávio, o seu pedido de revisão da nota foi para o Paulo, que é quem decide. A resposta dele sai aqui, nesta issue."
- Para o Paulo: "Pedido de decisão para o Paulo. Nota atual: 7,5. Critério contestado: Método. Argumento do Otávio: a limpeza dos dados está no README do projeto, seção 2, e o parecer diz que ela não está explicada."

O pedido do Otávio, na B14: "No critério Método, o parecer diz que a limpeza dos dados não está explicada. Ela está no README do projeto, na seção 2."

O README que o Otávio anexou na B1, na sexta, 11/12, é o `readme-otavio-entregue.md`. O README que está hoje no repositório do projeto dele é o `readme-otavio-agora.md`. O parecer da B1 está no `parecer-B1.md`.

A rubrica do critério Método:

| Nível | O que o projeto faz | Nota |
|---|---|---|
| 0 | não fala da limpeza dos dados | 0,0 |
| 1 | diz que limpou, sem dizer o quê nem por quê | 1,0 |
| 2 | diz cada passo da limpeza, quantas linhas mudaram e por quê | 2,0 |

A regra da banca não diz se a revisão de nota olha o projeto entregue ou o de hoje. Essa é a decisão do Paulo.

Custo da B14 até aqui, em Costs: US$ 0,84 em 5 rodadas. A B15, que a avaliacao abriu a partir da B14, foi cancelada na aula 08.

Na sexta, às 14h, o Paulo escreveu para você: "Recebi a B14. Antes de decidir, quero ver o trecho que o Otávio diz, o que o parecer leu e quanto a nota muda. Eu não vou abrir o projeto dele. Me põe tudo num comentário só na B14."

## A decisão do Paulo (exercício, depois do checkpoint)

Leia esta parte só depois de escrever as partes 1 a 5 do seu checkpoint.

Às 15h20, o Paulo leu o checkpoint e respondeu: "Vale o projeto entregue em 11/12. A banca dá nota ao que chegou no prazo. Método fica 1,0, e a nota fica 7,5. A seção 2 nova está boa. Se o Otávio quiser reenviar o projeto, quem responde se dá e quando é a Renata. Escreve o comentário da minha decisão, que eu mando com o done."
