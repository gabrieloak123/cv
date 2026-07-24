# Instruções

- Siga fielmente a entrada e a saída solicitadas.

# Tarefa 4

- filtros.py: dados o nome de um arquivo de imagem e três inteiro (**t**, **lt** low-threshold, **ht** high-threshold), o programa deve exibir na tela:

	a) a imagem original
	b) o resultado da laplaciana
	c) o resultado do filtro de sobel em x (normalizado)
	d) o resultado do filtro de sobel em y (normalizado)
	e) o resultado do filtro de sobel (limiarização em **t** da magnitude do gradiente)
	f) o resultado do filtro de Canny (limiares **lt** e **ht** da histerese com duplo limiar)

	- **entrada:** nome do arquivo de imagem e três inteiros **t**, **lt** e **ht** (nessa ordem) como argumentos da linha de comando (use sys.argv)
	- **saída:** plot com a imagem original e os resultados (vide itens acima e imagem abaixo)
	- **observação:** pode utilizar as funções prontas Laplacian, Sobel e Canny

	![](filtros.jpg)

- anguloXadrez.py: dados um inteiro **t** e o nome de um arquivo de imagem, o programa deve exibir na tela a rotação do tabuleiro de xadrez como um ângulo no intervalo $[0, \frac{\pi}{2}[$. O parâmetro **t** deve ser utilizado como limiar para o algoritmo.

	- **entrada:** nome do arquivo de imagem e inteiro **t** como argumentos da linha de comando (use sys.argv)
	- **saída:** o ângulo escrito na saída padrão (terminal)
	- **observação:** pode utilizar a função pronta Sobel. Dica: utilize arctan2 de numpy ou atan2 de math para calcular o ângulo em função dos componentes do vetor, atentando-se para o sistema de coordenadas da imagem (onde é calculado o gradiente) e o sistema de coordenadas cartesiano (onde é calculado o arco tangente). A pasta contém vários arquivos chessboardxx.png para testes, onde xx é o ângulo do tabuleiro. Caso queira, você também pode criar mais testes modificando o script gerarImagensXadrez.sh para gerar novas imagens.

	![](chessboard48.png)
