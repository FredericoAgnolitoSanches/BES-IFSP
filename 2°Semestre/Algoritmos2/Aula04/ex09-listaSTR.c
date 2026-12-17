#include <stdio.h>
#include <string.h>
#include <ctype.h>

int main(){
    char cidades[10][30];
    setbuf(stdin, NULL);
    for(int i = 0; i < 10; i++){
        printf("Digite o nome de uma cidade para a posição %d do array: ", i + 1);
        fgets(cidades[i], sizeof(cidades[i]), stdin);
        cidades[i][strcspn(cidades[i], "\n")] = '\0';
    }

    char prefixo[30];
    printf("Digite o prefixo que deseja ver as cidades que o contem: ");
    fgets(prefixo, sizeof(prefixo), stdin);
    prefixo[strcspn(prefixo, "\n")] = '\0';

    // faz o len do nome desejado 
    int tamanhoPrefixo = 0;
    for(int i = 0; prefixo[i] != '\0'; i++){
        tamanhoPrefixo++;
    }

    int apareceu = 0;
    for(int i = 0; i < 10; i++){
        int tamanhoCidade = 0;
        for(int j = 0; cidades[i][j] != '\0'; j++){
        tamanhoCidade++;
        }

        if(tamanhoCidade >= tamanhoPrefixo){
            int checagem = 0;
            for(int c = 0; c < tamanhoPrefixo; c++){
                if(cidades[i][c] != prefixo[c]){
                    checagem = -1;
                }
            }
            if(checagem != -1){
                apareceu++;
                printf(" %s\n", cidades[i]);
            }
        }
    }
    if(apareceu == 0){
        printf("Não há nenhuma cidade com esse prefixo");
    }
    return 0;
}