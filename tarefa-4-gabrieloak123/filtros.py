# - filtros.py: dados o nome de um arquivo de imagem e três inteiro (**t**, **lt** low-threshold, **ht** high-threshold), o programa deve exibir na tela:
#
# 	a) a imagem original
# 	b) o resultado da laplaciana
# 	c) o resultado do filtro de sobel em x (normalizado)
# 	d) o resultado do filtro de sobel em y (normalizado)
# 	e) o resultado do filtro de sobel (limiarização em **t** da magnitude do gradiente)
# 	f) o resultado do filtro de Canny (limiares **lt** e **ht** da histerese com duplo limiar)
#
# 	- **entrada:** nome do arquivo de imagem e três inteiros **t**, **lt** e **ht** (nessa ordem) como argumentos da linha de comando (use sys.argv)
# 	- **saída:** plot com a imagem original e os resultados (vide itens acima e imagem abaixo)
# 	- **observação:** pode utilizar as funções prontas Laplacian, Sobel e Canny
import cv2
import numpy as np
from matplotlib import pyplot as plt
import sys

img = cv2.imread(sys.argv[1], 0)
t = int(sys.argv[2])
lt = int(sys.argv[3])
ht = int(sys.argv[4])

grey = cv2.GaussianBlur(img, (3, 3), 0)
laplacian = cv2.Laplacian(grey, cv2.CV_16S, ksize=t)
sob_x = cv2.Sobel(grey, cv2.CV_64F, 1, 0, ksize=t)
sob_y = cv2.Sobel(grey, cv2.CV_64F, 0, 1, ksize=t)
sob = cv2.addWeighted(cv2.convertScaleAbs(
    sob_x), 0.5, cv2.convertScaleAbs(sob_y), 0.5, 0)
canny = cv2.Canny(img, lt, ht)

fig, axs = plt.subplots(2, 3)
axs = axs.ravel()

titles = ["Original", "Laplacian", "Sobel X", "Sobel Y", "Sobel", "Canny"]
filter = [grey, laplacian, sob_x, sob_y, sob, canny]

for i in range(6):
    axs[i].imshow(filter[i], cmap="grey")
    axs[i].set_title(titles[i])
    axs[i].axis("off")

plt.tight_layout()
plt.savefig("filters.jpg")
