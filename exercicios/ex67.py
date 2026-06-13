lista=[[],[]]
for i in range(1,8):
    num=int(input(f'Digite o {i} valor:  '))
    if num %2==0:
        lista[0].append(num)
    else:
        lista[1].append(num)
print(f'Lista de pares em ordem crescente: {sorted(lista[0])}')
print(f'Lista de ímpares em ordem crescente: {sorted(lista[1])}')