#include <stdio.h>

int main(){
    float chico = 1.5, ze = 1.1;
    int anos = 0;

    while(chico > ze) {
        chico += 0.02;
        ze += 0.03;
        anos++;
    }
    printf("Após %d anos, Zé ultrapassará a altura de Chico, Zé = %f -- Chico = %f", anos, ze, chico);
    return 0;
}