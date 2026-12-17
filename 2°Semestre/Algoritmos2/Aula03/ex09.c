#include <stdio.h>

int main(){
    int matriz[4][4] = {
        {1, 0, 0, 0},
        {0, 1, 0, 0},
        {0, 0, 1, 0},
        {1, 0, 0, 1}
    };
    int contPrinc = 0, cont1 = 0, cont2 = 0;
    for(int i = 0; i < 4; i++){
        for(int j = 0; j < 4; j++){
            if(i == j && matriz[i][j] == 1){
                contPrinc++;
            }
            if(i > j && matriz[i][j] == 0){
                cont1++;
            }
            if(i < j && matriz[i][j] == 0){
                cont2++;
            }
        }
    }
    if(contPrinc == 4 && cont1 == 6 && cont2 == 6){
        printf("True");
    }
    else{
        printf("False");
    }
    return 0;
}