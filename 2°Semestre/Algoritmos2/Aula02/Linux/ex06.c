#include <stdio.h>

int main() {
    int saque, notas100 = 0, notas50 = 0, notas20 = 0, notas10 = 0, notas5 = 0, notas2 = 0;
    printf("Digite o tanto de dinheiro que deseja sacar: ");
    scanf("%d", &saque);

    while(saque > 1) {
        if(saque >= 100) {
            saque -= 100;
            notas100++;
        }
        else if(saque >= 50){
            saque -= 50;
            notas50++;
        }
        else if(saque >= 20){
            saque -= 20;
            notas20++;
        }
        else if(saque >= 10){
            saque -= 10;
            notas10++;
        }
        else if(saque == 5 || saque == 7 || saque == 9){
            saque -= 5;
            notas5++;
        }
        else if(saque >= 2){
            saque -=2;
            notas2++;
        }
    }
    printf("Notas 100: %d\n",notas100);
    printf("Notas 50: %d\n",notas50);
    printf("Notas 20: %d\n",notas20);
    printf("Notas 10: %d\n", notas10);
    printf("Notas 5: %d\n", notas5);
    printf("Notas 2: %d\n", notas2);
    if(saque == 1){
        printf("Não foi possível sacar o dinheiro completo, sobra de 1 real");
    }
    return 0;
}