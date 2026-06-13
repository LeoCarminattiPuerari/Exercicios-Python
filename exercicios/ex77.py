todos=[]
pessoa={}
soma=media=0
while True:
    pessoa.clear()
    pessoa['nome']=input('Nome:  ')
    while True:
        pessoa['sexo']=input('Sexo M/F:  ').lower()[0]
        if pessoa['sexo'] in 'mf':
            break
        print('ERRO! digite apenas m ou f ')
    pessoa['idade']=int(input('Idade:  '))
    soma+= pessoa['idade']
    todos.append(pessoa.copy())
    while True: 
        cont=input('Quer continuar? s/n:  ').lower()
        if cont in 'sn':
            break
        print('ERRO! digite apenas s ou n')
    if cont in ('n','nao','não'):
        break
print('-='*40)
print(todos)
print('-='*40)
print(f'Ao todo temos {len(todos)} pessoas cadastradas')
media= soma/len(todos)
print(f'A media de idade é {media:.2f} anos')
print('As mulheres cadastradas foram: ', end='')
for p in todos:
    if p['sexo'] in 'f':
        print(f'{p['nome']}, ',end='')
print()
print('Lista das pessoas que a idade está acima da média: ', end='')
for p in todos:
    if p['idade'] > media:
        print(f'{p['nome']}, ', end='')