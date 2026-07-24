arq = open('tabuada.txt', 'w')

# - q02.py: o programa deve escrever em um arquivo "tabuada.txt" a tabuada de 1 a 9 (nessa ordem), no seguinte formato para a tabuada de a: a x b = a*b (exemplo: 3 x 5 = 15). Veja o arquivo tabuadaGabarito.txt para ver a formatação completa.
# 	- **entrada:** nenhuma
# 	- **saída:** a tabuada escrita no arquivo tabuada.txt
# escrever a tabuada de 1 a 9 no arquivo
#
for i in range(1, 10):
    for j in range(1, 10):
        arq.writelines('{} x {} = {}\n'.format(i, j, i*j))

arq.close()
