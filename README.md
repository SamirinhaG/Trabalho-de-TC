# Trabalho de Teoria da Computação — Interpretador da Linguagem L

Implementação da Opção 1: um interpretador da linguagem L, feito em Python (sem bibliotecas externas).

Integrantes:
- Samira Gomes
- Thalisson Perdigão
- Mylena Vieira

## Como executar

```
python main.py [-v] exemplos/programa.txt X1 X2 X3 ...
```

(No Linux funciona `python3 ./main.py ...` ou `python3 main.py ...`)

- `programa.txt` — arquivo com o programa em L
- `X1 X2 ...` — valores de entrada (números naturais): `10 100 7 8` carrega X1=10, X2=100, X3=7, X4=8
- `-v` — imprime o snapshot de todas as variáveis após cada comando

## Como os exemplos funcionam

L não tem desvio incondicional, então usamos um truque: `Z1 <- Z1 + 1` seguido de `IF Z1 != 0 GOTO R`. Como Z1 nunca volta a ser 0, o salto sempre acontece.

- Soma: move X1 para Y (um a um), depois move X2 para Y.
- Multiplicação: para cada unidade de X1, soma X2 em Y. Como somar X2 consome X2, o valor é copiado para Z2 e devolvido a X2 antes da próxima volta.


