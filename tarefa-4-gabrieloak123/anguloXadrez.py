# - anguloXadrez.py: dados um inteiro **t** e o nome de um arquivo de imagem, o programa deve exibir na tela a rotação do tabuleiro de xadrez como um ângulo no intervalo $[0, \frac{\pi}{2}[$. O parâmetro **t** deve ser utilizado como limiar para o algoritmo.
#
# 	- **entrada:** nome do arquivo de imagem e inteiro **t** como argumentos da linha de comando (use sys.argv)
# 	- **saída:** o ângulo escrito na saída padrão (terminal)
# 	- **observação:** pode utilizar a função pronta Sobel. Dica: utilize arctan2 de numpy ou atan2 de math para calcular o ângulo em função dos componentes do vetor, atentando-se para o sistema de coordenadas da imagem (onde é calculado o gradiente) e o sistema de coordenadas cartesiano (onde é calculado o arco tangente). A pasta contém vários arquivos chessboardxx.png para testes, onde xx é o ângulo do tabuleiro. Caso queira, você também pode criar mais testes modificando o script gerarImagensXadrez.sh para gerar novas imagens.
import cv2
import numpy as np
from matplotlib import pyplot as plt
import sys
import math

img = cv2.imread(sys.argv[1], 0)
t = int(sys.argv[2])

grey = cv2.GaussianBlur(img, (3, 3), 0)

sob_x = cv2.Sobel(grey, cv2.CV_64F, 1, 0, ksize=t)
sob_y = cv2.Sobel(grey, cv2.CV_64F, 0, 1, ksize=t)
sob = cv2.addWeighted(cv2.convertScaleAbs(
    sob_x), 0.5, cv2.convertScaleAbs(sob_y), 0.5, 0)

ret, thresh = cv2.threshold(sob, 127, 255, cv2.THRESH_BINARY)
h, w = thresh.shape
p1, p2 = None, None

# varre linha por linha
for row in range(h):
    # índices dos pixels brancos nessa linha
    cols = np.where(thresh[row] > 0)[0]
    if len(cols) >= 2:  # achou pelo menos 2 pontos
        p1 = (cols[0], row)      # primeiro pixel branco
        p2 = (cols[-1], row)     # último pixel branco
        break

if p1 and p2:
    dx = p2[0] - p1[0]
    dy = p2[1] - p1[1]
    ang = np.degrees(np.arctan2(dy, dx))
    print(f"Pontos encontrados: {p1} e {p2}")
    print(f"Inclinação da reta: {ang:.2f}°")
else:
    print("Não encontrou duas bordas na mesma linha.")

fig, axs = plt.subplots(2, 1)
axs = axs.ravel()

axs[0].imshow(sob, cmap="grey")
axs[0].axis("off")
axs[1].imshow(thresh, cmap="grey")
axs[1].axis("off")


plt.tight_layout()
plt.savefig("chess.jpg")
