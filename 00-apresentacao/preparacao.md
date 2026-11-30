# Preparação: terminal e Python

O terminal é uma janela onde você digita um comando e o computador responde com texto. O curso usa o terminal para rodar programas pequenos do kit e, a partir da aula 02, para instalar o Paperclip.

## 1. Abrir o terminal

- No Mac: abra o app Terminal (Aplicativos > Utilitários > Terminal).
- No Windows: abra o PowerShell pelo menu Iniciar.
- No Linux: abra o Terminal do seu sistema.

## 2. Ver se o Python está instalado

Digite e aperte Enter:

```
python3 --version
```

Se aparecer algo como `Python 3.9.6` ou um número maior, está pronto. No Windows, se o comando não existir, tente `python --version` e use `python` no lugar de `python3` no resto do curso. Se nenhum dos dois funcionar, instale o Python 3 pelo site oficial, python.org, e abra o terminal de novo.

## 3. Entrar na pasta do kit

Baixe o kit e descompacte. No terminal, use `cd` e o caminho da pasta. Um jeito fácil: digite `cd ` (com espaço), arraste a pasta `00-apresentacao` para dentro da janela do terminal e aperte Enter.

Para ver o que tem na pasta:

```
ls
```

No PowerShell, `ls` também funciona. Para voltar uma pasta acima, use `cd ..`.

## 4. Rodar o programa do kit

```
python3 contar_fila.py
```

Ele lê `issues.csv` e mostra quantas issues existem por status e por responsável. Não precisa instalar nada: o programa usa só o que vem com o Python.

## Se der erro

- `No such file or directory`: você está fora da pasta. Rode `ls` e veja se `contar_fila.py` aparece na lista.
- `command not found: python3`: volte ao passo 2.

Se continuar travado, deixe um comentário na aula com o comando que rodou, a saída e o que já tentou.
