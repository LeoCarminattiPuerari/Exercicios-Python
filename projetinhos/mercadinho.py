produtos= {
    "arroz":5.0,
    "feijao":7.0,
    "macarrao":5.5,
    "açucar":2.0,
    "oleo":11.0,
    "cafe":8.0,
    "leite":7.5,
    "pao":0.5,
    "ovos":12.0,
    "frango":18.0
}

compras= []
dinheiro = 150.0

print('------------------------------------------------------')
print('Bem vindo ao mercado, oque deseja comprar?')
print(f'Você tem {dinheiro} reais')
print('------------------------------------------------------')

for nome, preco in produtos.items():
    print(f"{nome}: R${preco:.2f}".title())

print('------------------------------------------------------')

compra= input('Digite o que quer comprar:  ').lower()
if compra in produtos:
    compras.append(compra)
else:
    print('Não temos este produto')

confirmacao = input('Quer algo a mais? s/n ').lower()
while confirmacao == 's':
    compra = input('Digite o que quer comprar: ')
    if compra in produtos:
        compras.append(compra)
    else:
        print('Não temos este produto')

    confirmacao = input('Quer algo a mais? s/n ').lower()
    
print('Suas compras foram:')
total=0
for item in compras:
    preco=produtos[item]
    print(f'{item.title()}: R${preco:.2f}')
    total += preco

restante = dinheiro - total
if restante < 0:
    print(f'Total da compra: R${total:.2f}')
    print('Você não tem dinheiro pra isso')
else:
    print('------------------------------------------------------')
    print(f'Total da compra: R${total:.2f}')
    print(f'Dinheiro restante: R${restante:.2f}')