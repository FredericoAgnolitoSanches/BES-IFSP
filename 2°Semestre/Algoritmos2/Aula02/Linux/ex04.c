#include <stdio.h>

int main() {
    float peso, altura;

    printf("Digite o peso de um indivíduo(em quilos): ");
    scanf("%f", &peso);

    printf("Digite a altura desse indivíduo(em metros): ");
    scanf("%f", &altura);

    float IMC = peso / (altura * altura);
    if(IMC <= 18.5) {
        printf("Abaixo do peso");
    }
    else if(IMC >= 18.6 && IMC <= 24.9) {
        printf("Peso normal");
    }
    else if (IMC >= 25 && IMC <= 29.9){
        printf("Acima do peso");
    }
    else if(IMC >= 30 && IMC <= 34.9) {
        printf("Obesidade 1");
    }
    else if(IMC >= 35 && IMC <= 39.9) {
        printf("Obesidade 2");
    }
    else {
        printf("Obesidade 3");
    }
    return 0;
}