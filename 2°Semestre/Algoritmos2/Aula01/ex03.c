#include <stdio.h>

int main()
{
    float peso, altura;
    printf("Digite o peso da pessoa em quilos: ");
    scanf("%f", &peso);
    printf("Digite a altura da pessoa em metros: ");
    scanf("%f", &altura);
    float imc = peso / (altura * altura);
    printf("O IMC dessa pessoa é de %.1f", imc);
    return 0;
}