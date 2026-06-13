from datetime import date
maiores=0
menores=0
ano = date.today().year
for i in range (1,8):
    nasc=int(input(f'Que ano a {i} pessoa nasceu: '))
    idade= ano -nasc
    if idade>=18:
        maiores +=1
    else:
        menores+=1
print(f'Quantidade de pessoas maiores de idade = {maiores}')
print(f'Quantidade de pessoas menores de idade = {menores}')