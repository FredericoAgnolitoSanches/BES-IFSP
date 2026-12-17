#include <stdio.h>

int main(){
    int vetor[6] = {1, 2, 3, 4, 5, 6}, temp = 0;
    for(int i = 0; i < 6; i++){
        if(i < 3){    
            temp = vetor[i];
            vetor[i] = vetor[5 - i];
            vetor[5 - i] = temp;
        }
        printf("%d ", vetor[i]);
    }
    return 0;
}