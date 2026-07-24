# - log.py: dados o nome de um arquivo de imagem e um número real **k**, o programa deve exibir na tela a imagem original e o resultado da transformação logarítmica (clarear) e logarítmica inversa (escurecer) com parâmetro **k** (vide significado deste parâmetro nos slides)
# 	- **entrada:** nome do arquivo de imagem e inteiro **t** como argumentos da linha de comando (use sys.argv)
# 	- **saída:** plot com a imagem original, o resultado da transformação logarítmica e o da transformação logarítmica inversa
# 	- **observação:** não use funções prontas para transformação logarítmica ou sua inversa
import cv2
import matplotlib.pyplot as plt
import numpy as np
import sys
import math as m

filename = sys.argv[1]
k = float(sys.argv[2])

file = cv2.imread(filename)
rgb = cv2.cvtColor(file, cv2.COLOR_BGR2RGB)
grey = cv2.cvtColor(file, cv2.COLOR_BGR2GRAY)
greyf = grey.astype(np.float32)
lg = np.zeros_like(greyf)
inv = np.zeros_like(greyf)

y, x = grey.shape

for j in range(y):
    for i in range(x):
        lg[j, i] = 255 * (m.log10(1 + grey[j, i] * k) / m.log10(1 + 255 * k))

for j in range(y):
    for i in range(x):
        inv[j, i] = (
            m.pow(10, (grey[j, i] * m.log10(1 + 255 * k))/255) - 1) / k

mats = [rgb, lg, inv]

fig, axs = plt.subplots(1, 3)
axs = axs.ravel()

for i, mat in enumerate(mats):
    axs[i].imshow(mat, cmap="gray" if mat.ndim == 2 else None)
    axs[i].axis("on")
    axs[i].set_xticks(np.arange(0, x+1, 500))
    axs[i].set_yticks(np.arange(0, y+1, 200))

plt.tight_layout()
plt.savefig("log.jpg")
