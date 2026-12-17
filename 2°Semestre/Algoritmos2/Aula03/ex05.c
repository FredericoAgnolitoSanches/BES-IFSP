#include <stdio.h>

int main(){
    int matriz[4][3];
    for(int i = 0; i < 4; i++){
        int contPares = 0;
        for(int j = 0; j < 3; j++){
            printf("Digite um valor para a posição [%d][%d] da matriz 4x3: ", i, j);
            scanf("%d", &matriz[i][j]);
            if(matriz[i][j] % 2 == 0){
                contPares++;
            }
        }
        printf("A quantidade de pares na %d° linha é: %d\n", i, contPares);
    }

    for(int j = 0; j < 3; j++){
        int somaCol = 0;
        for(int i = 0; i < 4; i++){
            somaCol += matriz[i][j];
        }
        float media = (float) somaCol / 4;
        printf("A média dos valores da %d° coluna é: %.2f\n", j, media);
    }
    return 0;
}