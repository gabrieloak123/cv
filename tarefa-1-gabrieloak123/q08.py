# - q08.py: o programa deve exibir na tela as 4 imagens de patch01.jpg a patch04.jpg em subplots
# 	- utilize cv2.cvtcolor para transformar de bgr (ordem dos componentes de cor que o opencv utiliza) para rgb (ordem usual e que o matplotlib utiliza)
# 	- **entrada:** nenhuma
# 	- **saída:** plot com as 4 imagens
import numpy as np
import cv2
import sys
import matplotlib.pyplot as plt

p1 = cv2.imread(r'patch01.jpg')
p2 = cv2.imread(r'patch02.jpg')
p3 = cv2.imread(r'patch03.jpg')
p4 = cv2.imread(r'patch04.jpg')

rgb1 = cv2.cvtColor(p1, cv2.COLOR_BGR2RGB)
rgb2 = cv2.cvtColor(p2, cv2.COLOR_BGR2RGB)
rgb3 = cv2.cvtColor(p3, cv2.COLOR_BGR2RGB)
rgb4 = cv2.cvtColor(p4, cv2.COLOR_BGR2RGB)

mats = [rgb1, rgb2, rgb3, rgb4]

# plot
fig, axs = plt.subplots(2, 2)
axs = axs.ravel()

for i, mat in enumerate(mats):
    axs[i].imshow(mat)
    axs[i].axis("off")

plt.tight_layout()
plt.savefig("q08.jpg")
