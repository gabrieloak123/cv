import sys

# - q03.py: defina uma função chamada fatorial que retorne o fatorial de um inteiro passado como parâmetro e outra função chamada coefBinomial
# com dois parâmetros **a** e **b** e retorne o coeficiente binomial **a** sobre **b**. O programa deve
# receber dois inteiros **n** e **k** como argumento da linha de comando (use sys.argv) e escrever na tela o resultado do
# coeficiente binomial **n** sobre **k** (se $k \ge n$, o programa nada deve escrever).
# 	- **entrada:** um inteiro **n** e um inteiro **k** como argumnto da linha de comando (use sys.argv)
# 	- **saída:** o coeficiente binomial **n** sobre **k** caso $k \lt n$


def fatorial(n):
    if n < 2:
        return n
    else:
        return n * fatorial(n-1)


def coefBinomial(a, b):
    return fatorial(a) / (fatorial(b) * fatorial(a - b))


n = int(sys.argv[1])
k = int(sys.argv[2])

print(int(coefBinomial(n, k)))
