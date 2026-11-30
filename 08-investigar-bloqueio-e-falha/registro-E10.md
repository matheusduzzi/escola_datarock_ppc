# Registro de causa: E10, a Nina travou no exercício 4 de «Agrupar e resumir»

Para quem e quando: para a Renata, na terça, 15/12/2026, às 9h40.

## 1. O que aconteceu

A E10 ficou em blocked de segunda, 14/12, às 8h53, até terça, 15/12, às 9h20, com a tutoria. Em 23 minutos de segunda, ela trocou de dono 4 vezes entre a tutoria e a revisao-tecnica e gastou 7 rodadas. A Nina não recebeu nenhuma dica até terça.

| Quando | Quem | O que aconteceu | Linha |
|---|---|---|---|
| 14/12 08:30 | operacoes, rodada o2 | deu a E10 para a tutoria, pelo tipo dúvida de aluno | 4 e 5 |
| 14/12 08:35 | tutoria, rodada t1 | achou que era gabarito errado e passou para a revisao-tecnica (troca 1) | 7 e 8 |
| 14/12 08:41 | revisao-tecnica, rodada r1 | refez a conta, disse que o gabarito está certo e devolveu para a tutoria (troca 2) | 10 e 11 |
| 14/12 08:46 | tutoria, rodada t2 | disse que o enunciado fala da coluna mes e passou de novo (troca 3) | 13 e 14 |
| 14/12 08:50 | revisao-tecnica, rodada r2 | disse que enunciado não é dela e devolveu (troca 4) | 16 e 17 |
| 14/12 08:53 | tutoria, rodada t3 | pôs a E10 em blocked, esperando a E15, e se pôs como dona do desbloqueio | 19 e 20 |
| 14/12 08:54 | tutoria, rodada t4 | acordou uma vez, comentou que ainda esperava a E15 e parou | 21 |

## 2. Por que aconteceu

| Causa | Como eu achei | Linha |
|---|---|---|
| O enunciado do exercício 4 manda somar pela coluna mes, e a tabela vendas não tem essa coluna. O gabarito está certo: ele tira o mês da coluna data. | lendo os comentários e o caso | 13 e 16 |
| Enunciado errado não é tipo de ninguém. Para a tutoria, era gabarito; para a revisao-tecnica, era dúvida de aula. As duas leram o próprio contrato e estavam certas nele. | lendo os comentários e os contratos | 7, 10, 13 e 16 |
| A regra "issue que já trocou de dono vai para a diretoria-academica" só existe no contrato da operacoes. A tutoria e a revisao-tecnica não têm essa regra, e nada parou o vai e volta. | `investigar.py` (troca e vai_e_volta nas linhas 11, 14 e 17) e o contrato da operacoes | 11, 14 e 17 |
| A E15 não existe. A tutoria escreveu a E15 no comentário e no desbloqueio e ninguém abriu a issue. O Paperclip aceitou o blocked porque a tutoria se pôs como dona do desbloqueio. Ela acordou uma vez, viu que nada mudou e parou. | `investigar.py` (espera_inexistente na linha 20) e a lista de issues | 19, 20 e 21 |

## 3. O que eu corrigi

| Quando | Quem | O que mudou | Linha |
|---|---|---|---|
| 15/12 09:18 | board | abri a E15, "Corrigir o enunciado do exercício 4 de «Agrupar e resumir»", low, para a conteudista, com a revisao-tecnica em Reviewers | fora do histórico, em `issues-escola-com-E15.csv` |
| 15/12 09:20 | board | comentei na E10 a causa e que a dica não espera a E15, e mudei a E10 de blocked para todo, com a tutoria | 22 e 23 do `historico-E10-depois.csv` |
| 15/12 09:25 | tutoria, rodada t5 | escreveu a dica, avisando do erro do enunciado, e pediu done; a E10 foi para a revisao-tecnica | 25 e 26 |
| 15/12 09:28 | revisao-tecnica, rodada r3 | aprovou dizendo o que olhou e fechou | 27 e 28 |

A E10 não ficou esperando a E15. A dúvida é high e a correção do enunciado é low. Se a E10 esperasse, a Nina ia para o fim da lista da conteudista.

## 4. O que muda para não voltar

| Causa | O que muda | Quem decide | Situação |
|---|---|---|---|
| Regra de troca só na operacoes | No `COMPANY.md`: "Uma issue troca de dono entre agentes uma vez. Na segunda, vai para a diretoria-academica, com um comentário dizendo o que falta." | Renata | proposta, para o fechamento de sexta |
| Enunciado errado sem dono | Tipo novo, "enunciado que parece errado", com a conteudista como dona e a revisao-tecnica revisando. A tutoria e a revisao-tecnica ganham a linha em "O que não é seu". | Renata | proposta, para o fechamento de sexta |
| Espera numa issue que ninguém abriu | Na lista "Nunca" de todos os contratos: "Pôr uma issue em blocked esperando uma issue que não está no Blocked by." | Renata | proposta, para o fechamento de sexta |
| O enunciado do exercício 4 | A E15, com a conteudista | já está na fila | feito |

Cada troca de contrato segue o plano da aula 05: pausar o agente, trocar o contrato, rodar o `checar_contratos.py` e ligar de novo.

## 5. Como saber que deu certo

- `python3 investigar.py historico-E10-depois.csv issues-escola-com-E15.csv` termina com "0 problema(s) que valem agora" e código 0. Os 7 problemas de segunda continuam na saída, no trecho 1.
- No painel, a E10 está em done, e a E15 está em todo, com a conteudista.
- No fechamento de sexta, eu conto as trocas de dono de cada issue da semana e vejo se alguma passou de uma sem ir para a diretoria-academica.
