temp=[]
prin=[]
maior=menor=0
while  True:
    temp.append(input('Digite o nome da pessoa:  '))
    temp.append(float(input('Digite o peso da pessoa:  ')))
    if len(prin) ==0:
        maior=menor= temp[1]
    else:
        if temp[1]>maior:
            maior=temp[1]
        if temp[1]<menor:
            menor=temp[1]
    prin.append(temp[:])
    temp.clear()
    cont = input('Quer continuar? s/n:  ').lower().strip()
    if cont in ('n','nao','não'):
        break
print(f'Foram cadastrados {len(prin)} pessoas')
print(f'O maior peso foi {maior}KG, quem tem esses peso é: ',end='')
for i in prin:
    if i[1]==maior:
        print(f'{i[0]}',end='')
print(f'\nO menor peso foi {menor}KG, quem tem esses peso é: ',end='')
for i in prin:
    if i[1] ==menor:
        print(f'{i[0]}',end='')
        