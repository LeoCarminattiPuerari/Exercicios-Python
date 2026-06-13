conta=input('Digite uma expressão aleatória que tenha parênteses:  ')
pilha=[]
for simb in conta:
    if simb =='(':
        pilha.append('(')
    elif simb == ')':
        if len(pilha) >0:
            pilha.pop()
        else:
            pilha.append(')')
            break
if len(pilha)==0:
    print('Expreessão válida')
else:
    print('Epressão Inválida')