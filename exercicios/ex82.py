from time import sleep

for i in range(101):

    if i <= 15:
        cor = '\033[31m'
    elif i <= 65:
        cor = '\033[33m' 
    else:
        cor = '\033[32m'

    print(f'\rProgresso: {cor}{i}%\033[m', end='', flush=True)

    sleep(0.2)