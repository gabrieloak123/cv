# - limiar.py: dados um inteiro **t** e o nome de um arquivo de imagem, o programa deve exibir na tela a imagem original e o resultado da limiarização com limiar **t** nessa imagem.
# 	- **entrada:** nome do arquivo de imagem e inteiro **t** como argumentos da linha de comando (use sys.argv)
# 	- **saída:** plot com a imagem original e o resultado da limiarização
# 	- **observação:** não use funções prontas para limiarização
import cv2
import matplotlib.pyplot as plt
import numpy as np
import sys

filename = sys.argv[1]
t = int(sys.argv[2])

file = cv2.imread(filename)
rgb = cv2.cvtColor(file, cv2.COLOR_BGR2RGB)
grey = cv2.cvtColor(file, cv2.COLOR_BGR2GRAY)

y, x = grey.shape

for j in range(y):
    for i in range(x):
        if grey[j, i] > t:
            grey[j, i] = 1
        else:
            grey[j, i] = 0

mats = [rgb, grey]

fig, axs = plt.subplots(1, 2)
axs = axs.ravel()

for i, mat in enumerate(mats):
    axs[i].imshow(mat, cmap="gray" if mat.ndim == 2 else None)
    axs[i].axis("on")
    axs[i].set_xticks(np.arange(0, x+1, 250))
    axs[i].set_yticks(np.arange(0, y+1, 200))

plt.tight_layout()
plt.savefig("limiar.jpg")
