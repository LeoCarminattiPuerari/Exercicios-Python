num=float(input('Digite um número pra progressão aritmética:  '))
raz=float(input('Digite a razão:  '))
c=1
total=int(input('Quantos termos você quer na PA?  '))
while c<=total:
    print(f'{num} -> ', end='')
    num+=raz
    c+=1
print('FIM')