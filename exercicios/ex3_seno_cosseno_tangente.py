import math

angulo= float(input('Digite o valor do ângulo:  '))
seno= math.sin(math.radians(angulo))
cosseno= math.cos(math.radians(angulo))
tangente= math.tan(math.radians(angulo))
print(f'O ângulo é {angulo}\nSeu seno é {seno:.2f}\nSeu cosseno é {cosseno:.2f}\nSua tangente é {tangente:.2f}')