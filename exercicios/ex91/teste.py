import moeda
p= float(input('Digite o preço: R$'))
print(f'A metade de R${p} é {moeda.metade(p)}')
print(f'O dobro de R${p} é {moeda.dobro(p)}')
po= int(input('Digite quantos porcento quer aumentar/diminuir: '))
print(f'R${p} + {po}% é {moeda.aumentar(p, po)}')
print(f'R${p} - {po}% é {moeda.diminuir(p, po)}')