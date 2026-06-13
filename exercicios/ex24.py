nota1=float(input('Qual sua primeira nota? '))
nota2=float(input('Qual sua segunda nota? '))
media = (nota1+nota2)/2
if media >= 7:
    print(f'média {media}')
    print('\033[32mAPROVADO!\033[0m')
elif 7>media>5:
    print(f'média {media}')
    print('\033[33mRECUPERAÇÃO!\033[0m')
else:
    print(f'média {media}')
    print('\033[31mREPROVADO!\033[0m')