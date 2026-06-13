lista=[]    
while True:
    num=int(input('Digite um número:  '))
    lista.append(num)
    cont= input('Você quer continuar? s/n:  ').lower().strip()
    if cont in ('n','nao','não'):
        break
lista.sort(reverse=True)
print(f'Foram digitados {len(lista)} números')
print(f'Lista em ordem decrescente: {lista}')
if 5 in lista:
    print(f'O valor 5 está na lista')
else:
    print(f'O valor 5 não está na lista')