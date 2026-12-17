#include <stdio.h>

#define trabalhadores 10

int main(){
    float salarios[trabalhadores];
    float media = 0;
    for(int i = 0; i < trabalhadores; i++){
        printf("Digite a nota do %d funcionário: ", i+1);
        scanf(" %f", &salarios[i]);
        media += salarios[i];
    }
    media = media / trabalhadores;
    for(int i = 0; i < trabalhadores; i++){
        if(salarios[i] > media){
            salarios[i] *= 1.05;
        }
        else{
            salarios[i] *= 1.1;
        }
        printf("O salário do funcionário %d reajustados será: %.2f\n", i+1, salarios[i]);
    }
    printf("A média salarial dos trabalhadores é de R$%.2f\n", media);
    return 0;
}