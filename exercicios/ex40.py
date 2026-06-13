sexo=input('Qual seu sexo? M/F:  ').upper().strip()
while sexo not in ['M','F']:
    sexo= input('Sexo não corresponde a uma das opções, digite novamente o sexo correto M para masculino e F para feminino:   ').upper().strip()
if sexo=='F':
    print(f'Sexo feminino. Validado com sucesso!')
else:
    print(f'Sexo masculino. Validado com sucesso!')