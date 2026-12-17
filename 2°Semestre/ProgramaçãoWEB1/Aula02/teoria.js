/*---> Funções
SINTAXE:
function nomeDaFuncao(parametros) {
    return algo;
}
=================================================
EXEMPLO
function cToF(celsius) {
    let fahr = ((9/5) * celsius) + 32;
    return fahr;
}
console.log(cToF(38));
=================================================
EXEMPLO
let fToC(fahr) {
    return (fahr - 32) * (5 / 9);
}
=================================================
EXEMPLO
function imprime(mensagem, ...parametros){
    console.log(parametros);

    for(let i = 0; i < parametros.length; i++){
        console.log(parametros[i]);
    }
}

imprime("essas são as primeiras letras", "a", "b", "c");
=================================================
FUNÇÃO ARROW
let nomeDaVariavelQueRepresentaFuncao = (parametros) => {codigo e return}

--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=

---> ARRAYS
-SINTAXE:
var vetor = Array();
vetor[0] = "IFSP";
ouuu
var vetor = Array("IFSP", "JavaScript");
ouuu
var vetor [itens];

-Como percorrer Array:
var vetor = [1, 2, 3, 4];
for(let i = 0; i < vetor.length; i++){
    console.log(vetor[i]);
}

var vetor = ["A", "B", "C", "D"];
for (let valor in vetor) {
    console.log(valor); 
}
OBS: ISSO IRÁ MOSTRAR OS ÍNDICES DO ELEMENTOS DO VETOR

var vetor = ["A", "B", "C", "D"];
for(let valor of vetor) {
    console.log(valor);
}
OBS: ESSE SIM IRÁ MOSTRAR CADA ELEMENTO DO VETOR

-Como colocar elementos no início/meio/fim:
--> add elemento no fim de um array:
    vetor.push(elementoQueDesejaAdd);
    retorno será o length da lista

--> add elemento no início de um array:
    vetor.unshift(elementoQueDesejaAdd);
    retorno será o length da lista

--> add elemento no meio:
    .splice(indiceInicio, quantosRemover, ...itensASerAdd);

    let vetor = ["a", "b", "c", "d", "e", "f"];
    let retorno = vetor.splice(3); --> a partir desse indice ele corta
    console.log("Vetor: ", vetor); --> ["a", "b", "c"]
    console.log("Retorno: ", retorno); --> ["d", "e", "f"]

    let retorno = vetor.splice(3, 2); --> a partir do indice 3, irá remover apenas 2 elementos
    console.log("Vetor: ", vetor); --> ["a", "b", "c", "f"]
    console.log("Retorno: ", retorno); --> ["d", "e"]

    let retorno = vetor.splice(3, 2, "oi"); --> ira fazer o mesmo porém vai por o "oi" antes dos "f"
    console.log("Vetor: ", vetor) --> ["a", "b","c","oi","f"]
    console.log("Retorno: ", retorno) --> ["d", "f"]

    let retorno = vetor.splice(3, 0, "oi"); --> coloca o elemento "oi" no 3 indice e passa o antigo 3 para frente
    console.log("Vetor: ", vetor) --> ["a", "b","c","oi","d","e", "f"]
    console.log("Retorno: ", retorno) --> []

--> remove elemento no final do array:
    vetor.pop();
    retorna o elemento que foi retirado do fim

--> remove o elemento do início do array:
    vetor.shift()
    retorna o elemento que foi retirado do início

- Ao fazer um array receber o outro caso mexer em um você estará alterando o outro
--> logo para fazer um "copy" basta:
    var novoVetor = vetorAntigo.slice();

-Funções que ajudam ao manipular arrays:
--> .split("")
    var palavras = "Eu gosto muito de estudar".split(" ");
    console.log(palavras) --> ["Eu", "gosto", "muito", "de", "estudar"]

--> .join("")
    var novaFrase = palavras.join("-");
    console.log(novaFrase); --> Eu-gosto-muito-de-estudar

--> .reverse(); --> reverter o vetor

--> .sort(); --> ordena o vetor - ordem UNICODE

--> .

*/