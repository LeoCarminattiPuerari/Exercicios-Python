a=float(input('Digite o valor do primeiro segmento:  '))
b=float(input('Digite o valor do segundo segmento:  '))
c=float(input('Digite o valor do terceiro segmento:  '))

if a+b < c:
    print('Não é possivel formar um triangulo')
elif a+c < b:
    print('Não é possivel formar um triangulo')
elif b+c<a:
    print('Não é possivel formar um triangulo')
else:
    print('É possivel formar um triangulo')