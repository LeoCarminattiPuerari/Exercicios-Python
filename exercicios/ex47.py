soma= 0
cont=0
while True:
    num=int(input('Digite um número [ 999 para parar ]: '))
    if num==999:
        break
    cont+=1
    soma+=num
print(f'Foram digitados {cont} números e sua soma é {soma}')