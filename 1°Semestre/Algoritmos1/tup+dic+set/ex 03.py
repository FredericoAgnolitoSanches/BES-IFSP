def tradutor(dicionario, frase):
    lista = []
    IGNORE = ' ,.!@#$%&*+=_-'
    palavra = ''
    for c in range(len(frase)):
        if frase[c] not in IGNORE:
            palavra += frase[c]
            if c == len(frase) - 1:
                lista.append(palavra)
        else:
            lista.append(palavra)
            palavra = ''
    frase_traduzida = ''
    print(lista)
    for p in lista:
        for i in dicionario.keys():
            if p.lower() == i:
                palavra = dicionario[i]
                frase_traduzida += palavra + ' '
    print(frase_traduzida)
            

dicionario= {
    'sir': 'matey',
    'hotel': 'fleabag inn',
    'student': 'swabbie',
    'boy': 'matey',
    'madam': 'proud beauty',
    'professor': 'foul blaggart',
    'restaurant': 'galley',
    'your': 'yer',
    'excuse': 'arr',
    'students': 'swabbies',
    'are': 'be',
    'lawyer': 'foul blaggart',
    'the': "th'",
    'restroom': 'head',
    'my': 'me',
    'hello': 'avast',
    'is': 'be',
    'man': 'matey'
    }
frase = 'Hello my professor is your student'
tradutor(dicionario, frase)
