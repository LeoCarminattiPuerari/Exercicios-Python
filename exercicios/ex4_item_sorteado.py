import random
alunos=[]
for i in range(4):
    aluno= str(input('Digite o nome do aluno: '))
    alunos.append(aluno)
print(f'O nome do aluno escolhido é {random.choice(alunos)}')