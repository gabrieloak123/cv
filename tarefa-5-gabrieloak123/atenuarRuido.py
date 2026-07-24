# Nesta pasta há 6 arquivos de imagens com ruído (vide subseção abaixo sobre cada uma), além de uma imagem (cristo.jpg) que foi utilizada para gerá-las. O objetivo desta tarefa é atenuar o ruído de forma a obter um resultado visual satisfatório (o aumento do PSNR é um bom sinal). Fique livre para escolher o filtro e parâmetros que produzam os melhores resultados (pode se limitar aos que constam nos slides).
#
# Você pode fazer testes com outras imagens, mas o professor utilizará a imagem cristo.jpg para avaliar a resolução.
#
# - atenuarRuido.py: dado o nome do arquivo de imagem de referência (o que servirá para calcular o PSNR) e um inteiro k (entre 0 e 5), o programa deve exibir na tela a imagem ruidok.png e a imagem com o ruído atenuado pelo melhor filtro que tenha encontrado com o PSNR na legenda (utilize cv2.PSNR).
#
# 	- **entrada:** nome do arquivo de imagem e inteiro **k** como argumentos da linha de comando (use sys.argv)
# 	- **saída:** plot com o ruído atenuado da imagem ruidok.png e o PSNR na legenda
# 	- **observação:** pode utilizar quaisquer funções prontas do opencv ou numpy, caso ajudem na tarefa. O programa deve estar programado para exibir somente uma das 6 imagens para facilitar a visualização.
import cv2
import sys
import numpy as np
import random
import matplotlib.pyplot as plt
import math

# cristo0 - pouco sal - medianBlur foi o melhor
# cristo1 - exponencial - GaussianBlur foi o melhor
# cristo2 - muito sal - medianBlur foi o melhor
# cristo3 - muita pimenta - fastNLMeans foi o melhor
# cristo4 - uniforme - bilateralFilter foi o melhor
# cristo5 - muito sal e pimenta - medianBlur e Gaussian empatam

imgOriginal = cv2.imread(sys.argv[1], 0)
k = int(sys.argv[2])

img = cv2.imread('ruido' + str(k) + '.png', 0)

if k == 0:
    imgResultante = cv2.blur(img, (2, 2))
if k == 1:
    imgResultante = cv2.GaussianBlur(img, (3, 3), 0)
if k == 2:
    imgResultante = cv2.medianBlur(img, 3)
if k == 3:
    imgResultante = cv2.fastNlMeansDenoising(img)
if k == 4:
    imgResultante = cv2.bilateralFilter(img, d=9, sigmaColor=75, sigmaSpace=75)

plt.subplot(1, 2, 1)
plt.imshow(img, cmap='gray')
plt.subplot(1, 2, 2)
plt.imshow(imgResultante, cmap='gray')
plt.title('PSNR = ' + str("%.2f" % cv2.PSNR(imgResultante, imgOriginal)))
plt.savefig("compare.jpg")
