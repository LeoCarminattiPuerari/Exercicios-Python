matriz=[[0,0,0],[0,0,0],[0,0,0]]
pares=soma_terceira_coluna=maior=0
for l in range(3):
    for c in range (3):
        matriz[l][c]=int(input(f'Digite o número {[l,c]}: '))
        if matriz[l][c] % 2==0:
            pares+=matriz[l][c]
        if matriz[l][2]:
            soma_terceira_coluna+=matriz[l][2]
        for c in range(3):
            if c == 0:
                maior=matriz[1][c]
            elif matriz[1][c] > maior:
                maior = matriz[1][c]
print('-'*40)
for l in range(3):
    for c in range (3):
        print(f'[{matriz[ l ][ c ]}]',end='')
    print()
print('-'*40)
print(f'Soma dos pares é {pares}')
print(f'A soma dos valores da terceira coluna é {soma_terceira_coluna}')
print(f'O maior da segunda linha é o {maior}')