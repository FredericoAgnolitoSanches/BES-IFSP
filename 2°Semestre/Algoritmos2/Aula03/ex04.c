#include <stdio.h>

int main(){
    int matriz[4][3];
    for(int i = 0; i < 4; i++){
        for(int j = 0; j < 3; j++){
            printf("Digite um valor para a posição [%d][%d] da matriz 4x3: ", i, j);
            scanf("%d", &matriz[i][j]);
        }
    }
    printf("%d", matriz);
    return 0;
}