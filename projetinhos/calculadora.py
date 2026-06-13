while True:

        numero1 = float(input('Digite o número: '))
        numero2 = float(input('Digite o número: '))

        if numero1 or numero2 != int:
            print('você não colocou um numero')
            break
    
        print('Escolha a operação, + , - , * , / , ** ')
        operacao = str(input('Qual operaçao voce quer? '))
        if operacao != str:
            print('você não colocou uma operação adequada')
            break

        elif  operacao  == '+':
            resultado = numero1 + numero2
            print(f'O resultado é {resultado}')

        elif  operacao  == '-':
            resultado = numero1 - numero2
            print(f'O resultado é {resultado}')

        elif  operacao  == '*':
            resultado = numero1 * numero2
            print(f'O resultado é {resultado}')

        elif  operacao  == '/':
            resultado = numero1 / numero2
            print(f'O resultado é {resultado}')

        elif  operacao  == '**':
            resultado= numero1 ** numero2
            print(f'O resultado é {resultado}')
    
        print('você não colocou uma operação adequada')
        break