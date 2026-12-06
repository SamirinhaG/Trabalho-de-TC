# Trabalho de Teoria da Computação — Interpretador da Linguagem L

Implementação da Opção 1: um interpretador da linguagem L, feito em Python (sem bibliotecas externas).

Integrantes:
- Samira Gomes
- Thalisson Perdigão
- Mylena Vieira

## A linguagem L

A linguagem possui apenas 3 comandos:

| Comando | Significado |
|---|---|
| `V <- V + 1` | soma 1 à variável V |
| `V <- V - 1` | subtrai 1 de V (se V já é 0, continua 0) |
| `IF V != 0 GOTO L` | se V ≠ 0, salta para a linha de rótulo `L` |

Também são aceitos os símbolos `←` e `≠` no lugar de `<-` e `!=`.

Variáveis:
- `X1, X2, ...` — entradas (recebidas pela linha de comando)
- `Z1, Z2, ...` — variáveis locais (começam em 0)
- `Y` — saída (começa em 0)

Rótulos: ficam entre colchetes no início da linha, por exemplo `[A] X1 <- X1 - 1`.
Se um `GOTO` aponta para um rótulo que não existe (por convenção, `E`), o programa termina. É assim que os exemplos saem do programa.

Comentários: tudo depois de `#` é ignorado.

## Como executar

```
python main.py [-v] exemplos/programa.txt X1 X2 X3 ...
```

(No Linux funciona `python3 ./main.py ...` ou `python3 main.py ...`.)

- `programa.txt` — arquivo com o programa em L
- `X1 X2 ...` — valores de entrada (números naturais): `10 100 7 8` carrega X1=10, X2=100, X3=7, X4=8
- `-v` — imprime o snapshot de todas as variáveis após cada comando

Para evitar loop infinito, o interpretador para com erro se passar de 50.000.000 de passos (constante no início do arquivo da main).

## Exemplos

Os programas ficam na pasta `exemplos/`.

### Soma (`exemplos/soma.txt`): Y = X1 + X2

```
$ python main.py exemplos/soma.txt 10 100
Saída: Y = 110 (556 passos)
```

### Multiplicação (`exemplos/multiplicacao.txt`): Y = X1 * X2

```
$ python main.py exemplos/multiplicacao.txt 6 7
Saída: Y = 42 (513 passos)
```

### Modo `-v` (snapshot a cada comando)

```
$ python main.py -v exemplos/soma.txt 2 1
estado inicial | X1=2 X2=1 Z1=0 Y=0
passo 1 | linha 3: IF X1 != 0 GOTO B | X1=2 X2=1 Z1=0 Y=0
passo 2 | linha 6: X1 <- X1 - 1 | X1=1 X2=1 Z1=0 Y=0
passo 3 | linha 7: Y <- Y + 1 | X1=1 X2=1 Z1=0 Y=1
...
passo 21 | linha 12: IF Z1 != 0 GOTO E | X1=0 X2=0 Z1=5 Y=3
Saída: Y = 3 (21 passos)
```

Cada linha mostra o número do passo, a linha do arquivo executada, o comando e o valor de todas as variáveis depois da execução.

## Como os exemplos funcionam

L não tem desvio incondicional, então usamos um truque: `Z1 <- Z1 + 1` seguido de `IF Z1 != 0 GOTO R`. Como Z1 nunca volta a ser 0, o salto sempre acontece.

- Soma: move X1 para Y (um a um), depois move X2 para Y.
- Multiplicação: para cada unidade de X1, soma X2 em Y. Como somar X2 consome X2, o valor é copiado para Z2 e devolvido a X2 antes da próxima volta.

## Tratamento de erros

O interpretador avisa e encerra quando: o arquivo não abre, uma linha é inválida, há rótulo repetido, a entrada não é um número natural ou o limite de passos é ultrapassado.
