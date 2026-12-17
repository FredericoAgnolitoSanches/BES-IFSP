#include <stdio.h>

int main(){
    int matriz[3][2] = {
        {1, 2},
        {3, 4},
        {5, 6}
    };

    int matrizTransposta[2][3];

    for(int i = 0; i < 2; i++){
        for(int j = 0; j < 3; j++){
            matrizTransposta[i][j] = matriz[j][i];
        }
    }

    for(int i = 0; i < 2; i++){
        for(int j = 0; j < 3; j++){
            printf("%3d", matrizTransposta[i][j]);
        }
        printf("\n");
    }
    return 0;
}