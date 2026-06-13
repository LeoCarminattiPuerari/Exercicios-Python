casa = float(input('Digite o valor da casa:  '))
salario = float(input('Quanto você ganha:  '))
parcela = float(input('Em quantos anos você vai pagar?  '))
prestacao = casa/(12*parcela)
if prestacao > (salario * 0.3):
    print('Empréstimo negado! você não consegue pagar')
else:
    print(f'Empréstimo aceito! a parcela será de {prestacao:.2f} reais por mês')
