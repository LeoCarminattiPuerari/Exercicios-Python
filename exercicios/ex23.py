from datetime import date

print('\033[32mVERIFICAÇÃO DE ALISTAMENTO MILITAR\033[0m')
print('='*40)
atual = date.today().year
nasc = int(input('Que ano você nasceu: '))
idade = atual - nasc
pergunta = input('Você já se alistou? sim ou não  ').lower()

if pergunta in ('sim' or 's' or 'si'):
    print('Ok ótimo, tenha um bom dia')
else:
    if idade > 18:
        saldo= idade - 18
        print(f'Você deveria ter se alistado a {saldo} anos\nNo ano {atual - saldo}')
    elif idade < 18:
        saldo = 18 - idade
        print(f'Você terá que se alistar daqui a {saldo} anos\nNo ano {atual+saldo}')
    elif idade == 18:
        print(f'Você deve se alistar AGORA')


