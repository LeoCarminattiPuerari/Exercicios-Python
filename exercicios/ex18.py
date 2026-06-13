salario= float(input('Qual seu salário?  '))
if salario>1250:
    aumento = salario + (salario/10)
    print(f'Seu salário com aumento de 10% ficou {aumento}')
if salario <=1250:
    aumento = salario + (salario * (15/100))
    print(f'Seu salário com aumento de 15% ficou {aumento}')
