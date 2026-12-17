#EX 01
'''
linhas = colunas = 3
matriz = []
soma_total = soma_linha = 0
for i in range(linhas):
    linha = []
    soma_linha = 0
    for j in range(colunas):
        x = int(input(f'Digite um valor para a posição [{i}][{j}]: '))
        linha.append(x)
        soma_total += x
    for elemento in linha:
        soma_linha += elemento
    print(f'A soma da {i} linha é: {soma_linha}')
    matriz.append(linha)

for i in range(linhas):
    for j in range(colunas):
        print(matriz[i][j], end=' ')
    print()
print(f'A soma de todos os valores da matriz 3x3 é: {soma_total}')
'''

#EX 02
'''
m = int(input('Digite o número de linhas de uma matriz: '))
n = int(input('Digite o número de colunas dessa mesma matriz: '))
matriz = []

for i in range(m):
    linha = []
    for j in range(n):
        x = int(input(f'Digite um valor para a posição [{i}][{j}]: '))
        linha.append(x)
    matriz.append(linha)

for i in range(m):
    for j in range(n):
        print(matriz[i][j], end=' ')
    print()
'''

#EX 03
'''
m = int(input('Digite a ordem de uma matriz quadrada: '))
matriz = []
traco = 0

for i in range(m):
    linha = []
    for j in range(m):
        x = int(input(f'Digite um valor para a posição [{i}][{j}]: '))
        linha.append(x)
    matriz.append(linha)

print('A diagonal principal é dada por: ', end='')

for i in range(m):
    for j in range(m):
        if i == j:
            traco += matriz[i][j]
            print(matriz[i][j], end=' ')

print()
print(f'O valor do seu traço é {traco}')
'''

#EX 04
'''
m = int(input('Digite a ordem de uma matriz quadrada: '))
matriz = []

for i in range(m):
    linha = []
    for j in range(m):
        if i != j:
            linha.append(0)
        else:
            linha.append(1)
    matriz.append(linha)

for i in range(m):
    for j in range(m):
        print(matriz[i][j], end=' ')
    print()
'''    

#EX 05
'''
m = int(input('Digite o número de linhas de uma matriz: '))
n = int(input('Digite o número de colunas dessa mesma matriz: '))
matriz_A = []
matriz_B = []
matriz_soma = []
lista_matrizes = [matriz_A , matriz_B , matriz_soma]

#formacao da matriz A
for i in range(m):
    linha = []
    for j in range(n):
        x = int(input(f'Digite um valor para a posição [{i}][{j}] da matriz A: '))
        linha.append(x)
    matriz_A.append(linha)
    
#formacao da matriz B
for i in range(m):
    linha = []
    for j in range(n):
        x = int(input(f'Digite um valor para a posição [{i}][{j}] da matriz B: '))
        linha.append(x)
    matriz_B.append(linha)

#formacao da matriz soma A + B
for i in range(m):
    linha = []
    for j in range(n):
        x = matriz_A[i][j] + matriz_B[i][j]
        linha.append(x)
    matriz_soma.append(linha)

#printando de forma matricial

cont = 0
while cont < 3:
    for i in range(m):
        for j in range(n):
            print(lista_matrizes[cont][i][j], end=' ')
        print()
    print()
    cont += 1
'''

#EX 06
'''
m = int(input('Linha: '))
n = int(input('Coluna: '))
matriz = []
for i in range(m):
        linha = []
        for j in range(n):
            x = int(input(f'Digite o valor da posição [{i}][{j}]: '))
            linha.append(x)
        matriz.append(linha)


for i in range(n):
    for j in range(m):
        print(matriz[j][i], end=' ')
    print()
'''  

#EX 07
'''
def mtz_simetrica(ordem):
    matriz = []
    for i in range(ordem):
        linha = []
        for j in range(ordem):
            x = int(input(f'Digite o valor da posição [{i}][{j}]: '))
            linha.append(x)
        matriz.append(linha)

    matriz_transposta = []
    for i in range(ordem):
        linha = []
        for j in range(ordem):
            linha.append(matriz[j][i])
        matriz_transposta.append(linha)
    
    igual = False
    if matriz == matriz_transposta:
        igual = True

    return igual

m = int(input('Digite a ordem da matriz quadrada: '))
if mtz_simetrica(m):
    print('A matriz quadrada digitada é simétrica')
else:
    print('A matriz quadrada não é simétrica')
'''

#EX 08
'''
m = int(input('Linha: '))
n = int(input('Coluna: '))

matriz_A = []
for i in range(m):
    linha = []
    for j in range(n):
        x = int(input(f'Digite o valor da posição [{i}][{j}] na matriz A: '))
        linha.append(x)
    matriz_A.append(linha)

matriz_B = []
for i in range(m):
    linha = []
    for j in range(n):
        x = int(input(f'Digite o valor da posição [{i}][{j}] na matriz B: '))
        linha.append(x)
    matriz_B.append(linha)

matriz_subt = []
for i in range(m):
    linha = []
    for j in range(n):
        x = matriz_A[i][j] - matriz_B[i][j]
        linha.append(x)
    matriz_subt.append(linha)

for i in range(m):
    for j in range(n):
        print(matriz_A[i][j], end=' ')
    print()

print()

for i in range(m):
    for j in range(n):
        print(matriz_B[i][j], end=' ')
    print()

print()

for i in range(m):
    for j in range(n):
        print(matriz_subt[i][j], end=' ')
    print()

print()
'''

#EX 09 
def cria_matriz(linhas, colunas, matriz):
    for i in range(linhas):
        linha = []
        for j in range(colunas):
            x = int(input(f'Digite um valor para a posição [{i}][{j}]: '))
            linha.append(x)
        matriz.append(linha)

    return matriz    

def printa_matriz(linhas, colunas, matriz):
    for i in range(linhas):
        for j in range(colunas):
            print(matriz[i][j], end='')
        print()

def matriz_prod(linhas_A, colunas_A, colunas_B, matriz):
    for i in range(linhas_A):
        linha = []
        for j in range(colunas_B):
            for k in range(colunas_A):
                elemento = 0
                elemento += matriz_A[i][k] * matriz_B[k][j]
            linha.append(elemento)
        matriz_prod.append(linha)



matriz_A = []
matriz_B = []
matriz_prod = []

m = int(input('Linhas(matriz A): '))
n = int(input('Colunas(matriz A)/Linha(matriz B): '))
p = int(input('Coluna(matriz B): '))

if m == n:
    while m == n:
        m = int(input('Linhas(matriz A): '))
        n = int(input('Colunas(matriz A)/Linha(matriz B): '))
elif n == p:
    while n == p:
        n = int(input('Colunas(matriz A)/Linha(matriz B): '))
        p = int(input('Coluna(matriz B): '))


matriz_A = cria_matriz(m, n, matriz_A)
matriz_B = cria_matriz(n, p, matriz_B)
matriz_prod = cria_matriz(m, n, p, matriz_prod)

for i in range(m):
    linha = []
    for j in range(p):
        for k in range(n):
            elemento = 0
            elemento += matriz_A[i][k] * matriz_B[k][j]
        linha.append(elemento)
    matriz_prod.append(linha)
'''    



#EX 11
'''
alunos = []
notas = []
opc = 0
while opc != 9:
'''
#    print('''
#-------------------------------------------
#    Tabela de possíveis operações
#-------------------------------------------

#1. Cadastrar um novo aluno 
#2. Consultar a idade de um aluno
#3. Alterar a idade de um aluno
#4. Remover um aluno 
#5. Cadastrar a nota de uma prova de uma disciplina para um aluno
#6. Consultar todas as notas de provas de todas as disciplinas de um aluno
#7. Alterar a nota de uma prova de uma disciplina para um aluno 
#8. Remover uma prova de uma disciplina com sua respectiva nota de um aluno
#9. Finalizar programa''')
#    print()
'''
    opc = int(input('Escola uma das opções acima: '))

    if opc == 1:
        nome = input('Digite o nome do aluno a ser cadastrado: ')
        idade = int(input('Digite a idade desse aluno: '))            
        achou = False
        indice = 0
        if len(alunos) != 0:
            while indice < len(alunos) and achou == False:
                if alunos[indice][0] == nome:
                    achou = True
                    print('Esse aluno já existe, tente outro nome')
                indice += 1
            if not achou:
                aluno = []
                aluno.append(nome)
                aluno.append(idade)
                
                alunos.append(aluno)
                
        else:
            aluno = []
            aluno.append(nome)
            aluno.append(idade)
            
            alunos.append(aluno)
        print(f'Alunos: {alunos}')
        
#------------------------------------------------------------------------

    elif opc == 2:
        nome = input('Digite o nome do aluno que deseja saber a idade: ')
        achou = False
        if len(alunos) != 0:
            for aluno in alunos:
                if aluno[0] == nome:
                    achou = True
                    idad = aluno[1]

        if not achou:
            print('Esse aluno não existe!')
        else:
            print(f'A idade desse aluno/aluna é {idad} anos')
        
#-------------------------------------------------------------------------

    elif opc == 3:
        nome = input('Digite o nome do aluno que deseja alterar a idade: ')
        achou = False
        if len(alunos) != 0:
            for a in range(len(alunos)):
                if alunos[a][0] == nome:
                    achou = True
                    indice_aluno = a

        if achou:
            print(f'Aluno: {alunos[indice_aluno][0]}')
            print(f'Idade: {alunos[indice_aluno][1]}')
            nova_idade = int(input('Digite a nova idade para esse aluno: '))
            confirma = input('Deseja mesmo alterar a idade?[S/N]: ')
            if confirma.lower() == 's':
                alunos[indice_aluno][1] = nova_idade
            else:
                print('Mudança cancelada!')
        else:
            print('Aluno inexistente!')
        print(f'Alunos: {alunos}')

#-------------------------------------------------------------------------

    elif opc == 4:
        nome = input('Digite o nome do aluno que deseja excluir: ')
        achou = False
        if len(alunos) != 0:
            for a in range(len(alunos)):
                if alunos[a][0] == nome:
                    achou = True
                    indice_aluno = a

        if achou:
            print(f'Aluno: {alunos[indice_aluno][0]}')
            print(f'Idade: {alunos[indice_aluno][1]}')
            confirma = input('Deseja mesmo excluir esse aluno?[S/N]: ')
            if confirma.lower() == 's':
                del alunos[indice_aluno]        
            else:
                print('Exclusão cancelada!')

        else:
            print('Aluno inexistente!')
        print(f'Alunos: {alunos}')
        
#-------------------------------------------------------------------------

    elif opc == 5:
        nome = input('Digite o nome do aluno que deseja adicionar a avaliação: ')
        achou = False
        if len(alunos) != 0:
            for a in range(len(alunos)):
                if alunos[a][0] == nome:
                    achou = True
                    indice_aluno = a

        if achou:
            while len(notas) != len(alunos):
                notas.append([])
            provas = []
            disciplina = input('Digite o nome da disciplina que deseja cadastrar: ')
            prova = input('Digite qual foi a prova dessa disciplina: ')
            nota = int(input('Digite a nota do aluno nessa prova dessa disciplina: '))
            provas.append(disciplina)
            provas.append(prova)
            provas.append(nota)
            notas[indice_aluno].append(provas)

        else:
            print('Esse aluno não existe!')

        print(f'Notas: {notas[indice_aluno]}')

#-------------------------------------------------------------------------

    elif opc == 6:
        nome = input('Digite o nome do aluno que deseja ver todas as provas: ')
        achou = False
        if len(alunos) != 0:
            for a in range(len(alunos)):
                if alunos[a][0] == nome:
                    achou = True
                    indice_aluno = a
            
        if achou:
            print(f'Aluno: {alunos[indice_aluno][0]}')
            for p in notas[indice_aluno]:
                print(f'--> Disciplina: {p[0]}')
                print(f'--> Prova: {p[1]}')
                print(f'--> Nota: {p[2]}')
                print()
        else:
            print('Esse aluno não existe!')

#-----------------------------------------------------------------------

    elif opc == 7:
        nome = input('Digite o nome do aluno que deseja alterar a prova: ')
        achou1 = False
        if len(alunos) != 0:
            for a in range(len(alunos)):
                if alunos[a][0] == nome:
                    achou1 = True
                    indice_aluno = a
        if not achou1:
            print('Aluno inexistente!')

        disciplina = input('Digite o nome da disciplina do prova que deseja alterar: ')
        prova = input('Digite qual a prova que você deseja alterar a nota: ')
        achou2 = False
        if len(notas[indice_aluno]) != 0:
            for p in notas[indice_aluno]:
                if p[0] == disciplina and p[1] == prova:
                    achou2 = True
                    alt = p

        if achou1 and achou2:
            print(f'Aluno: {alunos[indice_aluno][0]}')
            print(f' --> Disciplina: {alt[0]}')
            print(f' --> Prova: {alt[1]}')
            print(f' --> Nota: {alt[2]}')
            print()
            nova_nota = int(input('Nova nota para ser inserida no lugar dessa: '))
            confirma = input('Deseja mesmo trocar a nota?[S/N]: ')
            if confirma.lower() == 's':
                alt[2] = nova_nota
            else:
                print('Mudança cancelada!')
        else:
            print('O nome da disciplina ou da prova deve estar errado, tente novamente!')

        print(f'Notas: {notas}')

#----------------------------------------------------------------------

    elif opc == 8:
        nome = input('Digite o nome do aluno que deseja excluir a prova: ')
        achou1 = False
        if len(alunos) != 0:
            for a in range(len(alunos)):
                if alunos[a][0] == nome:
                    achou1 = True
                    indice_aluno = a
        if not achou1:
            print('Aluno inexistente!')

        disciplina = input('Digite o nome da disciplina do prova que deseja excluir: ')
        prova = input('Digite qual a prova que você deseja excluir a nota: ')
        achou2 = False
        if len(notas[indice_aluno]) != 0:
            for p in range(len(notas[indice_aluno])):
                if notas[indice_aluno][p][0] == disciplina and notas[indice_aluno][p][1] == prova:
                    achou2 = True
                    alt = notas[indice_aluno][p]
                    ind = p

        if achou1 and achou2:
            print(f'Aluno: {alunos[indice_aluno][0]}')
            print(f' --> Disciplina: {alt[0]}')
            print(f' --> Prova: {alt[1]}')
            print(f' --> Nota: {alt[2]}')
            print()
            confirma = input('Deseja mesmo excluir essa prova?[S/N]: ')
            if confirma.lower() == 's':
                del notas[indice_aluno][ind]
            else:
                print('Exclusão cancelada!')

        else:
            print('O nome da disciplina ou da prova deve estar errado, tente novamente!')

        print(f'Notas: {notas}')

#----------------------------------------------------------------

    elif opc == 9:
        print('Fim do programa')

'''









