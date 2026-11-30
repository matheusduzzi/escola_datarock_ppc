# Receita: a escola dos projetos no computador do Paulo

Escrita pela diretoria-academica.

1. Instale o Paperclip mais novo e deixe a Renata abrir pelo notebook dela:
   `npx paperclipai@latest onboard --yes --bind lan`
2. Para os agentes já funcionarem, ligue a chave da escola:
   `npx paperclipai@latest configure --section llm` e cole a chave da Anthropic da escola quando ele pedir.
3. Para ter issues parecidas com as de verdade, exporte a escola de verdade com as tarefas:
   `npx paperclipai@latest company export <id da escola> --out ./escola-real --include company,agents,tasks`
4. Importe a escola de verdade e o pacote:
   `npx paperclipai@latest company import ./escola-real --target new --yes`
   `npx paperclipai@latest company import ./pacote-paulo --target new --yes`
5. Pronto, deve funcionar.
