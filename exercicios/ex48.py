v=soma=menor=maior=0
while True:
    num=int(input('Digite um número: '))
    soma+=num
    v+=1
    if v == 1:
        maior = menor = num
    else:
        if num> maior:
            maior = num
        elif num<menor:
            menor = num
    cont=input('Quer continuar? [S/N]  ').lower().strip()
    if cont == 'n' or cont == 'nao' or cont == 'não':
        break
media = soma/v
print(f'{v} números foram digitados\nA média dos números digitadas é {media}\nO maior número é {maior} e o menor é {menor}')