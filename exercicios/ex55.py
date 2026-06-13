
times = ('Palmeiras','Flamengo','Botafogo','Fortaleza','Internacional','São Paulo','Bahia','Cruzeiro','Athletico-PR','Atlético-MG''Bragantino','Vasco','Juventude','Grêmio','Criciúma','Vitória','Corinthians','Fluminense','Cuiabá','Atlético-GO')
print(f'Os 5 primeiros times: {times[:5]}')
print(f'Os 4 últimos times: {times[-4:]}')
print(f'Os times em ordem alfabética: {sorted(times)}')
print(f'Cruzeiro está em {times.index('Cruzeiro')+1} lugar')