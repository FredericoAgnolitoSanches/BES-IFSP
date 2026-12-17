#include <stdio.h>

int main(){
    int num;
    printf("Digite um número e irei verificar se é ou não primo: ");
    scanf("%d", &num);

    int checagem = 0;
    for(int i = 1; i < num; i++){
        if(num % i == 0){
            checagem += 1
        }
    }
    if(checagem == 2){
        printf("O número %d é primo!", num);
    } else{
        printf("O número %d não é primo!", num);
    }
    return 0;
}