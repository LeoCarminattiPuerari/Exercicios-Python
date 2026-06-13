from random import randint
numeros=[]
def sorteia():
    for num in range(5):
        num=randint(0,21)
        numeros.append(num)
    print(numeros)
def somapar():
    soma=0
    for i in numeros:
        if i %2==0:
            soma+=i
    print(f'A soma dos pares é {soma}')
sorteia()
somapar()

