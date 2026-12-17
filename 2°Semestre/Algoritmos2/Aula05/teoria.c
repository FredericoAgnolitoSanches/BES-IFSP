/*STRUCT
DEFINIÇÃO:
    struct nomeDaStruct {
        tipo1 campo1;
        tipo2 campo2;
        ...
    }
    
    struct Aluno {
        char nome[50];
        int idade;
        float media;
    };

CRIAR VARIÁVEIS DO TIPO STRUCT
    int main(){
        struct Aluno a1;
        return 0;
    }

TYPEDEF DA UM APELIDO PARA TIPOS DE DADOS
    struct Aluno {
        char nome[50];
        int idade;
        float media;
    };

    typedef struct Aluno Aluno;

    OUUU
    
    typedef  struct {
        char nome[50];
        int idade;
        float media;
    }Aluno; --> isso é o apelido da struc
    int main(){
        Aluno a1;
        return 0;
    }

INCICIALIZAÇÃO
    int main(){
        Aluno a1 = {"Joaquim", 20, 8.5};
        Aluno a2 = {.nome="Joaquim", .idade=20, .media=8.5}; --> aqui não importa ordem que colocar os campos
        Alunos a3 = {.nome="Joaquim"}; --> preenche o resto com 0
    }
    
    Aluno a1;
    strcpy(a1.nome, "Joaquim");
    a1.idade = 20;
    a1.media = 8.5;

    printf("Nome: %s", a1.nome);
    return 0;

ATRIBUICAO VIA TECLADO
    Aluno a1;
    printf("Digite um nome: ");
    fgets(a1.nome, sizeof(a1.nome), stdin);
    a1.nome[strcspn(a1.nome, "\n")] = '\0';

    printf("IDade: ");
    scanf(" %d", &a1.idade);

    printf("Média: ");
    scanf(" %f", &a1.media);

    return 0;

ATRIBUICAO DIRETA
    Aluno a1 = {"Joaquim", 20, 8.5};
    Aluno a2 = a1;
    printf("%s", a2.nome); --> Joaquim
    return 0;

    CUIDADO: se mexer em a1 nao vai mudar nada em a2.

ARRAY DENTRO DE STRUCTS
    typedef struct Aluno{
        char nome[50];
        int idade;
        float notas[3];
    }Aluno;
    int main(){
        Aluno a1 = {"Joaquim", 20, {9.5, 8.5, 7.5}};
        Aluno a2 = {.nome="Maria", .idade=20, .notas={8.5, 9.8, 9.5}};
        Aluno a3 = {.nome="João"}; // restante fica com 0
        Aluno a4 = {"Ana"}; // restante fica com 0 também
        return 0;

        Aluno a5;
        strcpy(a1.nome, “Ana”);
        a5.idade = 21;
        a5.notas[0] = 9.0;
        a5.notas[1] = 9.0;
        a5.notas[2] = 8.5;

        Aluno a1;
        printf("Digite o nome: ");
        fgets(a1.nome, sizeof(a1.nome), stdin);
        a1.nome[strcspn(a1.nome, "\n")] = ‘\0’;

        printf("Digite a idade: ");
        scanf("%d", &a1.idade);

        for(int i = 0; i < 3; i++) {
            printf("Digite a nota %d: ", i + 1);
            scanf("%f", &a1.notas[i]);
        }
    }

ARRAY DE STRUCTS
    typedef struct {
        char nome[50];
        int idade;
        float notas[3];
    }Aluno;
    int main(){
        Aluno alunos[10];
        strcpy(alunos[0].nome, “Ana”);
        alunos[0].idade = 21;
        alunos[0].notas[0] = 9.0;
        alunos[0].notas[1] = 9.0;
        alunos[0].notas[2] = 8.5;
        return 0;

        for(int i = 0; i < 10; i++){
            printf("\n Cadastro do Aluno %d \n", i + 1);
            printf("Nome: ");
            fgets(alunos[i].nome, sizeof(alunos[i].nome), stdin);
            alunos[i].nome[strcspn(alunos[i].nome, "\n")] = '\0';

            printf("Idade: ");
            scanf("%d", &alunos[i].idade);

            for (j = 0; j < 3; j++) {
                printf("Nota %d: ", j + 1);
                scanf("%f", &alunos[i].notas[j]);
            }
            while (getchar() != '\n'); // Limpeza de buffer
        }
        return 0;
    }

STRUCT ANINHADA
    typedef struct {
        char nome[50];
        char sigla[10];
        char modalidade[20];
    } Curso;

    typedef struct {
        char nome[50];
        int idade;
        float notas[3];
        Curso curso;
    } Aluno;

    Curso c1 = {"Ciencia da computacao", "BCC", "Presencial"};
    Aluno a1 = {
        "Maria",
        20,
        {8.5, 7.8, 9.2},
        {"Ciência da Computação", "BCC", "Presencial"},
        c1
    };
    
    CUIDADO: AO ALTERAR O C1 ELE NAO VAI ALTERAR O A1.CURSO
*/