# - q09.py: o programa deve exibir em um plot duas imagens: (1) patch01.jpg e (2) o filtro de canny aplicado na primeira imagem (pesquise como utilizar cv2.canny), usando 100 e 200 como limiares nos argumentos.
# 	- **entrada:** nenhuma
# 	- **saída:** plot com a imagem patch01.jpg e uma segunda imagem com o resultado obtido pelo filtro Canny
import numpy as np
import cv2
import sys
import matplotlib.pyplot as plt

p = cv2.imread(r'patch01.jpg')
rgb = cv2.cvtColor(p, cv2.COLOR_BGR2RGB)
canny = cv2.Canny(p, 100, 200)

mats = [rgb, canny]
fig, axs = plt.subplots(1, 2)
axs = axs.ravel()

for i, mat in enumerate(mats):
    axs[i].imshow(mat)
    axs[i].axis("off")

plt.tight_layout()
plt.savefig("q09.jpg")
