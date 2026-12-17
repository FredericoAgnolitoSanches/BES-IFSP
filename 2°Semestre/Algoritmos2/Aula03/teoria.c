/* VETORES
Sintaxe:
    tipoDoVetor nome[tamanhoDoVetor];
    OBS: ao inicializar um vetor os espaços ficam ocupados com lixo de memória

Exemplo:
    int idades[3] = {18, 25, 32};
    int idades[] = {10, 20, 30}; --> tamanho 3 implícito
    int dados[5] = {1, 2}; {1, 2, 0, 0, 0}

---------------------------------------------------------------------

Acessos aos elementos:
    float notas[10];
    notas[2] = 9.5;
    printf("Nota 3 do aluno: %.2f", notas[2]);

    int v[5] = {10, 20, 30, 40, 50};
    for(int i = 0; i < 5; i++){
            printf("%d\n", v[i]);
        }

---------------------------------------------------------------------

Tamanho de um tipo de dado:
    int tamanho = sizeof(vetor) / sizeof(vetor[0]);
    SIZEOF mostra a quantidade de BYTES do tipo, então esse é o length do C

---------------------------------------------------------------------

Percurso:
    int v[5];
    for(int i = 0; i < 5; i++){
        printf("Digite o valor do %d elemento\n", i+1);
        scanf("%d", &v[i]);
    }
    for(int i = 0; i < 5; i++){
        printf("%d\n", v[i]);
    }

-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=

MATRIZES
Sintaxe:
    tipo nome[dim1][dim2]...[dimN];
    
------------------------------------------------------------------

Declaração/Inicialização:
    float notas[3][10]; --> 3 linhas x 10 colunas
    int matriz[5][7][3] --> matriz tridimensional
    int matriz[3][3] = {
        {1, 2, 3},
        {4, 5, 6},
        {7, 8, 9}
    }

    int matriz[2][3][4] = {
        {
            {1, 2, 3, 4},
            {5, 6, 7, 8},
            {9, 10, 11, 12}
        },
        {
            {13, 14, 15, 16},
            {17, 18, 19, 20}.
            {21, 22, 23, 24}
        }
    }

    int matriz[3][3] = {0}; --> vai zerar todos os valores
    int matriz[][2] = {1, 2, 3, 4, 5, 6} --> matriz 3x2

------------------------------------------------------------------

Percurso:
    int matriz[3][4] = {{1, 2, 3, 4}, {5, 6, 7, 8}, {9, 10, 11, 12}};
    printf("Elementos matriz:\n");
    for(int i = 0; i < 3; i++){
        for(int j = 0; j < 4; j++){
            printf("%3d ", matriz[i][j]);
        }
        printf("\n");
    }
    Leitura de matriz:
        int matriz[2][3];

        for(int i = 0; i < 2; i++){
            for(int j = 0; j < 3; j++){
                scanf("%d", &matriz[i][j][k]);
            }
        }
*/

