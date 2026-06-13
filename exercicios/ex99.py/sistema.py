from lib.interface import cabeçalho,menu

while True:
    resposta= menu(['Cadastrar Usuário', 'Listar Pessoas','Sair do Menu'])
    if resposta==1:
        print('Opção 1')
    elif resposta==2:
        print('Opção 2')
    elif resposta==3:
        print('Saindo do sistema...Até logo!')
        break
    else:
        print('ERRO! Digite uma opção válida!')