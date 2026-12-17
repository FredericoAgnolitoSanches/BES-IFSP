#include <stdio.h>

int main()
{
    float base, altura;
    printf("Digite quantos metros tem a base do retângulo: ");
    scanf("%f", &base);
    printf("Digite quantos metros têm a altura do retângulo: ");
    scanf("%f", &altura);
    float area;
    area = base * altura;
    printf("A área do seu retângulo é de %.1f metros quadrados", area);
    return 0;
}