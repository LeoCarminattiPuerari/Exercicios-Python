num = int(input('Digite um número inteiro:   '))
print('Escolha uma dessas opções de conversão -\n[1]binário\n[2]octal\n[3]hexadecimal')
escolha=int(input('Qual sua escolha? '))
if escolha == 1:
    print(f'O número {num} convertido em binário fica {bin(num)[2:]}')
elif escolha == 2:
    print(f'O número {num} convertido em octal fica {oct(num)[2:]}')
elif escolha == 3:
    print(f'O número {num} convertido em hexadecimal fica {hex(num)[2:]}')
else:
    print('Isso não é uma escolha válida')
