#include <stdio.h>
#include <string.h>
#include <ctype.h>

int main(){
    char nomes[10][30];
    for(int i = 0; i < 10; i++){
        printf("Digite um nome para a posição %d do array: ", i + 1);
        fgets(nomes[i], sizeof(nomes[i]), stdin);
        if(strchr(nomes[i], '\n') == NULL){
            int k;
            while((k = getchar()) != '\n' && k != EOF);
        }
        nomes[i][strcspn(nomes[i], "\n")] = '\0';
    }

    char nomeDesejado[30];
    printf("Digite o nome que deseja verificar se existe no array: ");
    fgets(nomeDesejado, sizeof(nomeDesejado), stdin);
    if(strchr(nomeDesejado, '\n') == NULL){
        int k;
        while((k = getchar()) != '\n' && k != EOF);
    }
    nomeDesejado[strcspn(nomeDesejado, "\n")] = '\0';

    // faz o len do nome desejado 
    int tamanhoDesejado = 0;
    for(int i = 0; nomeDesejado[i] != '\0'; i++){
        tamanhoDesejado++;
    }

    //laco para varrer cada nome do array nomes
    for(int i = 0; i < 10; i++){
        // faz o len de cada nome do array nomes
        int tamanhoCada = 0;
        for(int j = 0; nomes[i][j] != '\0'; j++){
            tamanhoCada++;
        }
        
        // verufuca se os tamanhos são difs se sim ja sai
        int checagem = 2;
        if(tamanhoCada != tamanhoDesejado){
            continue;
        }
        else{
            // vai fazer o percorrimento por cada letra do nome desejado e o do array que tem mesmo tamanho e verifica se todos são iguais
            for(int c = 0; c < tamanhoDesejado; c++){
                if(nomes[i][c] != nomeDesejado[c]){
                    checagem = -1;
                    break;
                }
            }
        }
        if(checagem != -1){
            printf("O nome desejado está na %d° posição\n", i);
            break;
        }
        else{
            printf("Esse nome não está na lista\n");
        }
        

    }
    return 0;
}