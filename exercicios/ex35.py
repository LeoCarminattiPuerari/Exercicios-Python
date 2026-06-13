num= int(input('Digite um número inteiro:  '))
print('Números primos são \033[32mVERDES\033[m')
print('Números NÃO primos são \033[31mVERMELHOS\033[m')
for i in range(1,num+1):
    if num % i == 0:
        print('\033[32m',end='')
    else:
        print('\033[31m',end='')
    print(f'{i} ',end='')