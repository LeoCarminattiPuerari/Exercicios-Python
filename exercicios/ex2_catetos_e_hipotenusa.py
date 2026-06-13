import math

ca= float(input('Digite o comprimento do cateto adjacente:  '))
co= float(input('Digite o comprimento do cateto oposto:  '))
hip= math.hypot(co,ca)

print(f'A hipotenusa mede: {hip:.2f} ')