# - perspectiveTransform.py: o programa deve exibir na tela a imagem livro.jpg e somente a área do livro em uma nova imagem
# 	- **entrada:** nenhuma
# 	- **saída:** plot com a imagem livro.jpg e uma outra imagem contendo somente a área do livro
# 	- **observação:** deve utilizar getPerspectiveTransform e warpPerspective para esta tarefa
#
import cv2
import matplotlib.pyplot as plt
import numpy as np

file = cv2.imread("livro.jpg")
rbg = cv2.cvtColor(file, cv2.COLOR_BGR2RGB)

y, x, c = rbg.shape

to_transform = np.float32([[55, 110], [470, 30],
                          [160, 780], [670, 655]])
replace = np.float32([[0, 0], [400, 0],
                     [0, 500], [400, 500]])
matrix = cv2.getPerspectiveTransform(to_transform, replace)
transformed = cv2.warpPerspective(rbg, matrix, (400, 500))

fig, axs = plt.subplots(1, 2)
axs = axs.ravel()

axs[0].imshow(rbg)
axs[0].axis("on")
axs[0].set_xticks(np.arange(0, x+1, 200))
axs[0].set_yticks(np.arange(0, y+1, 100))

y, x, c = transformed.shape

axs[1].imshow(transformed)
axs[1].axis("on")
axs[1].set_xticks(np.arange(0, x+1, 200))
axs[1].set_yticks(np.arange(0, y+1, 100))

plt.tight_layout()
plt.savefig("transform.jpg")
