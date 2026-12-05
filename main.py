import re
import sys

LIMITE_PASSOS = 1000000  

def erro(mensagem):
    print("Erro:", mensagem)
    sys.exit(1)


def normaliza(nome):
    nome = nome.upper()
    if nome == "X" or nome == "Z":
        nome = nome + "1"
    return nome


def nome_valido(nome):
    return re.fullmatch(r"X\d+|Z\d+|Y", nome) is not None


def ler_programa(caminho):
    try:
        arquivo = open(caminho, encoding="utf-8")
    except OSError:
        erro("não consegui abrir o arquivo " + caminho)

    instrucoes = []  
    rotulos = {}    
    for numero, linha in enumerate(arquivo, start=1):
        linha = linha.split("#")[0].strip()  
        if linha == "":
            continue

        rotulo = None
        m = re.match(r"\[(\w+)\]\s*(.*)", linha)
        if m:
            rotulo = m.group(1).upper()
            linha = m.group(2).strip()
            if linha == "":
                erro("linha " + str(numero) + ": rótulo sem instrução")
            if rotulo in rotulos:
                erro("linha " + str(numero) + ": rótulo " + rotulo + " repetido")
            rotulos[rotulo] = len(instrucoes)
        
        m = re.fullmatch(r"(\w+)\s*(?:<-|←)\s*(\w+)\s*\+\s*1", linha)
        if m:
            v1 = normaliza(m.group(1))
            v2 = normaliza(m.group(2))
            if v1 != v2 or not nome_valido(v1):
                erro("linha " + str(numero) + ": instrução inválida -> " + linha)
            instrucoes.append(("inc", v1, None, v1 + " <- " + v1 + " + 1", numero))
            continue

        m = re.fullmatch(r"(\w+)\s*(?:<-|←)\s*(\w+)\s*[-−]\s*1", linha)
        if m:
            v1 = normaliza(m.group(1))
            v2 = normaliza(m.group(2))
            if v1 != v2 or not nome_valido(v1):
                erro("linha " + str(numero) + ": instrução inválida -> " + linha)
            instrucoes.append(("dec", v1, None, v1 + " <- " + v1 + " - 1", numero))
            continue

        m = re.fullmatch(r"IF\s+(\w+)\s*(?:!=|≠)\s*0\s+GOTO\s+(\w+)", linha, re.IGNORECASE)
        if m:
            v = normaliza(m.group(1))
            destino = m.group(2).upper()
            if not nome_valido(v):
                erro("linha " + str(numero) + ": variável inválida -> " + v)
            instrucoes.append(("if", v, destino, "IF " + v + " != 0 GOTO " + destino, numero))
            continue

        erro("linha " + str(numero) + ": instrução inválida -> " + linha)

    arquivo.close()
    return instrucoes, rotulos


def chave_ordem(nome):
    ordem = {"X": 0, "Z": 1, "Y": 2}
    numero = 0
    if len(nome) > 1:
        numero = int(nome[1:])
    return (ordem[nome[0]], numero)


def mostra_variaveis(variaveis):
    partes = []
    for nome in sorted(variaveis, key=chave_ordem):
        partes.append(nome + "=" + str(variaveis[nome]))
    return " ".join(partes)


def executar(instrucoes, rotulos, entradas, verbose):
    variaveis = {}
    for i in range(len(entradas)):
        variaveis["X" + str(i + 1)] = entradas[i]
    for ins in instrucoes:
        if ins[1] not in variaveis:
            variaveis[ins[1]] = 0
    if "Y" not in variaveis:
        variaveis["Y"] = 0

    if verbose:
        print("estado inicial |", mostra_variaveis(variaveis))

    pc = 0  
    passos = 0
    while pc < len(instrucoes):
        if passos >= LIMITE_PASSOS:
            erro("passou de " + str(LIMITE_PASSOS) + " passos (talvez loop infinito)")

        tipo, var, destino, texto, linha = instrucoes[pc]

        if tipo == "inc":
            variaveis[var] = variaveis[var] + 1
            pc = pc + 1
        elif tipo == "dec":
            if variaveis[var] > 0:  # não existe número negativo
                variaveis[var] = variaveis[var] - 1
            pc = pc + 1
        else:  # IF V != 0 GOTO L
            if variaveis[var] != 0:
                if destino in rotulos:
                    pc = rotulos[destino]
                else:
                    pc = len(instrucoes)  
            else:
                pc = pc + 1

        passos = passos + 1
        if verbose:
            print("passo " + str(passos) + " | linha " + str(linha) + ": " + texto
                  + " | " + mostra_variaveis(variaveis))

    return variaveis["Y"], passos


def main():
    argumentos = sys.argv[1:]

    verbose = False
    if "-v" in argumentos:
        verbose = True
        argumentos.remove("-v")

    if len(argumentos) < 1:
        print("Uso: ./main.py [-v] programa.l X1 X2 X3 ...")
        sys.exit(1)

    caminho = argumentos[0]
    entradas = []
    for texto in argumentos[1:]:
        if not texto.isdigit():
            erro("as entradas precisam ser números naturais: " + texto)
        entradas.append(int(texto))

    instrucoes, rotulos = ler_programa(caminho)
    saida, passos = executar(instrucoes, rotulos, entradas, verbose)

    print("Saída: Y = " + str(saida) + " (" + str(passos) + " passos)")


main()