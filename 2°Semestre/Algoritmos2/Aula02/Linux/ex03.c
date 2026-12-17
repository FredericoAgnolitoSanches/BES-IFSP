#include <stdio.h>

int main() {
    int a, b, c;
    printf("Digite um valor para o lado A de um triângulo: ");
    scanf("%d", &a);

    printf("Digite um valor para o lado B desse triângulo: ");
    scanf("%d", &b);

    printf("Digite um valor para o lado C desse triângulo: ");
    scanf("%d", &c);

    if((a + b) > c && (a + c) > b && (b + c) > a) {
        if(a == b && a == c) {
            printf("Esse triângulo é classificado como EQUILÁTERO");
        } 
        else if(a != b && a != c && b != c) {
            printf("Esse triângulo é classificado como ESCALENO");
        } 
        else {
            printf("Esse triângulo é classificado como ISÓCELES");
        }
    }
    else{
        printf("Esse trângulo não existe");
    }
    return 0;
}