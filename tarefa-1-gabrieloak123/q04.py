# - q04.py: dados três inteiros **h, w, x**, escreva uma matriz $h \times w$ (h linhas e w colunas) repleta de x.
# Por exemplo, se $h = 2, w = 3, x = 7$, será escrita a matriz [[7. 7. 7.] [7. 7. 7.]].
# 	- **entrada:** três inteiros **h, w, x** como argumentos da linha de comando (use sys.argv)
# 	- **saída:** uma matriz do numpy com **h** linhas, **w** colunas e cujos elementos são iguais a x

import numpy as np
import sys

h = int(sys.argv[1])
w = int(sys.argv[2])
x = int(sys.argv[3])

m = np.full((w, h), x)
print(m)
