    #EXERCÍCIO 01
'''
def fat(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * fat(n - 1)

print(fat(5))
'''

    #EXERCÍCIO 02
'''
def potencia(b, e):
    if e == 0:
        return 1
    else:
        return b * potencia(b, e - 1)

base = 3
exp = 3
print(potencia(base, exp))
'''

    #EXERCÍCIO 03
'''
def quociente(dividendo, divisor):
    if denominador == 1:
'''
    #EXERCÍCIO 04 !!!

    #EXERCÍCIO 05
'''
def tamanho(string):
    if len(string) == 0:
        return 0
    else:
        return 1 + tamanho(string[1:])

frase = 'casadasso'
print(tamanho(frase))
'''

    #EXERCÍCIO 06 !!!
'''
def printador_string(string):
    if string == '':
        return ''
    else:
        print(string[0])
        print(printador_string(string[1:]))

resultado = printador_string('Carlinhos')
'''

    #EXERCÍCIO 07
'''
def inversor_num(numero):
    quociente = numero
    if quociente == 0:
        return 0
    else:
        print(f'{quociente % 10}')
        return inversor_num(quociente // 10)

valor = 326
resultado = inversor_num(valor)
'''

    #EXERCÍCIO 08 
'''
def printador_num(numero):
    
    if numero // 10 == 0:
        print(numero)
        
    else:
        printador_num(numero // 10)
        print('oi')
        print(f'{numero % 10}')
        
valor = 432
resultado = printador_num(valor)        
'''
    #EXERCÍCIO 09
'''   
def maior_lst(lista):
    if len(lista) == 1:
        return lista[0]
    else:
        if lista[0] >= lista[-1]:
            return maior_lst(lista[:-1])
        elif lista[0] <= lista[-1]:
            return maior_lst(lista[1:])
            
        
        
resultado = maior_lst([4, 7, 1, 12, 5])
print(resultado)
'''

    #EXERCÍCIO 10
'''
def cont_ele(lista, elemento):
    if lista == []:
        return 0
    else:
        if lista[0] == elemento:
            return 1 + cont_ele(lista[1:], elemento)
        else:
            return cont_ele(lista[1:], elemento)

numeros = [3, 6, 1, 2, 3, 3, 1]
print(cont_ele(numeros, 1)) 
'''

    #EXERCÍCIO 11 !!!
'''
def elim_par(lista):
    if lista == []:
        return 0
    else:
        if lista[0] % 2 == 0:
            return 
'''

    #EXERCÍCIO 12
'''
def produto_lst(lista):
    if lista == []:
        return 1
    else:
        return lista[0] * produto_lst(lista[1:])

numeros = []
print(produto_lst(numeros))
'''

    #EXERCÍCIO 13
'''
def cont_letra(string, letra):
    string = string.lower()
    letra = letra.lower()
    if len(string) == 0:
        return 0
    else:
        if string[0] == letra:
            return 1 + cont_letra(string[1:], letra)
        else:
            return cont_letra(string[1:], letra)

frase = 'FredericoFred'
print(cont_letra(frase, 'F')) 
'''

    #EXERCÍCIO 14
'''
def elim_letra(string, letra):
    if string == '':
        return ''
    else:
        if string[0].lower() == letra.lower():
            return elim_letra(string[1:], letra)
        else:
            print(string[0], end='')
            return elim_letra(string[1:], letra)

frase = 'Frederico'
resultado = elim_letra(frase, 'e')
'''

    #EXERCÍCIO 15
'''
def elim_1letra(string, letra):
    if string == '':
        return ''
    else:
        if string[0].lower() == letra.lower():
            print(string[1:], end='')
        else:
            print(string[0] , end='')
            return elim_1letra(string[1:], letra)

frase = ''
resultado = elim_1letra(frase, 'f')
'''

    #EXERCÍCIO 16
'''
def invert_str(string):
    if string == '':
        return ''
    else:
        print(string[len(string) - 1], end='')
        return invert_str(string[:len(string) - 1])

frase = 'Frederico'
resultado = invert_str(frase)
'''

    #EXERCÍCIO 17 
'''
def palin_check(string):
    if len(string) == 0 or len(string) == 1:
        return True
    else:
        if string[0].lower() != string[-1].lower():
            return False
        
            
        else:
            return palin_check(string[1:len(string) - 1]) 
            

frase1 = 'tenet'
resultado1 = palin_check(frase1)
print(resultado1)
'''


        






        
