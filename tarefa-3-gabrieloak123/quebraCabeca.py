# - quebraCabeca.py: o programa deve exibir na tela a reconstrução da imagem foto06.jpg a partir dos pedaços a.jpg (possui 10% do tamanho original), b.jpg (está rotacionada 90 graus), c.jpg e d.jpg.
# 	- **entrada:** nenhuma
# 	- **saída**: plot com a imagem foto06.jpg reconstruída a partir dos pedaços fornecidos
# 	- **observação:** utilize as funções do opencv, como resize, rotate e warpAffine para fazer a reconstrução

import cv2
import matplotlib.pyplot as plt
import numpy as np

a = cv2.imread("a.jpg")
b = cv2.imread("b.jpg")
c = cv2.imread("c.jpg")
d = cv2.imread("d.jpg")

a_rgb = cv2.cvtColor(cv2.resize(a, (450, 350)), cv2.COLOR_BGR2RGB)
b_rgb = cv2.cvtColor(cv2.rotate(
    b, cv2.ROTATE_90_COUNTERCLOCKWISE), cv2.COLOR_BGR2RGB)

t_c = np.float32([[0, 0], [450, 0], [0, 350]])
m_c = cv2.getAffineTransform(t_c, t_c)
c_rgb = cv2.cvtColor(cv2.warpAffine(c, m_c, (450, 350)), cv2.COLOR_BGR2RGB)

h, w = d.shape[:2]
f_d = np.float32([[450, 0], [900, 0], [450, 350]])
t_d = np.float32([[0, 0], [450, 0], [0, 350]])
m_d = cv2.getAffineTransform(f_d, t_d)
d_rgb = cv2.cvtColor(cv2.warpAffine(d, m_d, (450, 350)), cv2.COLOR_BGR2RGB)

fig, axs = plt.subplots(2, 2)
axs[0, 0].imshow(a_rgb)
axs[0, 0].axis("off")
axs[0, 1].imshow(b_rgb)
axs[0, 1].axis("off")
axs[1, 1].imshow(c_rgb)
axs[1, 1].axis("off")
axs[1, 0].imshow(d_rgb)
axs[1, 0].axis("off")

plt.tight_layout()
plt.savefig("quebracabeca.jpg")
