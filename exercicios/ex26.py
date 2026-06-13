peso= float(input('Qual seu peso?  '))
altura= float(input('Qual sua altura em metros?  '))
imc= peso / (altura**2)
if imc < 18.5:
    print(f'você tem {peso}kg, {altura}m e está abaixo do peso! com imc de {imc:.2f}')
elif imc < 25:
    print(f'você tem {peso}kg, {altura}m e está no peso ideal! com imc de {imc:.2f}')
elif imc < 30:
    print(f'você tem {peso}kg, {altura}m e está acima do peso! com imc de {imc:.2f}')
elif imc < 40:
    print(f'você tem {peso}kg, {altura}m e você está obeso! com imc de {imc:.2f}')
else:
    print(f'você tem {peso}kg, {altura}m e tem obesidade mórbida! com imc de {imc:.2f}')