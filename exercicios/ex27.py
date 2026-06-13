print('BEM VINDO AO MERCADO!!!')
print('='*50)
preço =float(input('Qual o valor do produto que deseja comprar?  '))
metodo=  int(input('Qual será seu método de pagamento?\n[1] À vista dinheiro ou cheque (10% de desconto)\n[2] À vista no cartão (5% de desconto)\n[3] 2x no cartão\n[4] 3x ou mais no cartão (20% de juros)\n: '))
if metodo == 1:
    pagamento= preço - (preço * 0.1)
    print(f'Você deverá pagar {pagamento:.2f} reais')
elif metodo == 2:
    pagamento= preço - (preço * 0.05)
    print(f'Você deverá pagar {pagamento:.2f} reais')
elif metodo == 3:
    parcela = preço / 2
    print(f'Você deverá pagar {preço:.2f} reais no total,\n{parcela} reais ao longo de 2 meses')
elif metodo == 4:
    parcela=int(input('Quantas parcelas? '))
    pagamento1 = preço + (preço * 0.2)
    pagamento2 = (preço + (preço * 0.2)) / parcela
    print(f'Você deverá pagar {pagamento1:.2f} reais no total,\n{pagamento2:.2f} reais ao longo de {parcela} meses')