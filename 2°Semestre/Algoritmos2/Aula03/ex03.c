#include <stdio.h>

int main(){
    int vetorA[5] = {3, 5, 7, 8, 8}, vetorB[5] = {7, 8, 3, 10, 20};
    for(int i = 0; i < 5; i++){
        for(int j = 0; j < 5; j++){
            if(vetorA[i] == vetorB[j]){
                printf("%d ", vetorA[i]);
                break;
            }
        }
    }
    return 0;
}