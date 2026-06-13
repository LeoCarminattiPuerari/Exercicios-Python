def notas(*n, sit=False):
    dic={}
    dic['total']=str(len(n)) + ' notas'
    dic['maior']=max(n)
    dic['menor']=min(n)
    dic['media']=sum(n)/len(n)
    if sit:
        if dic['media'] >=7:
            dic['situacao'] = 'BOA'
        elif dic['media'] >=5:
            dic['situacao'] = 'ACEITÁVEL'
        elif dic['media'] >=3:
            dic['situacao'] = 'RUIM'
        else:
            dic['situacao'] = 'PÉSSIMA'

    return dic

resp= notas(1,5,100,1,sit=True)
print(resp)