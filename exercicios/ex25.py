from datetime import date
atual=date.today().year
ano = int(input('Que ano o atleta nasceu?  '))
idade = atual - ano
if idade <= 9:
    print('Atleta MIRIM')
elif idade <= 14:
    print('Atleta INFANTIL')
elif idade <=19:
    print('Atleta JUNIOR')
elif idade <=25:
    print('Atleta SENIOR')
else:
    print('Atleta MASTER')