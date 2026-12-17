#include <stdio.h>

int main(){
    int vetor[10] = {1, 2, 2, 3, 4, 3, 10, 11, 3, 9}, tam = 10;
    /*
    for(int i = 0; i < 10; i++){
        printf("Digite o %d valor para esse vetor: ", i + 1);
        scanf("%d", &vetor[i]);
    }
    */
    for(int i = 0; i < 9; i++){
        for(int j = i + 1; j < 10; j++){
            if(vetor[i] == vetor[j]){
                tam--;
                for(int c = j; c < 9; c++){
                    vetor[c] = vetor[c + 1];
                }
            }
        }
    }
    for(int i = 0; i < tam; i++){
        printf(" %d ", vetor[i]);
    }
    
    return 0;
}