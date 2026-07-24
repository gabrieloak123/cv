import sys

# - q01.py: dado um inteiro **n**, gere uma sequência de inteiros seguindo a seguinte regra: se **n** for par, divida-o por 2 e se for ímpar,
# multiplique-o por 3 e some 1. Adicione os números dessa sequência na lista seq. Por exemplo,
# caso o inteiro passado como argumento for 22, será escrita na tela a lista: [22, 11, 34, 17, 52, 26, 13, 40, 20, 10, 5, 16, 8, 4, 2, 1].
# 	- **entrada:** um inteiro **n** como argumnto da linha de comando (use sys.argv)
# 	- **saída:** a sequência de números gerados escrita na tela

seq = []
n = int(sys.argv[1])

while n != 1:
    seq.append(int(n))

    if n % 2 == 0:
        n = n / 2
    else:
        n = n * 3 + 1

print(seq)
