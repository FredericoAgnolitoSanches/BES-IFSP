#EXERCÍCIOS DE LISTA SEMANA 06

#Anotações
'''
lista = []
for i in range(10):
    x = int(input('Valor: '))
    lista.append(x)

for c in range(len(lista)):
    print(f'Posição {c}: {lista[c]}')

print('Elementos da lista: ' , end='')

for valor in lista:
    print(f'{valor},' ,end = '')

del lista[3]
'''

#EX 01
'''
numeros = []
numeros_par = []
soma = 0
for c in range(10):
    num = int(input('Digite um número: '))
    numeros.append(num)
    soma += num
    if num % 2 == 0:
        numeros_par.append(num)

print(numeros)
print(soma)
print(numeros_par)
'''

#EX 02
'''
n = int(input('Digite o número de pessoas a ser cadastradas: '))

lista_alturas = []
indice = 0
menor = 0
while indice <   n:
    altura = float(input(f'Digite a altura da {indice + 1}° pessoa: '))
    lista_alturas.append(altura)
    indice += 1
print(f'As alturas são: {lista_alturas}')

indice = 0
while indice < len(lista_alturas):
    if indice == 0:
        menor = lista_alturas[0]
    else:
        if menor > lista_alturas[indice]:
            menor = lista_alturas[indice]
    indice += 1
print(f'A menor altura é : {menor}m')
'''

#EX 03
'''
temperaturas = []
soma = 0
for c in range(1, 8):
    temp = int(input(f'Digite a temperatura do {c}° dia da semana: '))
    temperaturas.append(temp)
    soma += temp
print(temperaturas)

media_temp = soma / 7
print(f'A média de temperatura dessa semana foi {media_temp}°C')

dias_acima = 0
for e in temperaturas:
    if e > media_temp:
        dias_acima += 1
print(f'{dias_acima} dias tiveram a temperatura acima da média')
'''

#EX 04
'''
lista_A = []
lista_B = []
lista_C = []
indice = 0

while indice < 5:
    num_A = int(input('Digite um valor para lista A: '))
    lista_A.append(num_A)
    indice += 1

indice = 0
while indice < 5:
    num_B = int(input('Digite um valor para lista B: '))
    lista_B.append(num_B)
    indice += 1

indice = 0
while indice < 10:
    num_C = int(input('Digite um valor para lista C: '))
    lista_C.append(num_C)
    indice += 1
print(f'Lista A: {lista_A}', end='')
print()
print(f'Lista B: {lista_B}', end='')
print()
print(f'Lista C: {lista_C}', end='')
print()
print()

indice = 0
while indice < 5:
    lista_A.append(lista_C[indice])
    indice += 1
indice = 5
while indice < 10:
    lista_B.append(lista_C[indice])
    indice += 1

print('Lista A: ', end='')
for c in range(0, 10):
    print(lista_A[c], end=', ')

print()
print('Lista B: ' ,end='')
for e in range(0, 10):
    print(lista_B[e], end=', ')

lista_C2 = []  
print()
print('Lista C: ' ,end='')
for i in range(0, 10):
    soma = lista_A[i] + lista_B[i]
    lista_C2.append(soma)
    print(lista_C2[i], end=', ')
    indice += 1
'''

#EX 05
'''
soma_par = soma_impar = 0
numeros = []

for c in range(1, 15):
    num = int(input(f'Digite o {c}° número: '))
    numeros.append(num)

for e in numeros:
    if e % 2 == 0:
        soma_par += e
    else:
        soma_impar += e

print(f'Soma par: {soma_par}')
print(f'Soma ímpar: {soma_impar}')
'''

#EX 06
'''
n = int(input('Digite quantos números uma lista deve ter: '))
numeros = []

for c in range(1, n + 1):
    num = int(input(f'Digite o {c}° número da lista: '))
    numeros.append(num)

x = int(input('Digite um número para verificar se ele está na lista: '))

cont_checagem = 0
for e in numeros:
    if e == x:
        cont_checagem += 1

if cont_checagem != 0:
    print('Sim, o elemento está na lista!')
else:
    print('Não, o elemento não está na lista!')
'''        

#EX 07
'''
n = int(input('Digite quantos números uma lista deve ter: '))
numeros = []

for c in range(1, n + 1):
    num = int(input(f'Digite o {c}° número da lista: '))
    numeros.append(num)

x = int(input('Digite um número para verificar se ele está na lista: '))

indice = cont_checagem = 0
cont_checagem = indice = 0
for e in numeros:
    if e != x:
        cont_checagem += 1

if cont_checagem == len(numeros):
    print('-1')
else:
    while indice < len(numeros):
        if numeros[indice] == x:
            print(f'O número {x} foi encontrado na lista na posição {indice}')
        indice += 1
'''


#EX 08
'''
n = int(input('Digite quantos números uma lista deve ter: '))
numeros = []

for c in range(1, n + 1):
    num = int(input(f'Digite o {c}° número da lista: '))
    numeros.append(num)

maior = pos = indice = 0

while indice < len(numeros):
    if indice == 0:
        maior = numeros[0]
        pos = 0
    else:
        if maior < numeros[indice]:
            maior = numeros[indice]
            pos = indice
    indice += 1
    
print(f'O maior número encontrado na lista foi o {maior} que está na posição {pos}')
'''

#EX 09
'''
n = int(input('Digite quantos números uma lista deve ter: '))
numeros = []
for c in range(1, n + 1):
    num = int(input(f'Digite o {c}° número da lista: '))
    numeros.append(num)

indice = len(numeros) - 1
while indice > - 1:
    print(numeros[indice] , end=' ')
    indice -= 1
'''

#EX 10
'''
n = int(input('Digite quantos números uma lista deve ter: '))
numeros = []

for c in range(1, n + 1):
    num = int(input(f'Digite o {c}° número da lista: '))
    numeros.append(num)

x = int(input('Digite um número que te mostro quantas vezes ele apareceu na lista: '))

cont_x = 0
cont_checagem = indice = 0
for e in numeros:
    if e != x:
        cont_checagem += 1

if cont_checagem == len(numeros):
    print(f'O {x} não aparece nenhuma vez na lista')
else:
    for e in numeros:
        if e == x:
            cont_x += 1
    print(f'O número {x} apareceu {cont_x} vez(es) na lista')
''' 

#EX 11 !!!
'''
n = int(input('Digite quantos números uma lista deve ter: '))
numeros = []
maior = maior_num = cont_vezes = indice = 0
for c in range(1, n + 1):
    num = int(input(f'Digite o {c}° número da lista: '))
    numeros.append(num)

while indice < len(numeros):
    for e in numeros:
        if numeros[indice] == e:
            cont_vezes += 1
    if indice == 0:
        maior = cont_vezes
        maior_num = numeros[indice]
        
    else:
        if maior < cont_vezes:
            maior = cont_vezes
            maior_num = numeros[indice]
        
    indice += 1
    cont_vezes = 0
print(f'O número que mais apareceu foi o {maior_num} que apareceu {maior} vezes')
'''    


#EX 12 
'''
n = int(input('Digite quantos números uma lista deve ter: '))
numeros = []

for c in range(1, n + 1):
    num = int(input(f'Digite o {c}° número da lista: '))
    numeros.append(num)

x = int(input('Digite um número para ser retirado da lista na sua primeira ocorrência: '))


cont_checagem = indice = 0
for e in numeros:
    if e != x:
        cont_checagem += 1

if cont_checagem == len(numeros):
    print(f'A nova lista será: {numeros}')
else:
    indice = 0
    while numeros[indice] != x:
        indice += 1
    del numeros[indice]
    print(f'A nova lista será: {numeros}')
'''

#EX 13
'''
n = int(input('Digite quantos números uma lista deve ter: '))
numeros = []

for c in range(1, n + 1):
    num = int(input(f'Digite o {c}° número da lista: '))
    numeros.append(num)

x = int(input('Digite um número para ser retirado da lista na sua última ocorrência: '))

cont_checagem = indice = 0
for e in numeros:
    if e != x:
        cont_checagem += 1

if cont_checagem == len(numeros):
    print(f'A lista nova ficará: {numeros}')

else:
    while indice < len(numeros):
        if numeros[indice] == x:
            pos = indice
        indice += 1
    del numeros[pos]
    print(f'A lista nova ficará: {numeros}')
'''        
        
#EX 14
'''
n = int(input('Digite quantos números uma lista deve ter: '))
numeros = []

for c in range(1, n + 1):
    num = int(input(f'Digite o {c}° número da lista: '))
    numeros.append(num)

x = int(input('Digite um número para ser retirado da lista na sua última ocorrência: '))

indice = cont_checagem = 0
for e in numeros:
    if e != x:
        cont_checagem += 1

if cont_checagem == len(numeros):
    print(f'A nova lista será: {numeros}')

else:
    indice = 0
    while indice < len(numeros):
        if numeros[indice] == x:
            del numeros[indice]
        indice += 1
    print(f'A nova lista será: {numeros}')
'''

#EX 15
'''
frase = input('Digite uma frase qualquer("FIM" para finalizar): ')
lista = []
indice = maior = menor = 0
frase_maior = frase_menor = ''

while frase.lower() != 'fim':
    lista.append(frase)
    
    if indice == 0:
        maior = len(lista[0])
        menor = len(lista[0])
        frase_maior = frase_menor = lista[0]
    else:
        if maior < len(lista[indice]):
            maior = len(lista[indice])
            frase_maior = lista[indice]
        if menor > len(lista[indice]):
            menor = len(lista[indice])
            frase_menor = lista[indice]
            
    frase = input('Digite uma frase qualquer("fim" para finalizar): ')
    indice += 1
    
print(f'A maior string da lista é : {frase_maior}, que contém {maior} caracteres')
print(f'A menor string da lista é : {frase_menor}, que contém {menor} caracteres')
'''

#EX 16
'''
frase = input('Digite uma frase qualquer("fim" para finalizar): ')
lista = []

while frase.lower() != 'fim':
    lista.append(frase)
    frase = input('Digite uma frase qualquer("fim" para finalizar): ')

x = input('Digite um caracter para ter sua primeira ocorrência removida: ').lower()

indice = cont_checagem = indice_sub = 0
lista_nova = []
string = ''
while indice < len(lista):
    for c in lista[indice]:
        if c != x:
            cont_checagem += 1

    if cont_checagem != len(lista[indice]):    
        while lista[indice][indice_sub] != x:
            indice_sub += 1
        string += lista[indice][:indice_sub] + lista[indice][indice_sub + 1:]
        lista_nova.append(string)
        if lista[indice] == '':
            del lista[indice]
        indice_sub = 0

    else:
        lista_nova.append(lista[indice])
        
    indice += 1
    cont_checagem = 0
    string = ''
print(f'A lista nova será: {lista_nova}')
'''

#EX 17
'''
agenda = []
opc = 0
while opc != 6:
    print("\n\nAgenda Telefônica:\n")
    print("1 - Incluir novo contato")
    print("2 - Alterar um telefone em contato")
    print("3 - Excluir um telefone de contato")
    print("4 - Consultar os telefones de um contato")
    print("5 - Listar todos os contatos e telefones")
    print("6 - Sair")
    opc = int(input('Escolha uma das opcões acima: '))

#-----------------------------------------------------------------------------------

    if opc == 1:
        achou = False
        nome = input('Digite o nome do contato: ')
        
        if len(agenda) != 0:
            for elemento in agenda:
                if elemento[0] == nome:
                    achou = True

        if not achou:
            contato = []
            contato.append(nome)
            tel = input('Digite um telefone para esse contato: ')
            while tel == '':
                tel = input('Você deve inserir pelo menos um telefone: ')
            telefones = []
            telefones.append(tel)
            while tel != '':
                tel = input('Telefone: ')
                if tel != '':
                    telefones.append(tel)
            contato.append(telefones)
            agenda.append(contato)
        else:
            print('Contato já cadastrado!')

        print(f'Agenda: {agenda}')
    
#----------------------------------------------------------------------------------

    elif opc == 2: 
        achou = False
        nome = input('Digite o nome do contato a ser alterado: ')

        if len(agenda) != 0:
            for elemento in agenda:
                if elemento[0] == nome:
                    achou = True
                    contato = elemento
        
        if achou:
            print(f'Nome: {contato[0]}')
            print(f'Telefones: ', end='')
            telefones = contato[1]
            for tel in telefones:
                print(tel, end=' ')
            valido = False

            while not valido:
                alterar = input('\nTelefone a ser alterado: ')
                achou = False
                indice = 0
                while indice < len(telefones) and not achou:
                    if telefones[indice] == alterar:
                        achou = True
                        ind = indice
                        valido = True
                    indice += 1
                if not achou:
                    print('Telefone inexistente, tente novamente')
                
            novotel = input('Digite o novo telefone: ')
            confirmacao = input('Confirma a alteração?[S/N]: ')
            if confirmacao.lower() == 's':
                telefones[ind] = novotel
            else:
                print('Mudança cancelada!')
        
        else:
            print('Contato inexistente!')

        print(f'Agenda: {agenda}')

#-----------------------------------------------------------------------------------

    elif opc == 3:
        achou = False
        nome = input('Digite o nome do contato que deseja excluir um telefone: ')
        if len(agenda) != 0:
            for i in range(len(agenda)):
                    if agenda[i][0] == nome:
                        achou = True
                        ind_contato = i
                        contato = agenda[i]

        if achou:
            print(f'Nome: {contato[0]}')
            print('Telefones: ', end='')
            telefones = contato[1]
            for tel in telefones:
                print(tel, end=' ')

            valido = False
            while not valido:
                achou = False
                alterar = input('\nDigite o número a ser alterado: ')
                indice = 0
                while indice < len(telefones) and not achou:
                    if telefones[indice] == alterar:
                        ind = indice
                        achou = True
                        valido = True
                    indice += 1

                if not achou:
                    print('Telefone inexistente!')
                    
            confirmacao = input('Deseja mesmo excluir o telefone?[S/N]: ')     
            if confirmacao.lower() == 's':
                del telefones[ind]
                if telefones == []:
                    del agenda[ind_contato]
            else:
                print('Mudança cancelada!')
                
        else:
            print('Contato inexistente!')
            
        print(f'Agenda: {agenda}')


#-----------------------------------------------------------------------------------


    elif opc == 4:
        achou = False
        nome = input('Contato a consultar os telefones: ')
        if len(agenda) != 0:
            for elemento in agenda:
                if elemento[0] == nome:
                    achou = True
                    contato = elemento
                    
        print(f'Nome: {contato[0]}')
        print('Telefones: ', end='')
        telefones = contato[1]
        for tel in telefones:
            print(tel, end=' ')

#-----------------------------------------------------------------------------------    

    elif opc == 5:
        if len(agenda) != 0:
            for indice in range(len(agenda)):
                contato = agenda[indice]                
                print(f'Nome: {contato[0]}')
                print(f'Telefones: ',end='')
                for tel in contato[1]:
                    print(tel, end=' ')
                print()


#----------------------------------------------------------------------------------

    else:
        print(f'Sua agenda ficou dessa forma: {agenda}')
        print('FIM DO PROGRAMA!')
'''        



































    
