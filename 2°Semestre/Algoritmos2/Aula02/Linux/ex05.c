#include <stdio.h>

int main() {
    float X, V1, V2, P;

    printf("Digite a distância máxima para cobrar V1: ");
    scanf("%f", &X);

    printf("Digite o preço cobrado(por km) por viagens até %.1f km: ",X);
    scanf("%f", &V1);

    printf("Digite o preço cobrado(por km) para viagens acima de %.1f km: ", X);
    scanf("%f", &V2);

    printf("Digite o total de quilometros percorridos na viagem: ");
    scanf("%f", &P);

    float totalGasto;
    if(P <= X) {
        totalGasto = V1 * P;
        printf("O gasto com a viagem foi de R$%f", totalGasto);
    }
    else{
        totalGasto = V2 * P;
        printf("O gasto com a viagem foi de R$%f", totalGasto);
    }
    return 0;
}