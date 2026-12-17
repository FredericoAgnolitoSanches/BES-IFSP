def alunosDif(emprestimos):
    lista = []
    for livro in emprestimos.keys():
        for al in emprestimos[livro]:
            if al not in lista:
                lista.append(al)

    return lista

def doisEmpr(emprestimos):
    listaAlunos = alunosDif(emprestimos)
    set_alunos = set(listaAlunos)
    respAlunos = []
    for a in set_alunos:
        cont = 0
        for alunos in emprestimos.values():
            if a in alunos:
                cont += 1
        if cont >= 2:
            respAlunos.append(a)
    return respAlunos

def todosEmpr(emprestimos):
    listaAlunos = alunosDif(emprestimos)
    set_alunos = set(listaAlunos)
    respAlunos = []
    for a in set_alunos:
        cont = 0
        for alunos in emprestimos.values():
            if a in alunos:
                cont += 1
        if cont == 4:
            respAlunos.append(a)
    return respAlunos

def livroMais(emprestimos):
    maior = 0
    livroMaior = ''
    for l, a in emprestimos.items():
        if maior < len(a):
            maior = len(a)
            livroMaior = l
    return livroMaior
            
emprestimos = {
 "L001": [10, 15, 20, 25, 30],
 "L002": [15, 20, 35, 40],
 "L003": [10, 20, 25, 45],
 "L004": [15, 30, 35, 50]
}

def criaDic(emprestimos):
    livrosAluno = {}
    listaAlunos = alunosDif(emprestimos)
    set_alunos = set(listaAlunos)
    for aluno in set_alunos:
        conjLivros = []
        for l, a in emprestimos.items():
            if aluno in a:
                conjLivros.append(l)
        livrosAluno[aluno] = set(conjLivros)
    return livrosAluno

print(f'O total de alunos diferente que fizeram empréstimos foi {len(alunosDif(emprestimos))} alunos')

print(f'Os alunos que pegaram pelo menos 2 livros foram {doisEmpr(emprestimos)} ')
respTodosEmpr = todosEmpr(emprestimos)
if respTodosEmpr != []:
    print(f'Os alunos que fizeram empréstimo de todos os livros foram {respTodosEmpr}')
else:
    print('Nenhum aluno fez o empréstimo de todos os livros')

print(f'O livro que mais teve leitores diferente foi o livro {livroMais(emprestimos)}')
print(f'O dicionário com o código de cada aluno e os livros que ele fez o empréstimo é : {criaDic(emprestimos)}')







