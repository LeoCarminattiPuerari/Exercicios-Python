lista=[]
for i in range(5):
    num=int(input('Digite um valor numérico: '))
    if i==0 or num > lista[-1]:
        lista.append(num)
        print('Adcionado ao final da lista...')
    else:
        posicao = 0
        while posicao < len(lista):
            if num <=  lista[posicao]:
                lista.insert(posicao,num)
                print(f'Adcionado na posição {posicao}')
                break
            posicao+=1
print(f'Os valores digitados em ordem foram {lista}')