

def total(py, sql, redes):
    resultado = (py | sql | redes)
    return resultado
def partEm3(py, sql, redes):
    resultado = py & sql & redes
    return ordCrescente(resultado)

def pyNsql(py, sql):
    resultado = py - sql
    return ordCrescente(resultado)

def apenas1(py, sql, redes):
    set_dic = set(total(py, sql, redes))
    lista = []
    cont = 0
    for a in set_dic:
        cont = 0
        if a in py:
            cont += 1
        if a in sql:
            cont += 1
        if a in redes:
            cont += 1
        if cont == 1:
            lista.append(a)
    return ordCrescente(lista)

def ordCrescente(funcao_res):
    lista = list(funcao_res)
    ind_del = 0
    lista_ord = []
    while lista:
        temp = lista[0]
        ind_del = 0
        for c in range(len(lista)):
            if temp >= lista[c]:
                ind_del = c
                temp = lista[ind_del]
        lista_ord.append(temp)
        del lista[ind_del]
    return lista_ord
    
    
evento_python = [101, 105, 110, 115, 120, 125, 130]
evento_sql = [105, 110, 120, 135, 140, 145]
evento_redes = [101, 110, 125, 140, 150] 

py = set(evento_python)
sql = set(evento_sql)
redes = set(evento_redes)

print(f'O total de funcionários que participaram de pelo menos um evento foi: {len(total(py, sql, redes))}')
print(f'O número de funcionários que foram aos três eventos foi: {partEm3(py, sql, redes)}')
print(f'Os funcionários que participaram do evento de Python mas não no de SQL foram: {pyNsql(py, sql)}')
print(f'Os funcionários que participaram de exatamente um evento foram: {apenas1(py, sql, redes)}')

