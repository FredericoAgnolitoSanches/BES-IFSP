#include <stdio.h>

int main(){
    int matriz[5][4] = {
        {1,  2,  3,  4},
        {5,  6,  7,  8},
        {9, 10, 11, 12},
        {13, 14, 15, 16},
        {17, 18, 19, 20}
    };
    
    for(int i = 0; i < 5; i++){
        for(int j = 0; j < 4; j++){
            if(i == 1){
                int temp = matriz[i][j];
                matriz[i][j] = matriz[4][j];
                matriz[4][j] = temp;
            }
        }
    }

    for(int j = 0; j < 4; j++){
        for(int i = 0; i < 5; i++){
            if(j == 0){
                int temp = matriz[i][j];
                matriz[i][j] = matriz[i][3];
                matriz[i][3] = temp;
            }
        }
    }
    
    for(int i = 0; i < 5; i++){
        for(int j = 0; j < 4; j++){
            printf("%3d", matriz[i][j]);
        }
        printf("\n");
    }
    return 0;
}