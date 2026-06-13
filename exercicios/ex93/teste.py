import moeda

p= float(input('Digite o preço: R$'))
print(f'A metade de {moeda.moeda(p)} é {moeda.metade(p, True)}')
print(f'O dobro de {moeda.moeda(p)} é {moeda.dobro(p, True)}')
print(f'{moeda.moeda(p)} + 10% é {moeda.aumentar(p, 10, True)}')
print(f'{moeda.moeda(p)} - 10% é {moeda.diminuir(p, 10, True)}')