/* Estruturas de decisão:
#condição com IF/ELSE IF/ELSE
if(condicao) {
    o que acontecerá se a condição for VERDADEIRA;
}
OBS: se for apenas uma ação dentro do IF não precisa colchete, mas melhor usar {};
else if() {
    comandos executados se a condição for VERDADEIRA

}
OBS: Usamos else if quando tem se múltiplas condições encadeadas
else{
    comandos executados se a condição for FALSA    
}

-=-=-=--=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=

#operador ternário
<expressaoLogica> ? comandoSeVerdadeiro : comandoSeFalsa
isso seria um IF e ELSE em uma linha

-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=

#switch-case
switch(variável) {
    case valor_1:
        comandos...
        break;
    case valor_2:
        comandos...
        break;
    default:
        comandos...
        break;
}
OBS: default é executado caso nenhuma outra for atendida
OBS: conteúdo do case tem que ser obrigatóriamente um INTEIRO LITERAL ou um CHAR que tbm é int
EXEMPLO dif de case:
    switch(nota){
        case 'A':
        case 'B':
        case 'C':
            printf("Aprovado\n");
            break;
        case 'D':
            printf("Recuperação\n");
            break;
        default:
            printf("Nota inválida\n");
            break;    
    }

++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++

#Estruturas de Repetição
while(condição){
    comandos repetidos enquanto a condição for True
}

-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=

do{
    comandos repetidos enquanto a condição for verdadeira
} while (condição);
OBS: diferença é que com o DO ele entra no DO mesmo a condição não sendo verdadeira,
e depois repete se a condição for verdadeira

-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=

for(inicialização; condição; incremento) {
    comandos repetidos enquanto a condição for verdadeira
}

-=-=-=-=-=-=-=-=-=-=-=-=-=-=--=-=-==-=-=-=-=--=-=-=-=-=-=-=-
#Controle de fluxo dentro de Loops
break: interrompe o Loop e sai dele imediatamente
continue: pula o restante do código do loop atual e vai direto para a proxima repeticao

*/
