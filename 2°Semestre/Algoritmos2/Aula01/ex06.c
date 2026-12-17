#include <stdio.h>

#define PI 3.14159

int main()
{
    float raio;
    printf("Digite o raio da esfera: ");
    scanf("%f", &raio);

    float area = 4 * PI * (raio * raio);
    float volume = (4 / 3) * PI * (raio * raio * raio);
    printf("A área da esfera é : %.1f metros quadrados\n", area);
    printf("O volume da esfera é: %.1f metros cúbicos", volume);
    return 0;
}