'''
def existe_arquivo(nome):

    import os

    if os.path.exists(nome):
        return True
    else:
        return False


lista = [['SC304593', 'Aluno 1', 'aluno1@ifsp.edu.br'],
         ['SC180893', 'Aluno 2', 'aluno2@ifsp.edu.br']]

if len(lista):
    ref_arq = open('cad_alunos.txt','w')
    for aluno in lista:
        RA, nome, email = aluno[0], aluno[1], aluno[2]
        linha = RA + '*' + nome + '*' + email + '\n'
        ref_arq.write(linha)
    ref_arq.close()
    print('Arquivo gravado com sucesso!')

lista = []
if existe_arquivo('cad_alunos.txt'):
    ref_arq = open('cad_alunos.txt', 'r')
    for linha in ref_arq:
        linha = linha[:len(linha) - 1]
        aluno = linha.split('*')
        lista.append(aluno)
    ref_arq.close()
print(lista)

print('--- Recuperando com while ---')
lista2 = []
if existe_arquivo('cad_alunos.txt'):
    ref_arq = open('cad_alunos.txt', 'r')
    linha = ref_arq.readline()
    while linha != '':
        linha = linha[:len(linha) - 1]
        aluno = linha.split('*')
        lista2.append(aluno)
        linha = ref_arq.readline()
    ref_arq.close()
print(lista2)
'''

#EXERCÍCIO 01
'''
def existe_arquivo(nome):

    import os

    if os.path.exists(nome):
        return True
    else:
        return False
    
def cont_lin(nome):
    if existe_arquivo(nome):
        arq_ref = open(nome, 'r')
        cont = 0
        for linha in arq_ref:
            cont += 1
    return cont
nome = input('Digite o nome do seu arquivo: ')
print(cont_lin(nome))
'''

#EXERCÍCIO 02
'''
def existe_arquivo(nome):
    import os
    if os.path.exists(nome):
        return True
    else:
        return False
    
def cont_carac(nome):
    if existe_arquivo(nome):
        arq_ref = open(nome, 'r')
        texto = arq_ref.read()
    return len(texto)

print(cont_carac('cad_alunos.txt'))
'''

#EXERCÍCIO 03
'''
def existe_arquivo(arquivo):
    import os
    if os.path.exists(arquivo):
        return True
    else:
        return False
def grava_produtos(arquivo, produtos):
    if len(produtos):
        ref_arq = open(arquivo, 'w')
        for p in produtos:
            codigo, nome, preco, estoque = p[0], p[1], p[2][0], p[2][1]
            linha = str(codigo) + '\t' + nome + '\t' + str(preco) + '\t' + str(estoque) + '\n'
            ref_arq.write(linha)
        ref_arq.close()
        print('Arquivo gravado com sucesso')
    else:
        print('Não foi possível salvar os produtos na base, pois ainda não há produtos!')

def le_arquivo(arquivo, produtos):
    dog = []
    if existe_arquivo(arquivo):
        ref_arq = open(arquivo, 'r')
        for linha in ref_arq:
            linha = linha[:len(linha) - 1]
            produto = linha.split('\t')
            dog.append(int(produto[0]))
            dog.append(produto[1])
            valores = []
            valores.append(float(produto[2]))
            valores.append(int(produto[3]))
            dog.append(valores)
            produtos.append(dog)
            dog = []
        ref_arq.close()
        print(produtos)
    else:
        print('Esse arquivo não existe!')

def adiciona_item(produtos):
    codigo = int(input('Digite o código do produto que deseja cadastrar: '))
    achou = False
    if len(produtos) != 0:
        for item in produtos:
            if item[0] == codigo:
                achou = True
    if not achou:
        item = []
        nome = input('Digite o nome do produto: ')
        item.append(codigo)
        item.append(nome)
        infos = []
        preco = float(input('Digite o preço desse produto: '))
        estoque = int(input('Digite a quantidade desse produto no estoque: '))
        infos.append(preco)
        infos.append(estoque)
        item.append(infos)
        produtos.append(item)
                    
    else:
        print('Esse produto já está cadastrado!')
    print(produtos)

def venda(produtos, codigo, q_vendida):
    if len(produtos) != 0:
        achou = False
        for p in range(len(produtos)):
            if produtos[p][0] == codigo:
                achou = True
                preco = produtos[p][2][0]
                estoque = produtos[p][2][1]
                ind_prod = p
                
        if achou:
            if q_vendida <=  estoque:
                gasto = preco * q_vendida
                produtos[ind_prod][2][1] = estoque - q_vendida
                print(f'O total da compra foi de R${gasto}')
            else:
                print('Impossível fazer a venda')
        else:
            print('Produto não encontrado!')
        print(produtos)
    else:
        print('Não há produtos cadastrados ainda')
    
def exibe_min(produtos, quant_min):
    if len(produtos) != 0:
        achou = False
        for p in range(len(produtos)):
            if produtos[p][2][1] <= quant_min:
                achou = True
        if achou:
            print('Informações do(s) produto(s) abaixo do esperado:')
            for p in produtos:
                if p[2][1] <= quant_min:
                    print(f'--> Código: {p[0]}')
                    print(f'--> Nome: {p[1]}')
                    print(f'--> Preço: {p[2][0]}')
                    print(f'--> Quantidade em estoque: {p[2][1]}\n')
        else:
            print('Não há nenhum produto com estoque abaixo do esperado!\n')
    else:
        print('Não há produtos cadastrados ainda!\n')

def altera_preco(produtos, codigo, novo_preco):
    if len(produtos) != 0:
        achou = False
        for p in range(len(produtos)):
            if produtos[p][0] == codigo:
                ind_produto = p
                achou = True

        if achou:
            conf = input('Confirma a alteração do preço?[S/N]: ')
            if conf.lower() != 'n':
                produtos[p][2][0] = novo_preco
            else:
                print('Alteração cancelada!')
            print(produtos)
        else:
            print('Esse produto não está cadastrado!')
    else:
        print('Não há nenhum produto cadastrado ainda!')

def mostra_produtos(produtos):
    if len(produtos) != 0:
        for p in produtos:
            print(f'--> Código: {p[0]}')
            print(f'--> Nome: {p[1]}')
            print(f'--> Preço: {p[2][0]}')
            print(f'--> Quantidade em estoque: {p[2][1]}\n')
    else:
        print('Não há produtos cadastrados!')

def menu(produtos):
    opcao = 1
    while 1 <= opcao < 6:
        print('--- Menu de administração dos produtos ---\n')
        print('1 --> Inserir produto')
        print('2 --> Efetuar venda')
        print('3 --> Exibir produtos abaixo do estoque mínimo')
        print('4 --> Alterar preço de um produto')
        print('5 --> Mostrar todos os produtos cadastrados')
        print('6 --> Finalizar o programa\n')
        opcao = int(input('Digite a opção que deseja efetuar: '))
        print()
        if opcao == 1:
            adiciona_item(produtos)
        elif opcao == 2:
            codigo = int(input('Digite o código do produto: '))
            quantidade = int(input('Digite a quantidade comprada desse produto: '))
            venda(produtos, codigo, quantidade)
        elif opcao == 3:
            quant_min = int(input('Digite a quantidade mínima de estoque que te mostrarei quais estão abaixo dessa quantidade: '))
            exibe_min(produtos, quant_min)
        elif opcao == 4:
            codigo = int(input('Digite o código do produto que deseja alterar o preço: '))
            preco_novo = float(input('Digite o novo preço a ser relacionado a esse produto: '))
            altera_preco(produtos, codigo, preco_novo)
        elif opcao == 5:
            mostra_produtos(produtos)
        elif opcao == 6:
            arquivo = input('Digite o nome do arquivo que deseja salvar os produtos: ')
            if existe_arquivo(arquivo):
                grava_produtos(arquivo, produtos)
            else:
                print('Esse arquivo não existe!')
            
produtos = []
arquivo = input('Digite o nome do arquivo que da acesso ao banco de dados dos produtos: ')
if existe_arquivo(arquivo):
    le_arquivo(arquivo, produtos)
    menu(produtos)
else:
    print('Esse arquivo não existe!')
'''

#EXERCÍCIO 04



def mais_6(dic):
    for aluno, lista in dic.items():
        if len(lista) >= 6:
            nome = aluno
    return nome
def media_cada(dic):
    for aluno, lista in dic.items():
        soma = 0 
        print(f'--> Nome: {aluno}')
        for n in lista:
            soma += n
        print(f'--> Média: {soma/len(lista):.1f} pontos')
        print()

def maxmin_cada(dic):
    for aluno, lista in dic.items():
        maior = 0
        menor = 999
        print(f'--> Nome: {aluno}')
        for n in lista:
            if maior < n:
                maior = n
            if menor > n:
                menor = n
        print(f'--> Maior: {maior} pontos')
        print(f'--> Menor: {menor} pontos')
        print()
        
dic = {
    'jose' : [10, 15, 20, 30, 40],
    'pedro' : [23, 16, 19, 22],
    'suzana' : [8, 22, 17, 14, 32, 17, 24, 21, 2, 9, 11, 17],
    'gisele' : [12, 28, 21, 45, 26, 10],
    'joao' : [14, 32, 25, 16, 89]
    }
print(f'O aluno que teve mais de seis notas foi o/a {mais_6(dic)}')
media_cada(dic)
maxmin_cada(dic)





















    
