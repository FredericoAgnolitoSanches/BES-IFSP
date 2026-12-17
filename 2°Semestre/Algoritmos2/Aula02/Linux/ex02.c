#include <stdio.h>

int main() {
    int dia1, mes1, ano1;
    printf("Digite o dia de uma data: ");
    scanf("%d", &dia1);

    printf("Digite o mês dessa data: ");
    scanf("%d", &mes1);

    printf("Digite o ano dessa data: ");
    scanf("%d", &ano1);

    int dia2, mes2, ano2;
    printf("Digite o dia de uma outra data: ");
    scanf("%d", &dia2);

    printf("Digite o mês dessa data: ");
    scanf("%d", &mes2);

    printf("Digite o ano dessa data: ");
    scanf("%d", &ano2);

    if (ano1 < ano2) {
        printf("Data mais nova: %d/%d/%d", dia2, mes2, ano2);
    } else if (ano1 > ano2) {
        printf("Data mais nova: %d/%d/%d", dia1, mes1, ano1);
    } else {
        if(mes1 < mes2) {
            printf("Data mais nova: %d/%d/%d", dia2, mes2, ano2);
        } else if(mes1 > mes2) {
            printf("Data mais nova: %d/%d/%d", dia1, mes1, ano1);
        } else {
            if(dia1 < dia2) {
                printf("Data mais nova: %d/%d/%d", dia2, mes2, ano2);
            } else if(dia1 > dia2) {
                printf("Data mais nova: %d/%d/%d", dia1, mes1, ano1);
            } else {
                printf("As datas são iguais");
            }
        }
    }
    return 0;
}