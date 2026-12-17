#include <stdio.h>

typedef struct {
    char placa[10];
    char marca[20];
    char modelo[20];
    int anoFabricacao;
} Carro;

int main(){
    Carro carroRegistrado;
    
    printf("Digite a placa do carro: ");
    fgets(carroRegistrado.placa, sizeof(carroRegistrado.placa), stdin);

    printf("Digite a marca do carro: ");
    fgets(carroRegistrado.marca, sizeof(carroRegistrado.marca), stdin);

    printf("Digite o modelo do carro: ");
    fgets(carroRegistrado.modelo, sizeof(carroRegistrado.modelo), stdin);

    printf("Digite o ano de fabricacao do carro: ");
    scanf("%d", &carroRegistrado.anoFabricacao);

    printf("Placa: %s", carroRegistrado.placa);
    printf("Marca: %s", carroRegistrado.marca);
    printf("Modelo: %s", carroRegistrado.modelo);
    printf("Ano de fabricacao: %d", carroRegistrado.anoFabricacao);
}