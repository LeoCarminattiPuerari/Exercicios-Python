distancia= float(input('Qual será distância da sua viagem?  '))
if distancia < 200:
    valor= distancia * 0.5
    print(f'O valor da viagem será de R${valor:.2f}')
else:
    valor= distancia * 0.45
    print(f'\033[33mDesconto de viagem longa Adquirido!\033[0m\nO valor da sua viagem será de R${valor:.2f}')