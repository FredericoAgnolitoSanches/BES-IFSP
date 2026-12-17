#include <stdio.h>

int main()
{
    float peso1, peso2, peso3;

    printf("Digite o peso da primeira prova: ");
    scanf("%f", &peso1);

    printf("Digite o peso da segunda prova: ");
    scanf("%f", &peso2);

    printf("Digite o peso da terceira prova: ");
    scanf("%f", &peso3);

    float nota1, nota2, nota3;

    printf("Digite a primeira nota do aluno: ");
    scanf("%f", &nota1);

    printf("Digite a segunda nota do aluno: ");
    scanf("%f", &nota2);

    printf("Digite a terceira nota do aluno: ");
    scanf("%f", &nota3);

    float mediaPonderada = (nota1 * peso1 + nota2 * peso2 + nota3 * peso3) / (peso1 + peso2 + peso3);
    printf("A média ponderada do aluno foi %.2f pontos", mediaPonderada);
    
    return 0;
}