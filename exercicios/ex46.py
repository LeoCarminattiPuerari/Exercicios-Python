print('     SEQUÊNCIA DE FIBONACCI')
print('================================')
termo=int(input('Quantos termos você quer fazer?  '))
t1=0
t2=1
print(f'{t1} -> {t2} -> ',end='')
c=3
while c<= termo:
    c+=1
    t3=t1+t2
    print(f'{t3} -> ',end='')
    t1=t2
    t2=t3
print('FIM')