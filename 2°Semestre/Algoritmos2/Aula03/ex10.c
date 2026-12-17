#include <stdio.h>

int main(){
    int matriz[3][3] = {
        {1, 4, 5},
        {4, 2, 6},
        {12, 6, 3}
    };

    int contChecagem = 0;
    for(int i = 0; i < 3; i++){
        for(int j = 0; j < 3; j++){
            if(matriz[i][j] == matriz[j][i]){
                contChecagem++;
            }
        }
    }
    printf("%d", contChecagem);
    if(contChecagem == 9){
        printf("É uma matriz simétrica");
    }
    else{
        printf("Não é uma matriz simétrica!");
    }
    return 0;
}