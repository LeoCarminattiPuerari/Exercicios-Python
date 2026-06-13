print('======== Caixa Eletrônico ========')
saque=int(input('Quanto você quer sacar: '))
total = saque
ced=50
totalced=0
while True:
    if total>=ced:
        total-=ced
        totalced+=1
    else:
        if totalced >0:
            print(f'Total de {totalced} cédulas de {ced} reais')
        if ced == 50:
            ced=20
        elif ced == 20:
            ced=10
        elif ced == 10:
            ced =1
        totalced=0
        if total ==0:
            break
print('='*35)
print('Volte sempre ao caixa eletronico! Tenha um bom dia')