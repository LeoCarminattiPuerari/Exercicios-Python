soma=0
for i in range(1,501,2):
    if i % 3 ==0:
        soma = i + soma
        print(i)
print(f'a soma de todos os números ficou {soma}')