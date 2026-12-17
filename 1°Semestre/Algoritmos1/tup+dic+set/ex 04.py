def menu(contatos):
    opc = 2
    while 1 <= opc < 6:
        print('Menu:')
        print('1. Adicionar contato')
        print('2. Incluir telefone')
        print('3. Excluir telefone')
        print('4. Excluir nome')
        print('5. Consultar telefones')
        print('6. Finalizar programa')
        opc = int(input('Digite a opção desejada: '))
        if opc == 1:
            nome = input('Digite o nome do contato: ')
            lista_tel = []
            tel = input('Digite um número de telefone para esse contato: ')
            while tel == '':
                print('Você deve associar pelo menos 1 dígito a esse telefone, tente novamente!')
                tel = input('Digite um número de telefone para esse contato: ')
            lista_tel.append(tel)
            perg = input('Deseja adicionar outro telefone?[S/N]: ')
            while perg[0].lower() != 'n':
                tel = input('Digite outro número de telefone para esse contato: ')
                while tel == '':
                    print('Você deve associar pelo menos 1 dígito a esse telefone, tente novamente!')
                    tel = input('Digite um número de telefone para esse contato: ')
                lista_tel.append(tel)
                perg = input('Deseja adicionar outro telefone?[S/N]: ')
            incluiNovoNome(contatos, nome, lista_tel)
            
        elif opc == 2:
            nome = input('Digite o nome do contato: ')
            tel = input('Digite um número de telefone para esse contato: ')
            while tel == '':
                print('Você deve associar pelo menos 1 dígito a esse telefone, tente novamente!')
                tel = input('Digite um número de telefone para esse contato: ')
            incluiTelefone(contatos, nome, tel)

        elif opc == 3:
            nome = input('Digite o nome do contato: ')
            tel = input('Digite um número de telefone que deseja excluir desse contato: ')
            while tel == '':
                print('Você deve associar pelo menos 1 dígito a esse telefone, tente novamente!')
                tel = input('Digite um número de telefone para esse contato: ')
            excluiTelefone(contatos, nome, tel)

        elif opc == 4:
            nome = input('Digite o nome do contato: ')
            excluiNome(contatos, nome)

        elif opc == 5:
            nome = input('Digite o nome do contato: ')
            consultaTelefones(contatos, nome)

        else:
            print('Programa finalizado com sucesso')
        
def incluiNovoNome(contatos, nome, lista_tel):
    achou = False
    if len(contatos) != 0:
        for n in contatos.keys():
            if n == nome:
                achou = True
    if not achou:
        contatos[nome] = lista_tel
        print(contatos)
    else:
        print('Esse nome já existe na lista, tente colocar o sobrenome dessa pessoa')

def incluiTelefone(contatos, nome, telefone):
    achou = False
    if len(contatos) != 0:
        
        for n in contatos.keys():
            if n == nome:
                achou = True

        if achou:
            lista_tel = []
            for t in contatos[nome]:
                lista_tel.append(t)
            for t in lista_tel:
                if t == telefone:
                    telefone = input('Digite outro telefone para esse contato, pois esse já existe: ')
                    while telefone == '':
                        print('Você deve associar pelo menos 1 dígito a esse telefone, tente novamente!')
                        telefone = input('Digite um número de telefone para esse contato: ')
            lista_tel.append(telefone)
            contatos[nome] = lista_tel
            print(contatos)
        else:
            print('Esse nome não está cadastrado na lista telefônica!')
            perg = input('Deseja incluí-lo junto ao telefone?[S/N]: ')
            if perg[0].lower() != 'n':
                lista_tel = []
                lista_tel.append(telefone)
                incluiNovoNome(contatos, nome, lista_tel)
            else:
                print('Cadastro cancelado!')
        
    else:
        print('Essa operação não é permitida, devido a lsta telefônica ainda estar vazia')

def excluiTelefone(contatos, nome, telefone):
    achou = False
    if len(contatos) != 0:
        for n in contatos.keys():
            if n == nome:
                achou = True

        if achou:
            if telefone in contatos[nome]:
                conf = input('Deseja mesmo excluir esse número?[S/N]: ')
                if conf[0].lower() != 'n':
                    lista_tel = []
                    if len(contatos[nome]) > 1:
                        for n in contatos[nome]:
                            if n != telefone:
                                lista_tel.append(n)
                        contatos[nome] = lista_tel
                                
                    else:
                        contatos.pop(nome)
                        print('Como esse contato não teria mais nenhum número ele foi excluído')
                    print(contatos)
                else:
                    print('Exclusão cancelada')
            else:
                print('Esse telefone não está no contato dessa pessoa')
        else:
            print('Esse contato não está na lista telefônica')
    else:
        print('Essa operação não é permitida, devido a lsta telefônica ainda estar vazia')

def excluiNome(contatos, nome):
    achou = False
    if len(contatos) != 0:
        for n in contatos.keys():
            achou = True

        if achou:
            contatos.pop(nome)
            print(contatos)
        else:
            print('Esse contato não existe')
    else:
        print('Essa operação não é permitida, devido a lista telefônica ainda estar vazia')
        
def consultaTelefones(contatos, nome):
    achou = False
    if len(contatos) != 0:
        for n in contatos.keys():
            if n == nome:
                achou = True

        if achou:
            print(f'--> Nome do contato: {nome}')
            print('--> Telefones: ', end='')
            for t in contatos[nome]:
                print(t, end=' ')
            print()
        else:
            print('Esse contato não está cadastrado na lista telefônica')
    else:
        print('Essa operação não é permitida, devido a lista telefônica ainda estar vazia')

                    
contatos = {}
menu(contatos)































