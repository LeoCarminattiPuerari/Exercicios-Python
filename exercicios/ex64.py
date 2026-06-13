lista=[]
listap=[]
listai=[]
while True:
    num=int(input('Digite um número:  '))
    lista.append(num)
    if num %2==0:
        listap.append(num)
    else:
        listai.append(num)
    cont=input('Quer continuar? s/n:  ').lower().strip()
    if cont in ('n','não','nao'):
        break
print(f'Lista de números: {lista}')
print(f'Lista de números pares: {listap}')
print(f'Lista de números ímpares: {listai}')