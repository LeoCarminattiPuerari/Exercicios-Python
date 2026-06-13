while True:
    num=int(input('Digite um número para descobrir a tabuada: '))
    if num<0:
        print('Número negativo - INVÁLIDO')
        break
    for i in range(0,11):
        print(f'{num} x {i} = {num*i}')
