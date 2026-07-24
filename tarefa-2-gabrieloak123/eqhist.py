# - eqhist.py: dado o nome de um arquivo de imagem, o programa deve exibir na tela a imagem original e o resultado da equalização do histograma
# 	- **entrada:** nome do arquivo de imagem (use sys.argv)
# 	- **saída:** plot com a imagem original e o resultado da equalização do histograma
# 	- **observação:** pode, caso queira, utilizar cv2.equalizeHist

import cv2
import matplotlib.pyplot as plt
import numpy as np
import sys

filename = sys.argv[1]
file = cv2.imread(filename)
rgb = cv2.cvtColor(file, cv2.COLOR_BGR2RGB)
grey = cv2.cvtColor(file, cv2.COLOR_BGR2GRAY)
hist = cv2.equalizeHist(grey)

fig, axs = plt.subplots(1, 2)
axs = axs.ravel()

mats = [rgb, hist]

for i, mat in enumerate(mats):
    axs[i].imshow(mat, cmap="gray" if mat.ndim == 2 else None)
    axs[i].axis("on")

plt.tight_layout()
plt.savefig("hist.jpg")
