#include <stdio.h>
// gcc nome.c -o nomeExecutavel -lm
// ./nomeExecutavel para executar o programa com o MATH
int main()
{
    float salario, reajuste;

    printf("Digite o salário do funcionário: ");
    scanf("%f", &salario);

    printf("Digite qual vai ser o reajuste no salário do funcionário: ");
    scanf("%f", &reajuste);

    float reajustado = salario * (1 + reajuste);
    printf("O salário reajustado será: R$%.1f", reajustado);
    return 0;
}