palavras = ('casa', 'vento', 'livro', 'praia', 'gato', 'nuvem', 'fogo', 'tigre', 'campo', 'sonho', 'piano', 'flor')
for p in palavras:
    print(f'\nNa palavra ({p}) temos: ',end='')
    for letra in p:
        if letra in 'aeiou':
            print(letra,end=' ')
        