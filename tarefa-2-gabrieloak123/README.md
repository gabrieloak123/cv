# Instruções

- Siga fielmente a entrada e a saída solicitadas.

# Tarefa 2

- limiar.py: dados um inteiro **t** e o nome de um arquivo de imagem, o programa deve exibir na tela a imagem original e o resultado da limiarização com limiar **t** nessa imagem.
	- **entrada:** nome do arquivo de imagem e inteiro **t** como argumentos da linha de comando (use sys.argv)
	- **saída:** plot com a imagem original e o resultado da limiarização
	- **observação:** não use funções prontas para limiarização

	![](limiarGabarito.jpg)

- log.py: dados o nome de um arquivo de imagem e um número real **k**, o programa deve exibir na tela a imagem original e o resultado da transformação logarítmica (clarear) e logarítmica inversa (escurecer) com parâmetro **k** (vide significado deste parâmetro nos slides)
	- **entrada:** nome do arquivo de imagem e inteiro **t** como argumentos da linha de comando (use sys.argv)
	- **saída:** plot com a imagem original, o resultado da transformação logarítmica e o da transformação logarítmica inversa
	- **observação:** não use funções prontas para transformação logarítmica ou sua inversa
		
	![](logGabarito.jpg)

- eqhist.py: dado o nome de um arquivo de imagem, o programa deve exibir na tela a imagem original e o resultado da equalização do histograma
	- **entrada:** nome do arquivo de imagem (use sys.argv)
	- **saída:** plot com a imagem original e o resultado da equalização do histograma
	- **observação:** pode, caso queira, utilizar cv2.equalizeHist
