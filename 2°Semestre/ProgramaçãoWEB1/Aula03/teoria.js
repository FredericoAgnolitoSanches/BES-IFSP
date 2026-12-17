/* Função .map
const entrada = [1, 2, 3, 4, 5];

function operar(val) {
    return val * 2;
}

const saida = entrada.map((v) => v*2); // --> cria uma lista com os valores da lista de entrada só que dobrados
// const saida = entrada
function operar(val, index, vetor) {.map(operar); o map preenche automaticamente os parametros da funcao


for(let i = 0; i < entrada.length; i++){
    saida.push(operar(entrada[i], i, entrada));
}

function operar(val, index, vetor) {
console.log(saida);

-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=--

Função .filter
const entrada = [1, 2, 3, 4, 5];
//const saida = [];

function operar(val, index, vetor) {
    if(val % 2 == 0){
        return true;
    }
        return false;
}

const saida = entrada.filter(operar); // --> a saida da funcção sempre deve ser true or false
//for(let i = 0; i < entrada.length; i++){
//    if(operar(entrada[i])){
//        saida.push(entrada[i]);
//    }
//}

console.log(saida);

-=--=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=

Função .reduce
- obter um único valor a partir de todos os valores de um vetor, exemplo média
reduce(function(acumulador, valor[,indice[, vetor]]) [, inicio])

const entrada = [1, 2, 3, 4, 5];

function operar(acumulador, valor){
    return acumulador + valor;
}

const saida = entrada.reduce(operar, 0) --> zero é o valor inicial do acumulador, e pode ser omitido

-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=

Objetos em JavaScript
const aluno = {
    chave : valor,
    nome : "Fred",
    cidades : ["Sertãozinho", "São Carlos"],
    idade : 18,
    anoConclusaoSuperior : 2029,
    esposa : {
        nome : "Maria Júlia",
        idade : 18
    },
    pets : [
        {
            nome : "Amora",
            tipo : "Cadela"
        }
    ]
};
nomeDoObj.chaveQueDesejaAcessar[indiceDoArray].OutraChave;
aluno.pets[0].nome;
aluno["pets"][0]["nome"];
aluno["ano conclusao ensino medio"];
aluno.nota = 10;
delete aluno.nota;
for(let info in aluno){
    console.log(info); --> mostra cada chave do objeto
}
if("aprovado" in aluno){
    console.log(aluno.aprovado); --> se tem ou nao a chave naquele obj
}

OBJETO PARA STRING
let string = JSON.stringify(aluno);
console.log(string);

STRING PARA OBJETO
let objeto = JSON.parse(string);
console.log(objeto);
*/