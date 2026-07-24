# - q07.py: o programa deve gravar em um arquivo 'q07.jpg' o plot das seguintes 6 imagens (em 2 linhas e 3 colunas) de tamanho $280 \times 200$ (280 colunas, 200 linhas):
# 	- imagem repleta de cinza (intensidade 127)
# 	- imagem repleta de branco (intensidade 255)
# 	- listras verticais com largura 30
# 	- listras horizontais com altura 30
# 	- padrão xadrez com casas de lado 30
# 	- imagem com intensidades aleatórias entre 0 e 255 (utilize np.random.randint)
#
# 	![](q07gabarito.jpg)
#
# 	- **entrada:** nenhuma
# 	- **saída:** plot conforme imagem acima

import numpy as np
import matplotlib.pyplot as plt

h = 200
w = 280

# imagens
grey = np.full((h, w), 127,)
white = np.full((h, w), 255)

horizontal = np.full((h, w), 255)
for i in range(0, h, 30):
    if (i // 30) % 2 == 1:
        horizontal[i:i+30, :] = 0

vertical = np.full((h, w), 255)
for j in range(0, w, 30):
    if (j // 30) % 2 == 1:
        vertical[:, j:j+30] = 0

chess = np.full((h, w), 255)
for i in range(0, h, 30):
    for j in range(0, w, 30):
        if ((i // 30) + (j // 30)) % 2 == 1:
            chess[i:i+30, j:j+30] = 0

random = np.random.randint(256, size=(h, w))

# lista de imagens
mats = [grey, white, vertical, horizontal, chess, random]

# plot
fig, axs = plt.subplots(2, 3)
axs = axs.ravel()

for i, mat in enumerate(mats):
    axs[i].imshow(mat, cmap="gray", vmin=0, vmax=255)
    axs[i].axis("on")
    axs[i].set_xticks(np.arange(0, w+1, 100))
    axs[i].set_yticks(np.arange(0, h+1, 100))

plt.tight_layout()
plt.savefig("q07.jpg")
