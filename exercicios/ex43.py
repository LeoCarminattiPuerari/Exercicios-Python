n1= int(input('Digite o primeiro número:  '))
n2= int(input('Digite o segundo número:  '))
while True:
    print('[ 1 ] somar\n[ 2 ] multiplicar\n[ 3 ] maior\n[ 4 ] novos números\n[ 5 ] Sair do programa')
    try:
        opcao = int(input('Qual a sua opção?  '))

    except ValueError:
        print('\033[33mDigite apenas números!\033[m')
        continue
    
    if opcao == 1:
        soma=n1+n2
        print(f'\033[33mA soma de {n1} + {n2} é igual a {soma}\033[m\ncontinuando...\n ')
    elif opcao == 2:
        mult = n1 * n2
        print(f'\033[33mA multiplicação de {n1} e {n2} é igual a {mult}\033[m\ncontinuando...\n ')
    elif opcao == 3:
        if n1 > n2:
            print(f'\033[33m{n1} é maior que {n2}\033[m\ncontinuando...\n ')
        elif n2>n1:
            print(f'\033[33m{n2} é maior que {n1}\033[m\ncontinuando...\n ')
        else:
            print('\033[33mOs dois números são iguais.\033[m')
    elif opcao == 4:
        print('Informe os números novamente:  ')
        n1= int(input('Digite o primeiro número:  '))
        n2= int(input('Digite o segundo número:  '))
    elif opcao == 5:
        print('\033[33mFinalizando...\033[m')
        break
    else:
        print('\033[33mOpção inválida, tente de novo.\033[m\ncontinuando...\n ')
    print('=-='*20)
print('Fim do programa!')