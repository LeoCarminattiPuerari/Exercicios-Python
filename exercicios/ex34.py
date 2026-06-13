num= int(input('Digite o primeiro termo da PA:  '))
razao= int(input('Digite a razão da PA:  '))

for i in range(0,11):
    pa=num+(razao * i)
    print(pa)