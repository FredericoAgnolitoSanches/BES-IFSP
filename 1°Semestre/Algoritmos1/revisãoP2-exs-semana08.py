#REVISÃO PROVA 2

    #EXERCÍCIO 01
'''
def presente(lista, materia):
    
    achou = False
    for e in range(len(lista)):
        
        if lista[e][0] == materia:
            achou = True
    return achou

def indice_aluno(lista, nome):
    achou = False
    if len(lista) != 0:
        for a in range(len(lista)):
            if lista[a][0] == nome:
                achou = True
                pos_aluno = a
    return pos_aluno

#Alternativa A

def media_provas(lst_alunos, provas, nome):
    ind_aluno = indice_aluno(lst_alunos, nome)
    
    media = []
    for p in range(len(notas[ind_aluno])):
        indice_mat = soma_nota = cont_provas = 0
        while indice_mat < len(notas[ind_aluno]):
            if notas[ind_aluno][indice_mat][0] == notas[ind_aluno][p][0]:
                soma_nota += notas[ind_aluno][indice_mat][2]
                cont_provas += 1
            indice_mat += 1
        if not presente(media, notas[ind_aluno][p][0]):
            materia = []
            materia.append(notas[ind_aluno][p][0])
            materia.append(soma_nota / cont_provas)       
            media.append(materia)
                   
    return media

#Alternativa B
def maior_nota(lst_alunos, provas, materia):
    maior = pos_aluno = 0
    prova = 0
    for e in range(len(notas)):
        for elemento in range(len(notas[e])):
            if notas[e][elemento][0] == materia:
                if maior < notas[e][elemento][2]:
                    maior = notas[e][elemento][2]
                    pos_aluno = e
                    prova = elemento
                #fazer empate
    return maior, pos_aluno, prova
                    
notas = []       
alunos = []
opc = 0
while opc != 

nome = input('Digite o nome do aluno que deseja buscar a média das matérias: ')
media_simples = media_provas(alunos, notas, nome)
for i in range(len(media_simples)):
    print(f'{i + 1}° MATÉRIA')
    print(f' --> Matéria: {media_simples[i][0]}')
    print(f' --> Média: {media_simples[i][1]} pontos')
    print()

materia = input('Digite o nome da matéria que deseja saber qual foi a maior nota: ')
maior_nota, local_aluno, pos_prova = maior_nota(alunos, notas, materia)
print(f'Nome: {alunos[local_aluno][0]}')
print(f'Idade: {alunos[local_aluno][1]}')
print(f'Matéria: {notas[local_aluno][pos_prova][0]}')
print(f'Prova: {notas[local_aluno][pos_prova][1]}')
print(f'Nota: {notas[local_aluno][pos_prova][2]}')
'''

#--------------------------------------------------------------------------------------

#EXERCÍCIO 02
'''
def colorir(fita):
    colorido = []
    for c in range(len(fita)):
        pos_temp = menor_dist = 0
        menor = 99999999
        if fita[c] != 0:
            for i in range(len(fita)):
                if fita[i] == 0:     
                    pos_temp = i
                    menor_dist = c - i
                    if menor_dist < 0:
                        menor_dist *= -1
                    if menor > menor_dist:
                        menor = menor_dist
            if menor >= 9:
                colorido.append(9)
            else:
                
                colorido.append(menor)
                
        else:
            colorido.append(0)

    return colorido
            
fita_pre = []
cont = int(input('Digite o número de cores que sua fita terá: '))
for c in range(cont):
    num = int(input('Digite 0 para ser a cor padrão ou -1 para não haver cor: '))
    while num > 0 or num < -1:
        num = int(input('Digite apenas 0 ou -1!!: '))
    fita_pre.append(num)
while 0 not in fita_pre:
    fita_pre = []
    print('Coloque ao menos um 0 na fita!!')
    cont = int(input('Digite o número de cores que sua fita terá: '))
    for c in range(cont):
        num = int(input('Digite 0 para ser a cor padrão ou -1 para não haver cor: '))
        while num > 0 or num < -1:
            num = int(input('Digite apenas 0 ou -1!!: '))
        fita_pre.append(num)
print(colorir(fita_pre))
'''

#----------------------------------------------------------------------------------

#EXERCÍCIO 03
'''
def montador_matriz(ordem):
    matriz = []
    for i in range(ordem):
        linha = []
        for j in range(ordem):
            x = int(input(f'Digite o valor para a posição [{i}][{j}]: '))
            linha.append(x)
        matriz.append(linha)

    return matriz

def inversor_meio(ordem):
   matriz_meio = [] 
   for i in range(ordem):
       linha = []
       for j in range(ordem):
            if i == ordem // 2:
                linha.append(matriz[j][i])
            elif j == ordem // 2:
                linha.append(matriz[j][i])
            else:
                linha.append(matriz[i][j])
       matriz_meio.append(linha)
   return matriz_meio


def printador_matriz(matriz, ordem):
    for i in range(ordem):
        for j in range(ordem):
            print(matriz[i][j], end=' ')
        print()


ordem = int(input('Digite uma ordem para a matriz: '))
if ordem < 0:
    ordem *= -1
matriz = montador_matriz(ordem)
if ordem % 2 == 1:
    matriz_alterada = inversor_meio(ordem)
    printador_matriz(matriz_alterada, ordem)

else:
    printador_matriz(matriz, ordem)
'''

#---------------------------------------------------------------------------------

#EXERCÍCIO 04
'''
def elim_ult(string, letra):
    if string == '':
        return ''
    else:
        if string[-1] == letra:
            return string[:len(string) - 1] 
            
        else:
            return elim_ult(string[:len(string) - 1], letra) + string[len(string) - 1:len(string)]

frase = 'Arara'
resultado = elim_ult(frase, 'r')
print(resultado)
'''

#--------------------------------------------------------------------------------

#EXERCÍCIO 05
'''
def removedor(lst1, lst2):
    if lst1 == []:
        return []
    else:
        primeiro = lst1[0]
        if lst1[0] in lst2:
            return removedor(lst1[1:], lst2)
        
        else:
            return [primeiro] + removedor(lst1[1:], lst2)

lista1 = [1,2,3,4,5]
lista2= [1,2,4]
resultado = removedor(lista1, lista2)
print(resultado)
'''















