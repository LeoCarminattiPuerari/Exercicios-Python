import random
player_points = 0
computer_points= 0
empates= 0

while True:
    escolha = input('Escolha um: pedra , papel , tesoura:    ')
    opcao = random.choice(['pedra', 'papel', 'tesoura'])
    print(f'Computador escolheu {opcao}')
   
    if escolha == opcao:
        print('Empate')
        empates = empates +1
    elif (
        (escolha == 'pedra' and opcao == 'tesoura') or
        (escolha == 'tesoura' and opcao == 'papel') or
        (escolha == 'papel' and opcao == 'pedra')
    ):
        print('Você Ganhou')
        player_points = player_points + 1
    else:
        print('Você Perdeu')
        computer_points = computer_points + 1

    
    continuar = input('quer jogar de novo? se não quiser, digite não    ')

    if continuar == 'não' or 'nao' or 'n':
        print(f'seus pontos: {player_points}')
        print(f'pontos do inimigo: {computer_points}')
        print(f'empates: {empates}')
        break
    