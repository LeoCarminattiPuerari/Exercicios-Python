lista=[]
while True:
    num= int(input('Digite o valor que quer adcionar:  '))
    if num in lista:
        print('Este número já está na lista.')
    else:
        lista.append(num)
    cont=input('Quer adcionar mais? s/n:  ').lower().strip()
    if cont in ('n','nao','não'):
        break
print(f'Você digitou os valores {sorted(lista)}')