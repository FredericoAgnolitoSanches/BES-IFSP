
#lista telefônica
'''
def procura_nome(agenda, nome):
    achou = False
    if len(agenda) != 0:
        for c in agenda:
            if c[0] == nome:
                achou = True
                
    return achou

def acha_contato(agenda, nome):
    achou = False
    if len(agenda) != 0:
        for c in agenda:
            if c[0] == nome:
                achou = True
                contato = c
    return contato
def acha_telefone(agenda, contato, tel):
    encontrou = False
    cont = ind_tel = 0
    if len(contato) != 0:
        for t in contato[1]:
            if t == tel:
                encontrou = True
                ind_tel = cont
            cont += 1
    return encontrou , ind_tel

def incluir_nom_tel(agenda, nome):
    contato = []
    if not procura_nome(agenda, nome):
        contato.append(nome)
        telefones = []
        tel = input('Digite o número a ser adicionado a esse contato: ')
        if tel == '':
            print('O contato não irá possuir telefones, logo será excluido')
        while tel != '':
            if tel not in telefones:
                telefones.append(tel)
            else:
                print('Esse telefone já existe!')
            tel = input('Digite o número a ser adicionado a esse contato: ')
        contato.append(telefones)
        agenda.append(contato)

    else:
        print('Esse contato já existe')
        
    return agenda
#------------------------------------------------------------------

def altera_tel(agenda, nome):
    if procura_nome(agenda, nome):
        contato_des = acha_contato(agenda, nome)
        print(contato_des)
        tel = input('Digite o telefone a ser alterado: ')
        
        encontrou_res, telefone_res = acha_telefone(agenda, contato_des , tel)
        if encontrou_res:
            tel = input('Digite o telefone que deseja colocar: ')
            perg = input('Deseja mesmo alterar esse telefone?[S/N]: ')
            if perg.lower() != 'n':
                contato_des[1][telefone_res] = tel
            else:
                print('Alteração cancelada!')
        else:
            print('Telefone inexistente!')
    else:
        print('Contato inexistente!')
    return agenda

def exclui_tel(agenda, nome):
    if procura_nome(agenda, nome):
        contato_des = acha_contato(agenda, nome)
        print(contato_des)
        tel = input('Digite o telefone a ser excluído: ')
        encontrou_res, indtel_res = acha_telefone(agenda, contato_des, tel)
        if encontrou_res:
            perg = input('Deseja mesmo excluir esse telefone?[S/N]: ')
            if perg.lower() != 'n':
                del contato_des[1][indtel_res]
                if contato_des[1] == []:
                    del contato_des
            else:
                print('Exclusão cancelada!')
        else:
            print('Telefone inexistente')
    else:
        print('Contato inexistente!')

    return agenda

def consulta_contato(agenda, nome):
    if procura_nome(agenda, nome):
        contato_des = acha_contato(agenda, nome)
        print(f'Nome: {contato_des[0]}')
        print('Telefones: ', end='')
        for tel in contato_des[1]:
            print(tel, end=' ')

    return agenda

def exibe_agenda(agenda):
    if len(agenda) != 0:
        for c in agenda:
            print(f'Nome: {c[0]}')
            print('Telefones: ', end='')
            for tel in c[1]:
                print(tel, end=' ')
            print()    
    else:
        print('A agenda está vazia!')
    return agenda

#Pograma principal
agenda = []
opc = 1
while opc != 6 and 1 <= opc < 6:
    print('opcoes: 1, 2, 3, 4 ,5 ,6')
    opc = int(input('Digte a opc desejada: '))
    if opc == 1:
        nome = input('Digite o nome do contato a ser adicionado: ')
        resultado_add = incluir_nom_tel(agenda, nome)
        print(agenda)

    elif opc == 2:
        nome = input('Digite o nome do contato a ser alterado: ')
        resultado_alt = altera_tel(agenda, nome)
        print(agenda)

    elif opc == 3:
        nome = input('Digite o nome do contato à excluir um telefone: ')
        resultado_exc = exclui_tel(agenda, nome)
        print(agenda)

    elif opc == 4:
        nome = input('Digite o nome do contato que deseja consultar: ')
        consulta_contato(agenda, nome)

    elif opc == 5:
        exibe_agenda(agenda)

    elif opc == 6:
        print('FIM')
'''

#Matrizes
'''
def montar_matriz(m, n, matriz):
    for i in range(m):
        linha = []
        for j in range(n):
            x = int(input(f'Digite um valor para a posição [{i}][{j}]: '))
            linha.append(x)
        matriz.append(linha)
    return matriz

def printar_matriz(m, n, matriz):
    for i in range(m):
        for j in range(n):
            print(matriz[i][j], end=' ')
        print()
    return matriz

def traco_matriz(m, n, matriz):
    soma_diag = 0
    for i in range(m):
        for j in range(n):
            if i == j:
                soma_diag += matriz[i][j]

    return soma_diag

def criar_identidade(m, n, matriz):
    for i in range(m):
        linha = []
        for j in range(n):
            if i == j:
                linha.append(1)
            else:
                linha.append(0)
        matriz.append(linha)

    return matriz

def somar_matrizes(m, n, matriz_1, matriz_2, matriz_soma):
    for i in range(m):
        linha = []
        for j in range(n):
            x = matriz_1[i][j] + matriz_2[i][j]
            linha.append(x)
        matriz_soma.append(linha)
    return matriz_soma

def montar_transposta(m, n, matriz, matriz_transposta):
    for i in range(n):
        linha = []
        for j in range(m):
            x = matriz[j][i]
            print(matriz[j][i], end=' ')
            linha.append(x)
        print()
        matriz_transposta.append(linha)
    return matriz_transposta

def verif_simetrica(m, n, matriz, matriz_transposta):
    simetrica = False
    if matriz_transposta == matriz:
        simetrica = True
    return simetrica

def subtrair_matrizes(m, n, matriz_1, matriz_2, matriz_subt):
    for i in range(m):
        linha = []
        for j in range(n):
            x = matriz_1[i][j] - matriz_2[i][j]
            linha.append(x)
        matriz_subt.append(linha)
    return matriz_subt
'''
#EXERCÍCIO 01
'''
matriz = []
m = int(input('Digite o número de linhas da matriz: '))
n = int(input('Digite o número de colunas dessa matriz: '))
matriz = montar_matriz(m, n, matriz)
printar_matriz(m, n ,matriz)
'''

#EXERCÍCIO 02
'''
matriz = []
m = int(input('Digite o número de linhas da matriz: '))
n = int(input('Digite o número de colunas dessa matriz: '))
while m != n:
    print('Digite o mesmo valor para ambos pois estamos criando uma matriz quadrada!')
    m = int(input('Digite o número de linhas da matriz: '))
    n = int(input('Digite o número de colunas dessa matriz: '))
matriz = montar_matriz(m, n, matriz)
traco = traco_matriz(m, n, matriz)
printar_matriz(m, n ,matriz)
print(f'O traço dessa matriz é {traco}')
'''

#EXERCÍCIO 03
'''
matriz = []
matriz_identidade = []
m = int(input('Digite o número de linhas da matriz: '))
n = int(input('Digite o número de colunas dessa matriz: '))
while m != n:
    print('Digite o mesmo valor para ambos pois estamos criando uma matriz quadrada!')
    m = int(input('Digite o número de linhas da matriz: '))
    n = int(input('Digite o número de colunas dessa matriz: '))
matriz = montar_matriz(m, n, matriz)
printar_matriz(m, n, matriz)
print()
matriz_identidade = criar_identidade(m, n, matriz_identidade)
printar_matriz(m, n, matriz_identidade)
'''

#EXERCÍCIO 04
'''
matriz_A = []
matriz_B = []
matriz_soma = []
m = int(input('Digite o número de linhas da matriz: '))
n = int(input('Digite o número de colunas dessa matriz: '))
print('MATRIZ A')
matriz_A = montar_matriz(m, n, matriz_A)
printar_matriz(m, n, matriz_A)
print()
print('MATRIZ B')
matriz_B = montar_matriz(m, n, matriz_B)
printar_matriz(m, n, matriz_B)
print()
print('MATRIZ SOMA')
matriz_soma = somar_matrizes(m, n, matriz_A, matriz_B, matriz_soma)
printar_matriz(m, n, matriz_soma)
'''

#EXERCÍCIO 05
'''
matriz = []
matriz_transposta = []
m = int(input('Digite o número de linhas da matriz: '))
n = int(input('Digite o número de colunas dessa matriz: '))
matriz = montar_matriz(m, n, matriz)
printar_matriz(m, n, matriz)
print()
matriz_transposta = montar_transposta(m, n, matriz, matriz_transposta)
'''

#EXERCÍCIO 06
'''
matriz = []
matriz_transposta = []
m = int(input('Digite o número de linhas da matriz: '))
n = int(input('Digite o número de colunas dessa matriz: '))
while m != n:
    print('Digite o mesmo valor para ambos pois estamos criando uma matriz quadrada!')
    m = int(input('Digite o número de linhas da matriz: '))
    n = int(input('Digite o número de colunas dessa matriz: '))
matriz = montar_matriz(m, n, matriz)
printar_matriz(m, n, matriz)
print()
matriz_transposta = montar_transposta(m, n, matriz, matriz_transposta)
if verif_simetrica(m, n, matriz, matriz_transposta):
    print('Essa matriz é simétrica')
else:
    print('Essa matriz não é simétrica')
'''

#EXERCÍCIO 07
'''
matriz_A = []
matriz_B = []
matriz_subt = []
m = int(input('Digite o número de linhas da matriz: '))
n = int(input('Digite o número de colunas dessa matriz: '))
print('MATRIZ A')
matriz_A = montar_matriz(m, n, matriz_A)
printar_matriz(m, n, matriz_A)
print()
print('MATRIZ B')
matriz_B = montar_matriz(m, n, matriz_B)
printar_matriz(m, n, matriz_B)
print()
print('MATRIZ SUBT')
matriz_subt = subtrair_matrizes(m, n, matriz_A, matriz_B, matriz_subt)
printar_matriz(m, n, matriz_subt)
'''

#EXERCÍCIO 08
'''
def exibir_idade(alunos, nome):
    achou = False
    idade = 0
    if len(alunos) != 0:
        for a in alunos:
            if a[0] == nome:
                achou = True
                idade = a[1]
    return idade, achou

def indice_aluno(alunos, nome):
    achou = False
    ind_aluno = 0
    if len(alunos) != 0:
        for a in range(len(alunos)):
            if alunos[a][0] == nome:
                achou = True
                ind_aluno = a
    return ind_aluno, achou

def altera_idade(alunos, nome):
    achou, ind_aluno = indice_aluno(alunos, nome)
    if achou:
        print(f'Nome: {alunos[ind_aluno][0]}')
        print(f'Idade:{alunos[ind_aluno][1]}')
        idade = int(input('Digite a idade nova a ser aplicada: '))
        conf = input('Confirma a alteração?[S/N]: ')
        if conf.lower() != 'n':
            alunos[ind_aluno][1] = idade
        else:
            print('Alteração cancelada')
    else:
        print('Esse aluno não existe!')

    return alunos

def remove_aluno(alunos, nome):
    achou, ind_aluno = indice_aluno(alunos, nome)
    if achou:
        print(f'Nome: {alunos[ind_aluno][0]}')
        print(f'Idade: {alunos[ind_aluno][1]}')
        conf = input('COnfirma a exclusão desse aluno(a)?[S/N]: ')
        if conf.lower() != 'n':
            del alunos[ind_aluno]
            if alunos == []:
                print('Não há mais alunos na lista!')
        else:
            print('Exclusão cancelada!')
    else:
        print('Aluno inexistente!')

    return alunos

def mostra_notas(alunos, notas, nome):
    achou, ind_aluno = indice_aluno(alunos, nome)
    if achou:
        for p in notas[ind_aluno]:
            print(f'--> Disciplina: {p[0]}')
            print(f'--> Prova: {p[1]}')
            print(f'--> Nota: {p[2]}')
            print()
    else:
        print('Aluno inexistente!')
    return notas

def achou_disc_prv(alunos, notas, nome, disciplina, prova):
    achou, ind_aluno = indice_aluno(alunos, nome)
    ind_prova = 0
    achou_disc_prv = False
    if achou:
        for p in range(len(notas[ind_aluno])):
            if notas[ind_aluno][p][0] == disciplina and notas[ind_aluno][p][1] == prova:
                achou_disc_prv = True
                ind_prova = p
    return achou_disc_prv, ind_prova
        

def altera_nota(alunos, notas, nome, disciplina, prova):
    achou, ind_aluno = indice_aluno(alunos, nome)
    if achou:
        achou_prv , ind_prova = achou_disc_prv(alunos, notas, nome, disciplina, prova)
        print(f'--> Disciplina: {notas[ind_aluno][ind_prova][0]}')
        print(f'--> Prova: {notas[ind_aluno][ind_prova][1]}')
        print(f'--> Nota: {notas[ind_aluno][ind_prova][2]}')
        print()
        nova_nota = float(input('Digite a nova nota a ser adicionada a essa disciplina/prova: '))
        conf = input('Confirma a alteração?[S/N]: ')
        if conf.lower() != 'n':
            notas[ind_aluno][ind_prova][2] = nova_nota
        else:
            print('Alteração cancelada!')
    else:
        print('Aluno inexistente')
    return notas

alunos=[ ['João Pedro Souza', 18], ['Isabela Moraes', 17], ['Daniel Silva', 19] ]
notas = [
[ ['MAT', 'P1', 5.8], ['ALG', 'P1', 7.4], ['WEB', 'P1', 8.9], ['ALG', 'P2', 9.6] ],
[ ['ALG', 'P1', 9.2], ['WEB', 'P1', 6.7], ['WEB', 'P2', 9.3] ], 
[ ['MAT', 'P1', 5.8], ['ALG', 'P1', 9.6], ['MAT', 'P2', 8.1], ['MAT', 'P3', 8.1] ]
 ]
opc = 1
while 1 <= opc < 9:
    opc = int(input('DIgite uma das opc acima: '))
    if opc == 2:
        nome = input('Digite o nome do aluno que deseja acessar a idade: ')
        res_idade, res_achou = exibir_idade(alunos, nome)
        if res_achou:
            print(f'A idade desse aluno e {res_idade} anos')
        else:
            print('Esse aluno não existe')

    elif opc == 3:
        nome = input('Digite o nome do aluno que deseja alterar a idade: ')
        alteracao = altera_idade(alunos, nome)
        print(alunos)


    elif opc == 4:
        nome = input('Digite o nome do aluno que deseja excluir da lista: ')
        exclusao = remove_aluno(alunos, nome)
        print(alunos)

    elif opc == 6:
        nome = input('Digite o nome do aluno que deseja consultar as notas: ')
        consulta_notas = mostra_notas(alunos, notas, nome)
        
    elif opc == 7:
        nome = input('Digite o nome do aluno que deseja alterar a nota: ')
        disciplina = input('Digite a disciplina que deseja alterar a nota: ')
        prova = input('Digite qual foi a prova dessa disciplina que deseja alterar a nota: ')
        altera_nota(alunos, notas, nome, disciplina, prova)
        print(notas)
'''

#FUNÇÃO RECURSIVA
#1
'''
def fatorial(num):
    if num == 1 or num == 0:
        return 1
    else:
        return num * fatorial(num - 1)

num = 5
print(fatorial(num))
'''

#2
'''
def potencia(base, expoente):
    if expoente == 0:
        return 1
    else:
        return base * potencia(base, expoente - 1)

print(potencia(2 , 4))
'''

#3
'''
def divisao(num, den):
    if num < den:
        return 0
    else:
        return 1 + divisao(num - den, den)

print(divisao(8, 4))
'''

#4
'''
def resto_div(num, den):
    if num < den:
        return num
    else:
        return resto_div(num - den, den)

print(resto_div(24, 5))
'''      

#5
'''
def lenn(string):
    if string == '':
        return 0
    else:
        return 1 + lenn(string[1:])
print(lenn('carlos'))
'''

#6
'''
def print_vert(string):
    if string == '':
        return ''
    else:
        print(string[0])
        return print_vert(string[1:])

resultado = print_vert('Carlitos')
'''

#7
'''
def invert_num(num):
    if num == 0:
        return 0
    else:
        print(num % 10)
        return invert_num(num // 10)

resultado = invert_num(824)
'''    

#8
'''
def print_num(num):
    if num // 10 == 0:
        print(num)
    else:
        print_num(num // 10)
        print(num % 10)
        

resultado = print_num(189)
'''

#9
'''
def maior(lista):
    if len(lista) == 0:
        return None
    if len(lista) == 1:
        return lista[0]
    m = maior(lista[1:])
    if lista[0] > m:
        return lista[0]
    return m

numeros = [2, 1, 13, 5]
print(maior(numeros))
'''

#10
'''
def cont_ele(lista, elemento):
    if len(lista) == 0:
        return 0
    else:
        if lista[0] == elemento:
            return 1 + cont_ele(lista[1:], elemento)
        else:
            return cont_ele(lista[1:], elemento)

print(cont_ele([3,4,3,3,3,1,2,41], 3))
'''

#11
'''
def elim_par(lista):
    if len(lista) == 0:
        return lista
    else:
        if lista[0] % 2 == 0:
            return elim_par(lista[1:])
        else:
            return [lista[0]] + elim_par(lista[1:])

print(elim_par([2,1,6,4,3,5,12]))
'''

#12
'''
def prod(lista):
    if len(lista) == 0:
        return 0
    elif len(lista) == 1:
        return lista[0]
    else:
        return lista[0] * prod(lista[1:])

print(prod([]))
'''

#13
'''
def cont_letra(string, letra):
    if string == '':
        return 0
    else:
        if string[0].lower() == letra.lower():
            return 1 + cont_letra(string[1:], letra)
        else:
            return cont_letra(string[1:], letra)

print(cont_letra('a', 'a'))
'''    

#14
'''
def del_letra(string, letra):
    if string == '':
        return ''
    else:
        if string[0].lower() == letra.lower():
            return del_letra(string[1:], letra)
        else:
            print(string[0], end='')
            return del_letra(string[1:], letra)

print(del_letra('Maria', 'a'))
'''

#15
'''
def del_first(string, letra):
    if string == '':
        return ''
    else:
        if string[0].lower() == letra.lower():
            return string[1:]
        else:
            print(string[0], end='')
            return del_first(string[1:], letra)


print(del_first('Maria', 'a'))
'''

#16
'''
def invert_str(string):
    if string == '':
        return ''
    else:
        return string[len(string) - 1] + invert_str(string[:len(string) - 1])

print(invert_str('Maria'))
'''

#17
'''
def palin(string):
    if ' ' in string:
        string = string.replace(' ','')

    t = len(string)
    if t == 1 or t == 0:
        return True
    elif string[0] != string[t - 1]:
        return False
    else:
        return palin(string[1:t - 1])

print(palin('ova'))
'''

#18
'''
def del_last(string, letra):
    if string == '':
        return ''
    else:
        if string[-1] == letra:
            return string[:len(string) - 1]
        else:
            return del_last(string[:len(string) - 1], letra) + string[len(string) - 1:len(string)]

print(del_last('Maria', 'a'))
'''























    



