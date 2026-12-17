#include <stdio.h>

int main()
{
    float Fahrenheit;
    printf("Digite a temperatura em Fahrenheit que será convertida para Celsius: ");
    scanf("%f", &Fahrenheit);
    float Celsius;
    Celsius = (Fahrenheit - 32) * 5 / 9;
    printf("Isso corresponde à %.2f graus Celsius", Celsius);
    return 0;
}