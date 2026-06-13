velocidade= float(input('Qual a velocidade do seu carro? '))
if velocidade > 80:
    multa= (velocidade-80)*7
    print(f'\033[31;40mMultado!! sua multa é de {multa:.2f} reais\033[0m')
print('Tenha um bom dia e dirija com segurança')
