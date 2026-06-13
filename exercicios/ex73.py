aluno={}
aluno['nome']= input('Nome: ')
aluno['media']=float(input(f'Média do aluno {aluno["nome"]}: '))
if aluno['media']>=7:
    aluno['Resultado']='Aprovado'
elif 6<= aluno['media'] >7:
    aluno['Resultado']='Recuperação'
else:
    aluno['Resultado']='Reprovado'
for k, v in aluno.items():
    print(f'- {k}: {v}')
