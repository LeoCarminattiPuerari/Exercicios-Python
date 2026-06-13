a=int(input('Primeiro valor: '))
b=int(input('Segundo valor: '))
c=int(input('Terceiro valor: '))

menor = a
if b<a and b<c:
    menor=b
if c<a and c<b:
    menor=c
maior= a
if b>a and b>c:
    maior=b
if c>a and c>b:
    maior = c
print(f'\033[32mO menor valor é o {menor}\033[0m')
print(f'\033[34mO maior valor é o {maior}\033[0m')