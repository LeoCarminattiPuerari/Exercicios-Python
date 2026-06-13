produtos=[]
mil=p=menor=t=0
barato=''
while True:
    nome=input('Digite o nome do produto: ')
    t+=1
    produtos.append(nome)
    preco=float(input('Digite o preço do produto: '))
    if preco >=1000:
        mil+=1
    p+=preco
    if t==1 or preco<menor:
        menor=preco
        barato=nome
    perg=input('Você quer adcionar mais produtos? s/n:  ').lower().strip()
    if perg in ('n','nao','não'):
        break
print('-'*40)
print(f'Seus produtos: {produtos}\nTotal da compra: R${p:.2f}\nQuantos produtos que custam mais de R$1000: {mil}\nO produto mais barato é o(a) {barato} e custa R${menor:.2f}')