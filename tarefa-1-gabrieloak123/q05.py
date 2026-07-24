# - q05.py: dados dois inteiros **h** e **w**, o programa deve escrever na tela uma matriz $h \times w$ tal que $a_{ij} = j$. Por exemplo, se $h = 3 e w = 4$, será escrita a matriz [[0, 1, 2, 3], [0, 1, 2, 3], [0, 1, 2, 3]].
# 	- **entrada:** dois inteiros **h, w** como argumentos da linha de comando (use sys.argv)
# 	- **saída:** uma matriz do numpy com **h** linhas, **w** colunas e cujos elementos são tais que $a_{ij} = j$

import numpy as np
import sys

h = int(sys.argv[1])
w = int(sys.argv[2])

m = np.full((w, h), np.arange(0, w))
print(m)
