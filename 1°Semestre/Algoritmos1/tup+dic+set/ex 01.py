def menu(contatos):
    opc = 1
    while 1 <= opc < 6:
        print()
        print('Menu:')
        print('1. Adicionar contato')
        print('2. Exibir contato')
        print('3. Excluir contato')
        print('4. Alterar contato')
        print('5. Sair')
        opc = int(input('Digite qual opção acima deseja realizar: '))
        print()
        if opc == 1:
            email = input('Digite o email que vai ser relacionado a esse contato: ')
            add_contato(contatos, email)
        elif opc == 2:
            email = input('Digite o email do contato que deseja exibir as informações: ')
            exibe_contato(contatos, email)
        elif opc == 3:
            email = input('Digite o email do contato que deseja excluir: ')
            exclui_contato(contatos, email)
        elif opc == 4:
            email = input('Digite o email do contato que deseja alterar: ')
            alterar_contato(contatos, email)
        elif opc == 5:
            print('Programa finalizado')
            
def add_contato(contatos, email):
    achou = False
    if len(contatos) != 0:
        for e in contatos.keys():
            if e == email:
                achou = True
    if not achou:
        lista_valores = []
        nome = input('Digite o nome do contato: ')
        date = input('Digite a data de nascimento da pessoa desse contato: ')
        lista_valores.append(nome)
        lista_valores.append(date)
        esp = input('Digite a especialidade desse contato: ')
        hora = int(input('Digite quanto é a hora que esse contato cobra: '))
        lista_esp = []
        tupla = (esp, hora)
        lista_esp.append(tupla)
        perg = input('Deseja adicionar outra especialidade desse contato?[S/N]: ')
        while perg[0].lower() != 'n':
            esp = input('Digite a especialidade desse contato: ')
            hora = int(input('Digite quanto é a hora que esse contato cobra: '))
            tupla = (esp, hora)
            lista_esp.append(tupla)
            perg = input('Deseja adicionar outra especialidade desse contato?[S/N]: ')
        lista_valores.append(lista_esp)
        contatos[email] = lista_valores
    else:
        print('Esse contato já existe na lista de contatos!')
    print(contatos)

def exibe_contato(contatos, email):
    achou = False
    if len(contatos) != 0:
        for c, v in contatos.items():
           if c == email:
               achou = True
               infos = v
        if achou:
                print('-- Contato --')
                print(f'Nome: {infos[0]}')
                print(f'Data de nascimento: {infos[1]}')
                for e in infos[2]:
                    print(f'Especialidade: {e[0]}')
                    print(f'Hora de trabalho: R${e[1]}')
        else:
            print('Esse contato não está cadastrado na lista')
    else:
        print('A lista de contatos ainda está vazia, adicione um contato primeiro')

def exclui_contato(contatos, email):
    achou = False
    if len(contatos) != 0:
        for c in contatos.keys():
            if c == email:
                achou = True
                contato = c
                
        if achou:
            conf = input('Deseja mesmo excluir esse contato?[S/N]: ')
            if conf[0].lower() != 'n':
                contatos.pop(contato)
                print(contatos)
            else:
                print('Exclusão cancelada')
        else:
            print('Esse contato não está cadastrado!')
    else:
        print('A lista de contatos ainda está vazia')

def alterar_contato(contatos, email):
    achou = False
    if len(contatos) != 0:
        for c in contatos.keys():
            if c == email:
                achou = True
                contato = c
        if achou:
            conf = input('Deseja mesmo alterar esse contato?[S/N]: ')
            if conf[0].lower() != 'n':
                n_nome = input('Digite o novo nome para esse contato: ')
                n_date = input('Digite a nova data de nascimento desse contato: ')
                infos = contatos[contato]
                infos[0] = n_nome
                infos[1] = n_date
                quantas_esp = len(infos[2])
                del infos[2]
                lista_esp = []
                for t in range(quantas_esp):
                    n_esp = input('Digite a nova especialidade desse contato: ')
                    n_hora = int(input('Digite qual é o valor da hora desse contato: '))
                    t_esp = (n_esp, n_hora)
                    lista_esp.append(t_esp)
                infos.append(lista_esp)
                print(contatos)
            else:
                print('Alteração cancelada!')
        else:
            print('Esse contato não está cadastrado!')
    else:
        print('A lista de contatos ainda está vazia, cadastre algum contato!')
                
        
contatos = {}
menu(contatos)



























