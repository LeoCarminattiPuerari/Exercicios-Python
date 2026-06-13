i=h=m=p=0
print('---------Sistema de Cadastro---------')
while True:
    idade= int(input('Digite a idade da pessoa:  '))
    p+=1
    if idade >= 18:
        i+=1
    sexo= input('Digite o sexo da pessoa M/F:  ').lower().strip()
    if sexo in ('m','masculino','homem'):
        h+=1
    if sexo in('f','feminino','mulher') and idade<20:
        m+=1
    cont= input('Quer cadastrar mais alguém? s/n:  ').lower().strip()
    if cont in ('n','nao','não'):
        break
    print('-'*40)
print(f'\033[33m Foram cadastradas:\n {p} Pessoas\n {i} Pessoas com mais de 18 anos\n {h} Homens\n {m} Mulheres com menos de 20 anos\033[m')