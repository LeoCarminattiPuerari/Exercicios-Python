lista=[]
for i in range (5):
    num=int(input('Digite um valor numérico:  '))
    lista.append(num)
maior=max(lista)
menor=min(lista)
print(f'Você digitou os números {lista}')
print(f'O maior valor da lista é {maior} e está na posição(s): ',end='')
for i, v in enumerate(lista):
    if v == maior:
        print(f'{i}, ', end = '')
print(f'\nO menor valor da lista é {menor} e está na posição(s): ',end='')
for i, v in enumerate(lista):
    if v == menor:
        print(f'{i}, ', end  = '')