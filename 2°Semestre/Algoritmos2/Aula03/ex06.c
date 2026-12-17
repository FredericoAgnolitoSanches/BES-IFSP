#include <stdio.h>

int main(){
    int matriz[2][2];
    for(int i = 0; i < 2; i++){
        for(int j = 0; j < 2; j++){
            printf("Digite o valor para a posição [%d][%d] da matriz: ", i, j);
            scanf("%d", &matriz[i][j]);
        }
    }

    int maior = matriz[0][0];
    for(int i = 0; i < 2; i++){
        for(int j = 0; j < 2; j++){
            if(maior < matriz[i][j]){
                maior = matriz[i][j];
            }
        }
    }
    for(int i = 0; i < 2; i++){
        for(int j = 0; j < 2; j++){
            matriz[i][j] *= maior;
        }
    }
    
    for(int i = 0; i < 2; i++){
        for(int j = 0; j < 2; j++){
            printf("%3d", matriz[i][j]);
        }
        printf("\n");
    }
    return 0;
}