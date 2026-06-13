def leiaint(msg):
    while True:
        try:
            n=int(input(msg))
        except (ValueError, TypeError):
            print('ERRO! digite um número inteiro válido')
            continue
        except (KeyboardInterrupt):
            print('\nUsuário não digitou o número')
            break
        else:
            return n
        
def leiafloat(msg):
    while True:
        try:
            n=float(input(msg))
        except (ValueError, TypeError):
            print('ERRO! digite um número float válido')
            continue
        except (KeyboardInterrupt):
            print('\nUsuário não digitou o número')
            break
        else:
            return n

ni=leiaint('Digite um número inteiro: ')
nf=leiafloat('Digite um número float válido: ')
print(f'Você acabou de digitar o número inteiro {ni} e o número float {nf}')
