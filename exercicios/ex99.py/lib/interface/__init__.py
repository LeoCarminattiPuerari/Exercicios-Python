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

def linha(tam=40):
    return '-'*tam

def cabeçalho(txt):
    print(linha())
    print(txt.center(40))
    print(linha())

def menu(lista):
    cabeçalho('MENU PRINCIPAL')
    c=1
    for item in lista:
        print(f'{c} - {item}')
        c+=1
    print(linha())
    opc= leiaint('Sua Opção: ')
    return opc

