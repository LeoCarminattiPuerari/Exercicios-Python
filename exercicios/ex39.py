somaidade=0
maioridadehomem=0
nomevelho=''
idademulher=0
for i in range(1,5):
    print(f'----- {i}ª PESSOA ----- ')
    nome=input('Qual o nome da pessoa:  ').strip()
    idade= int(input('Qual a idade da pessoa:  '))
    somaidade += idade
    sexo=input('Qual o sexo da pessoa / F para feminino e M para masculino:  ').strip().upper()
    if i == 1 and sexo=='M':
        maioridadehomem=idade
        nomevelho=nome
    else:
        if idade>maioridadehomem and sexo=='M':
            maioridadehomem=idade
            nomevelho=nome
    if sexo == 'F' and idade<20:
        idademulher+=1
media=somaidade/4
print(f'A média das idades é {media}')
print(f'O nome do homem mais velho é {nomevelho} e ele tem {maioridadehomem} anos')
print(f'Tem no total {idademulher} mulher com menos de 20 anos')
