def voto(n):
    idade=2026-n
    if idade<16:
        print('Voto NEGADO!')
    elif 16 <= idade <18 or idade>65:
        print('Voto OPCIONAL!')
    else:
        print('Voto OBRIGATÓRIO!')
ano=int(input('Digite o seu ano de nascimento:  '))
voto(ano)