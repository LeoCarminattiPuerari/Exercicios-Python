lista=[]
while True:
    nome=input('Digite o nome do aluno:  ')
    nota1=float(input('Digite a primeira nota do aluno:  '))
    nota2=float(input('Digite a segunda nota do aluno:  '))
    media= (nota1+nota2)/2
    lista.append([nome,[nota1,nota2],media])
    cont = input('Quer continuar? s/n:  ').lower().strip()
    if cont in ('n','nao','não'):
        break
print('-'*40)
print(f'{'NO.':<4}{'NOME':<10}{'MEDIA':>8}')
for i,a in enumerate(lista):
    print(f'{i:<4}{a[0]:<10}{a[2]:>8}')
print('-'*40)
while True:
    opc=int(input('Mostrar notas de qual aluno? (999 interrompe): '))
    if  opc==999:
        print('Finalizando...')
        break
    if opc <= len(lista)-1:
        print(f'Notas de {lista[opc][0]} são {lista[opc][1]}')
