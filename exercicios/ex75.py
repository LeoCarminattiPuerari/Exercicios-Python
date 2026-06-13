from datetime import datetime
dic={}
dic['nome']=input('Nome: ')
dic['ano']= int(input('Ano de nascimento: '))
dic['carteira']= int(input('CTPS (0 se não tem): '))
dic['idade']=datetime.now().year - dic['ano']


if dic['carteira']!=0:
    dic['contratação']= int(input('Ano de contratação: '))
    dic['salario']= float(input('Salário: '))
    dic['aposentadoria']=dic['idade']+(dic['contratação']+40) - datetime.now().year
print('-'*40)
for k, v in dic.items():
    print(f'- {k} = {v}')
print('-'*40)
