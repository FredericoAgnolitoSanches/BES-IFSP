#ANOTAÇÕES TUPLA
'''
for name in ('John', 'Kate'):
    print('Hello ',name)
    
tupla = (6, 1, 5, 2, -1, 4, 3, 9)
print(tupla)
print('all()=', all(tupla))
print('sorted()=', sorted(tupla))
t_enum = enumerate(tupla)
print('Objeto enmarate()=', t_enum)
for i in t_enum:
    print(i)
print('len()=', len(tupla), 'max()=', max(tupla), 'min()=', min(tupla), 'sum()=', sum(tupla))
'''

#ANOTAÇÕES DICIONÁRIOS
'''
dic_estoque_frutas = {'banana':50, 'laranja':12}
print(dic_estoque_frutas)
dic_estoque_frutas['melancia'] = 7
print(dic_estoque_frutas)
dic_estoque_frutas['melancia'] = 9

for fruta in dic_estoque_frutas:
    chave = fruta
    valor = dic_estoque_frutas[chave]
    print('Temos %d items do elemento %s no estoque.'%(valor, chave))

for fruta in dic_estoque_frutas.keys():
    chave = fruta
    valor = dic_estoque_frutas[chave]
    print('Temos %d items do elemento %s no estoque.'%(valor, chave))

total = 0
for valor in dic_estoque_frutas.values():
    total += valor

print(f'Temos {total} frutas no nosso estoque!')

for k in dic_estoque_frutas.items():
    print('Par CHAVE-VALOR --> ', k)

ks = list(dic_estoque_frutas.keys())
ks.append('kiwi')
print('Lista de frutas:', ks)

for k in ks:
    #print(k , ': ', dic_estoque_frutas[k])
    #print(k, ': ', dic_estoque_frutas.get(k, 'Não tem')) --> Não deixa abortar

IGNORE = ' .,:;?\t\n'
def main():
    frase = input('Digite uma frase: ')
    letra = {}
    for c in frase:
        if c not in IGNORE:
            if c in letra:
                letra[c] += 1
            else:
                letra[c] = 1
    print(letra)
    keylist = list(letra.keys())
    keylist.sort()
    for i in keylist:
        print(i, ': ', letra[i])

main()

d1 = {'Catarina': 5}
d2 = d1
print(d2 is d1)
d1['Jonas'] = 20
print(d2)

d1 = {'João':10, 'Maria': 20}
d2 = d1.copy()
d2['Pedro'] = 30
d1['João'] = 40
print(d1)
print(d2)

idades = {'João': 10, 'Maria': 12}
print('id(idades):', id(idades))

idadesCriancas = idades
print('id(idadesCriancas):', id(idadesCriancas))

idades = {}
print('id(idades):', id(idades))
print('idades:', idades)
print('idadesCriancas:', idadesCriancas)

x = {'a': 1, 'b': 2, 'c': 3}
y = {'z': 9, 'b': 7}
x.update(y)

.pop('chave') --> remove chave e valor
.popitem() --> remover qualquer chave e valor

notas = {'João':[9, 8], 'Maria':[10]}
print(notas)
print(notas.popitem())
print(notas)

notas = {'João':[9, 8], 'Maria':[10]}
for nome in notas:
    media = sum(notas[nome]) / len(notas[nome])
    print(f'A média de {nome} é: {media}')1

cad_pessoa = {}
cad_pessoa['1234224'] = ('Jose', 18, 'M', 'jose@gmail.com')
for i in cad_pessoa:
    print(i, ': ', cad_pessoa[i])

numeros = {1,2,3,2,1,4}
print(numeros)

frutas = {'maca', 'banana'}
frutas.add('uva')
frutas.add('uva')
print(frutas)

A = {1, 2, 3, 4}
B = {3, 4, 5, 6}
print(A | B)
print(A.union(B))
print(A & B)
print(A.intersection(B))
print(A - B)
print(A ^ B)

A = {1, 2}
B = {1, 2, 3, 4}
print(A <= B)
print(B >= A)
'''




