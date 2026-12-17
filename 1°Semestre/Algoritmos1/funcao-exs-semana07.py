#ANOTAÇÕES
    #EXEMPLO 01
'''
def apresentar():
    print('Olá, bem-vindo!')
    print('Esse é o meu programa')

def despedir():
    print('Espero que você tenha gostado do meu programa')
    print('Obrigado por usar meu programa!')

print('Início')
apresentar()
print('Programa em execução...')
despedir()
print('Fim!')
'''

    #EXEMPLO 02
'''
def soma(a, b):
    r = a + b
    return r
        
print('Bem-vindo ao programa')
resultado = soma('Bom' ,'Dia')
print(resultado)
'''

    #EXEMPLO 03
'''
def quadrado(n):
    return(n*n)

num = int(input('Lado do quadrado: '))
q = quadrado(num)
print(f'O quadrado de {num}x{num} tem área igual à {q}m²')
'''

    #EXEMPLO 04
'''
def letraInStr(string, letra):
    achou = False
    for c in string:
        if c == letra:
            achou = True
    return(achou)

texto = input('Digite uma string: ')
letra = input('Digite uma letra: ')
if letraInStr(texto, letra):
    print(f'A letra "{letra}" está em "{texto}"')
else:
    print(f'A letra "{letra}" não está em "{texto}"')
'''

    #EXEMPLO 05
'''
def quadrado(n):
    return(n*n)

def CriaListaInt():
    lista = []
    num = input('Número: ')
    while num != '':
        lista.append(int(num))
        num = input('Número: ')
    return(lista)

def ListaQuadrado(lista):
    lq = []
    for elemento in lista:
        lq.append(quadrado(elemento))
    return (lq)

lst = CriaListaInt()
print(lst)
lstQuad = ListaQuadrado(lst)
print(lstQuad)
'''

#EXERCÍCIOS
    #EXERCÍCIO 01
'''
def escreve_linha():
    print('------------------')

escreve_linha()
print('Instituto Federal')
escreve_linha()
'''

    #EXERCÍCIO 02
'''
def escreve_linha(n):
    print('-' * n)

escreve_linha(3)
print('Instituto Federal')
escreve_linha(3)
'''

    #EXERCÍCIO 03
'''
def escreve_linha(n , caracter):
    print(caracter * n)

escreve_linha(5, '*')
print('Instituto Federal')
escreve_linha(3, '=')
'''

    #EXERCÍCIO 04
'''
def class_do_num(n):
    if n > 0:
        r = 1
    elif n == 0:
        r = 0
    else:
        r = -1

    return r

num = int(input('Digite um número inteiro: '))
resultado = class_do_num(num)
print(resultado)
'''

    #EXERCÍCIO 05
'''
def tam_str(string):
    cont = 0
    for c in string:
        cont += 1
    return cont

frase = input('Digite uma frase: ')
print(tam_str(frase))
'''

    #EXERCÍCIO 06
'''
def num_palavras(string):
    cont_palavras = indice = 0
    while indice < len(string):
        while indice < len(string) and string[indice] != ' ':
            indice += 1
        cont_palavras += 1
        indice += 1

    return cont_palavras

frase = input('Digite uma frase: ')
print(f'O número de palavras da frase "{frase}" é {num_palavras(frase)}')
'''

    #EXERCÍCIO 07
'''
def quant_dig(n):
    quociente = n
    cont_dig = 0
    if quociente < 0:
        quociente *= -1
    while quociente > 0:
        quociente //= 10
        cont_dig += 1

    return cont_dig

num = int(input('Digite um número qualquer: '))
print(f'A quantidade de dígitos do número {num} é {quant_dig(num)}')
'''

    #EXERCÍCIO 08
'''
def data_extenso(data):
    lista_meses = ['', 'Janeiro', 'Fevereiro', 'Março', 'Abril', 'Maio', 'Junho', 'Julho', 'Agosto', 'Setembro', 'Outubro', 'Novembro' , 'Dezembro']
    string_nova = ''
    indice = 0
    while indice < len(data):
        while indice < len(data) and data[indice] != '/':
            if indice == 3:
                mes = int(data[indice:indice + 2])
                string_nova += lista_meses[mes]
                indice += 2
            else:
                string_nova += data[indice]
                indice += 1
        if indice == 2 or indice == 5:
            string_nova += ' de '
        indice += 1
    return string_nova

data_nascimento = input('Digite sua data de nascimento: ')
print(data_extenso(data_nascimento))
'''

    #EXERCÍCIO 09
'''
def num_ext(n):
    lista_exc = ['dez', 'onze', 'doze', 'treze', 'quatorze', 'quinze', 'dezesseis', 'dezessete', 'dezoito', 'dezenove']
    lista_dez = ['vinte', 'trinta', 'quarenta', 'cinquenta', 'sessenta', 'setenta', 'oitenta','noventa']
    lista_uni = ['um', 'dois', 'três', 'quatro', 'cinco', 'seis', 'sete', 'oito', 'nove']

    quociente = n
    str_num = ''
    
    
    if len(str(n)) == 1:
        if n == 0:
            str_num += 'zero'
        else:
            str_num += lista_uni[n - 1]
    else:
        if n > 19:
            digitos = []
            while quociente != 0:
                d = quociente % 10
                digitos.append(d)
                quociente //= 10
                
            if digitos[0] == 0:                
                str_num += lista_dez[digitos[1]]
            else:
                
                str_num += lista_dez[digitos[1] - 2] + ' e ' + lista_uni[digitos[0] - 1]

        elif 10 <= n < 20:
            digitos = quociente % 10    
            str_num += lista_exc[digitos]

    return str_num

num = int(input('Digite um número inteiro: '))
print(num_ext(num))
'''               

    #EXERCÍCIO 10
'''
def intercalador(str1, str2):
    string_nova = ''
    indice = 0
    while indice < len(str1):
        string_nova += str1[indice] + str2[indice]
        indice += 1

    return string_nova

frase1 = input('Digite uma primeira frase: ')
frase2 = input('Digite uma segunda frase: ')
print(f'A frase intercalada entre essas duas digitadas é "{intercalador(frase1, frase2)}"')
'''

    #EXERCÍCIO 11
'''
def potencia(b, e):
    valor = 1
    for c in range(e):
        valor *= b

    return valor

base = int(input('Digite o valor da base de uma potência: '))
expoente = int(input('Digite o valor do expoente de uma potência: '))
print(f'Essa potência terá resultado igual a {potencia(base, expoente)}')
'''

    #EXERCÍCIO 12
'''
def somador_lst(lista):
    soma = 0
    for c in lista:
        soma += c

    return soma

numeros = []
num = int(input('Digite um número para uma lista: '))
numeros.append(num)
cont = input('Deseja continuar?[S/N]: ')[0]
while cont != 'N':
    num = int(input('Digite outro número inteiro para a lista: '))
    numeros.append(num)
    cont = input('Deseja continuar?[S/N]: ')[0]
print(f'A soma dos valores da lista é {somador_lst(numeros)}')
'''

    #EXERCÍCIO 13
'''
def produto_lst(lista):
    produto = 1
    for c in lista:
        produto *= c

    return produto

numeros = []
num = int(input('Digite um número para uma lista: '))
numeros.append(num)
cont = input('Deseja continuar?[S/N]: ')[0]
while cont != 'N':
    num = int(input('Digite outro número inteiro para a lista: '))
    numeros.append(num)
    cont = input('Deseja continuar?[S/N]: ')[0]
print(f'O produto dos valores da lista é {produto_lst(numeros)}')
'''

    #EXERCÍCIO 14
'''
def tamanho(lista):
    caracteres = 0
    for c in lista:
        caracteres += 1
    return caracteres

def maior_lst(lista):
    maior = pos = 0
    for i in range(tamanho(lista)):
        if i == 0:
            maior = lista[0]
            pos = 0
        else:
            if maior < lista[i]:
                maior = lista[i]
                pos = i
    return (maior, pos)
    

numeros = []
num = int(input('Digite um número para uma lista: '))
numeros.append(num)
cont = input('Deseja continuar?[S/N]: ')[0]
while cont != 'N':
    num = int(input('Digite outro número inteiro para a lista: '))
    numeros.append(num)
    cont = input('Deseja continuar?[S/N]: ')[0]
resp_maior , resp_pos = maior_lst(numeros)
print(f'O maior número dessa lista é o {resp_maior} na posição {resp_pos}')
'''

    #EXERCÍCIO 15
'''
def tamanho_lst(lista):
    cont = 0
    for c in lista:
        cont += 1
    return cont

def media_lst(lista):
    soma = 0
    for elemento in lista:
        soma += elemento
    media = soma / tamanho_lst(lista)

    return media

numeros = []
num = int(input('Número: '))
numeros.append(num)
perg = input('Deseja continuar?[S/N]: ')[0]
while perg != 'N':
    num = int(input('Número: '))
    numeros.append(num)
    perg = input('Deseja continuar?[S/N]: ')[0]

print(numeros)
print(f'A média dos valores da lista acima é {media_lst(numeros)}')
'''

    #EXERCÍCIO 16
'''
def tamanho_algo(algo):
    cont = 0
    for c in algo:
        cont += 1

    return cont

def menor_lst(lista):
    menor = pos = 0
    for i in range(tamanho_algo(lista)):
        if i == 0:
            menor = lista[0]
            pos = 0
        else:
            if menor > lista[i]:
                menor = lista[i]
                pos = i

    return menor, pos

numeros = []
num = int(input('Número: '))
numeros.append(num)
perg = input('Deseja continuar?[S/N]: ')[0]

while perg != 'N':
    num = int(input('Número: '))
    numeros.append(num)
    perg = input('Deseja continuar?[S/N]: ')[0]

print(numeros)
res_menor , res_pos = menor_lst(numeros)
print(f'O menor valor da lista acima é o {res_menor} que fica na posição {res_pos}° da lista') 
'''

    #EXERCÍCIO 17 !!
'''
def tamanho_algo(algo):
    cont = 0
    for c in algo:
        cont += 1

    return cont

def ordenador_crescente(lista):
    lista_aux = []
    for i in lista:
        lista_aux.append(i)
    lista_nova = []
    
    while tamanho_algo(lista_aux) != 0:
        menor = lista_aux[0]
        ind = 0
        for i in range(1,tamanho_algo(lista_aux)):
            if menor > lista_aux[i]:
                menor = lista_aux[i]
                ind = i
        del lista_aux[ind]
        lista_nova.append(menor)

    return lista_nova

numeros = [4, 1, 11, 14, 3]
print(ordenador_crescente(numeros))
'''
    #EXERCÍCIO 18
'''
def tamanho_algo(algo):
    cont = 0
    for c in algo:
        cont += 1

    return cont

def ordenador_decrescente(lista):
    lista_aux = lista
    lista_nova = []
    
    while tamanho_algo(lista_aux) != 0:
        maior = 0
        for i in range(tamanho_algo(lista_aux)):
            if i == 0:
                maior = lista_aux[0]
                ind = 0
            else:
                if maior < lista_aux[i]:
                    maior = lista_aux[i]
                    ind = i
        del lista_aux[ind]
        lista_nova.append(maior)

    return lista_nova

numeros = [4, 1, 11, 14, 3]
print(ordenador_decrescente(numeros))
'''
    #EXERCÍCIO 19
'''    
def tamanho_algo(algo):
    cont = 0
    for i in algo:
        cont += 1

    return cont

def limpador_str(string):
    string_nova = ''
    for c in string:
        if c == ' ':
           string_nova += ''
        else:
            string_nova += c
    return string_nova       

def lower_str(string):
    string_nova = ''
    alfabeto_maior = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    alfabeto_menor = 'abcdefghijklmnopqrstuvwxyz'
    
    for c in string:
        indice_alf = 0
        while indice_alf < tamanho_algo(alfabeto_maior):
            if c == alfabeto_maior[indice_alf]:
                string_nova += alfabeto_menor[indice_alf]
            if c == alfabeto_menor[indice_alf]:
                string_nova += c
            indice_alf += 1

    return string_nova

def inversor_str(string):
    string_nova = ''
    for e in range(tamanho_algo(string) - 1, - 1, - 1):
        string_nova += string[e]

    return string_nova

def palindromo(str1, str2):
    palin = False

    str1 = limpador_str(str1)
    str1 = lower_str(str1)

    str2 = limpador_str(str2)
    str2 = lower_str(str2)
    str2 = inversor_str(str2)

    if str1 == str2:
        palin = True

    return palin

frase1 = input('Digite uma frase qualquer: ')
frase2 = input('Digite outra frase qualquer: ')
print(palindromo(frase1, frase2))
'''

    #EXERCÍCIO 20 
'''
def tamanho_algo(algo):
    cont = 0
    for i in algo:
        cont += 1

    return cont

def limpador_str(string):
    string_nova = ''
    for c in string:
        if c == ' ':
           string_nova += ''
        else:
            string_nova += c
    return string_nova       

def lower_str(string):
    string_nova = ''
    alfabeto_maior = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    alfabeto_menor = 'abcdefghijklmnopqrstuvwxyz'
    
    for c in string:
        indice_alf = 0
        while indice_alf < tamanho_algo(alfabeto_maior):
            if c == alfabeto_maior[indice_alf]:
                string_nova += alfabeto_menor[indice_alf]
            if c == alfabeto_menor[indice_alf]:
                string_nova += c
            indice_alf += 1

    return string_nova

def anagrama(str1 , str2):    
    str1 = limpador_str(str1)
    str1 = lower_str(str1)

    str2 = limpador_str(str2)
    str2 = lower_str(str2)
    
    indice = temp = check = 0
    if len(str1) == len(str2):
        while indice < tamanho_algo(str1):
            temp = str1[indice]
            cont1 = cont2 = 0
            for c in range(tamanho_algo(str1)):
                if temp == str1[c]:
                    cont1 += 1
            for e in range(tamanho_algo(str2)):
                if str2[e] == temp:
                    cont2 += 1
            if cont1 == cont2:
                check += 1
            indice += 1
    
    else:
        correto = False   
    
    if check == tamanho_algo(str1):
        correto = True
    

    return correto

frase1 = input('Digite uma frase: ')
frase2 = input('Digite outra frase: ')
print(anagrama(frase1, frase2))
'''













