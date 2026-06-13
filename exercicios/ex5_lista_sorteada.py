import random
lista=[]
for i in range(4):
    aluno= str(input('Digite o nome do aluno: '))
    lista.append(aluno)
random.shuffle(lista)
print(lista)