maior=0
menor=0
for i in range(1,7):
    peso=float(input(f'Qual o peso da {i}° pessoa: '))
    if i == 1:
        maior=peso
        menor=peso
    else:
        if peso>maior:
            maior=peso
        if peso<menor:
            menor= peso

print(f'maior={maior}')
print(f'menor={menor}')