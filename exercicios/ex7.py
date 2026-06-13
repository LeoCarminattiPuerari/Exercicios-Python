num= input('Digite um número:  ')
print(f'Analisando o número {num}...')
if len(num)==1:
    print(f'Unidade:{num[0]}')
elif len(num)==2:
    print(f'Unidade:{num[1]}')
    print(f'Dezena:{num[0]}0')
elif len(num)==3:
    print(f'Unidade:{num[2]}')
    print(f'Dezena:{num[1]}0')
    print(f'Centena:{num[0]}00')
elif len(num)==4:
    print(f'Unidade:{num[3]}')
    print(f'Dezena:{num[2]}0')
    print(f'Centena:{num[1]}00')
    print(f'Milhar:{num[0]}000')
else:
    print('ERRO, o número deve ter até 4 digitos')