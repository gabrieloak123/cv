# - q06.py: dados dois inteiros **h** e **w**, o programa deve plotar na tela a imagem de um gradiente horizontal de tamanho $w \times h$ (w de largura, h de altura) em tons de cinza tal que $a_{ij} = j$.
# 	- **entrada:** dois inteiros **h, w** como argumentos da linha de comando (use sys.argv)
# 	- **saída:** plot com a imagem de uma matriz $h \times w$ tal que $a_{ij} = j$

import numpy as np
import sys
import matplotlib.pyplot as plt

h = int(sys.argv[1])
w = int(sys.argv[2])

m = np.full((w, h), np.arange(0, w))

plt.matshow(m)
plt.gray()
plt.savefig("q06.png")
