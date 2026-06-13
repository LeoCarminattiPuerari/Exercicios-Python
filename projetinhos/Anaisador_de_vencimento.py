dia = int(input('Qual o dia de hoje: '))
mes = int(input('Que mês estamos: '))
ano = int(input('Que ano estamos: '))

dia_vencimento = int(input('dia do vencimento do produto '))
mes_vencimento = int(input('mes do vencimento do produto '))
ano_vencimento = int(input('ano do vencimento do produto '))

if ano > ano_vencimento:
    print(f' Estamos no dia {dia}/{mes}/{ano} \n E o produto vence dia {dia_vencimento}/{mes_vencimento}/{ano_vencimento} \n Então está VENCIDO')
elif ano < ano_vencimento:
    print(f' Estamos no dia {dia}/{mes}/{ano} \n E o produto vence dia {dia_vencimento}/{mes_vencimento}/{ano_vencimento} \n Então NÃO está vencido')
else:
    if mes > mes_vencimento:
        print(f' Estamos no dia {dia}/{mes}/{ano} \n E o produto vence dia {dia_vencimento}/{mes_vencimento}/{ano_vencimento} \n Então está VENCIDO')
    elif mes < mes_vencimento:
        print(f' Estamos no dia {dia}/{mes}/{ano} \n E o produto vence dia {dia_vencimento}/{mes_vencimento}/{ano_vencimento} \n Então NÃO está vencido')
    else: 
        if dia >= dia_vencimento:
            print(f' Estamos no dia {dia}/{mes}/{ano} \n E o produto vence dia {dia_vencimento}/{mes_vencimento}/{ano_vencimento} \n Então está VENCIDO')
        else:
           print(f' Estamos no dia {dia}/{mes}/{ano} \n E o produto vence dia {dia_vencimento}/{mes_vencimento}/{ano_vencimento} \n Então NÃO está vencido')