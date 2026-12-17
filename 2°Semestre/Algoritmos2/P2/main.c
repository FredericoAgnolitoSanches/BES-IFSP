#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define ARQUIVO "turma.txt"

typedef struct{
    char prontuario[100];
    char nome[100];
    float ira;
} infosAluno;

typedef struct{
    infosAluno *alunos;
    int quantidade;
} Sala;

void inicializarTurma(Sala *turma);
int carregarDados(Sala *turma);
int cadastrarAluno(Sala *turma, infosAluno *aluno);
void listaAlunos(Sala *turma);
void ordenarPorIra(Sala *turma);

int main(){


    return 0;
}

void inicializarTurma(Sala *turma){
    turma->alunos = NULL;
    turma->quantidade = 0;
}

int carregarDados(Sala *turma){
    inicializarTurma(turma);

    FILE *arq = fopen(ARQUIVO, "rw");
    if(arq == NULL){
        return 1;
    }

    int quantidade;
    if(fread(&quantidade, sizeof(int), 1, arq) != 1 || quantidade < 0){
        fclose(arq);
        return 1;
    }

    if(quantidade > 0){
        infosAluno *alunos = (infosAluno*)malloc(sizeof(infosAluno) * quantidade);
        if(alunos == NULL){
            fclose(arq);
            return 1;
        }

        if(fread(alunos, sizeof(infosAluno), quantidade, arq) != quantidade){
            free(alunos);
            fclose(arq);
            return 1;
        }

        turma->alunos = alunos;
        turma->quantidade = quantidade;
    }
    fclose(arq);
    return 0;
}

int cadastrarAluno(Sala *turma, infosAluno *aluno){
    infosAluno *temp = realloc(turma->alunos, sizeof(infosAluno) * (turma->quantidade + 1));
    if(temp == NULL){
        return 1;
    }

    turma->alunos = temp;
    turma->alunos[turma->quantidade] = *aluno;
    turma->quantidade++;

    return 0;
}

void listaAlunos(Sala *turma){
    if(turma->quantidade == 0){
        printf("Não há nenhum aluno cadastrado!\n");
        return;
    }

    printf("-=-=- Alunos -=-=-\n");
    for(int i = 0; i < turma->quantidade; i++){
        printf("--> Nome: %s\n", turma->alunos[i].nome);
        printf("--> Prontuário: %s\n", turma->alunos[i].prontuario);
        printf("--> IRA: %f\n", turma->alunos[i].ira);
        printf("\n");
    }
}

void ordenarPorIra(Sala *turma){
    for(int i = 0; i < turma->quantidade - 1; i++){
        int trocou = 0;
        for(int j = 0; j < turma->quantidade - i - 1; i++){
            if(turma->alunos[j].ira > turma->alunos[j + 1].ira){
                infosAluno temp = turma->alunos[j];
                turma->alunos[j] = turma->alunos[j + 1];
                turma->alunos[j + 1] = temp;
                trocou = 1;
            }
        }
        if(trocou == 0){
            break;
        }
    }
}


