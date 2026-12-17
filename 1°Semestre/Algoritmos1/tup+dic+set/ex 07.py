def passDif(voos):
    listaPass = []
    for voo in voos:
        for p in voo:
            if p[1] not in listaPass:
                listaPass.append(p[1])
    set_pass = set(listaPass)
    return set_pass

def maisDeUm(voos):
    passageiros = passDif(voos)
    listaPass = []
    for p in passageiros:
        cont = 0
        for v in voos:
            for pa in v:
                if pa[1] == p:
                    cont += 1
        if cont > 1:
            listaPass.append(p)
    return listaPass

def viajouEm3(voos):
    lista1 = []
    for p in voos[0]:
        lista1.append(p[1])
    lista2 = []
    for p in voos[1]:
        lista2.append(p[1])
    lista3 = []
    for p in voos[2]:
        lista3.append(p[1])
    set1 = set(lista1)
    set2 = set(lista2)
    set3 = set(lista3)
    resultado = set1 & set2 & set3
    return resultado

def apenasUm(voos):
    passageiros = passDif(voos)
    listaPass = []
    for p in passageiros:
        cont = 0
        for v in voos:
            for pa in v:
                if pa[1] == p:
                    cont += 1
        if cont == 1:
            listaPass.append(p)
    return listaPass

def criaDic(voos):
    listaPass = []
    for voo in voos:
        for p in voo:
            if p[0] not in listaPass:
                listaPass.append(p[0])
    set_pass = set(listaPass)
    dic = {}
    for p in set_pass:
        cont = 0
        for v in voos:
            for pa in v:
                if pa[0] == p:
                    cont += 1
        dic[p] = cont
    return dic

def maisViaj(voos):
    dic = criaDic(voos)
    maior = 0
    passageiro = ''
    for cpf, v in dic.items():
        if maior < v:
            maior = v
            passageiro = cpf
    for voo in voos:
        for p in voo:
            if p[0] == passageiro:
                nome = p[1]
    return maior, nome
voo1 = [
 ('111', 'Ana'),
 ('222', 'Carlos'),
 ('333', 'Mariana'),
 ('444', 'Pedro')
]
voo2 = [
 ('222', 'Carlos'),
 ('333', 'Mariana'),
 ('555', 'Lucas'),
 ('666', 'Fernanda')
]
voo3 = [
 ('111', 'Ana'),
 ('333', 'Mariana'),
 ('777', 'Patricia'),
 ('888', 'Roberto')
]
voos = [voo1, voo2, voo3]
    
print(f'Total de passageiros que viajaram esse semana: {len(passDif(voos))}')
print(f'Os passageiros que viajaram mais de uma vez essa semana foram: {maisDeUm(voos)}')
print(f'Os passageiros que viajaram nos três voos foram: {viajouEm3(voos)}')
print(f'Os passageiros que viajaram apenas uma vez foram: {apenasUm(voos)}')
print(f'O dicionário com o CPF e o número de viagens dos passageiros é: {criaDic(voos)}')
total_maior, nome_maior = maisViaj(voos)
print(f'O passageiro que mais viajou foi o/a {nome_maior} de forma que ele/ela fez {total_maior} viagens')
