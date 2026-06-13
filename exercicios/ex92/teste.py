import moeda

p= float(input('Digite o preço: R$'))
print(f'A metade de {moeda.moeda(p)} é {moeda.moeda(moeda.metade(p))}')
print(f'O dobro de {moeda.moeda(p)} é {moeda.moeda(moeda.dobro(p))}')
print(f'{moeda.moeda(p)} + 10% é {moeda.moeda(moeda.aumentar(p, 10))}')
print(f'{moeda.moeda(p)} - 10% é {moeda.moeda(moeda.diminuir(p, 10))}')