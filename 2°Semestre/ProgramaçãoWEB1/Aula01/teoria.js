console.log("Olá Mundo");
// Comentário
/* Comentário de Bloco */

// Maneiras de criar varáveis:
/*
nome = "Tiago";
let idade = 18; // vamos usar mais
var cidade = "São Carlos"; 
const curso = "BES";
*/

//---------------------------------------------------------------------------

// Tipos de variáveis:
/*
let nome = "Fred"; // String
let dia = 18; // Number
let verdade = true; // Boolean
let falso = false; // Boolean
let quasePi = 3.14; // Number
let nulo = null; // Null
let algo; // Undefined

// Condicionais
let name = "Fred";
if(nome) {
    console.log("True")
} else {
    console.log("False")
}
*/

//---------------------------------------------------------------------------

//Falsy valores:
/* false
0
-0
Nan
""
null
undefined */

//---------------------------------------------------------------------------

//Laços de repetição
/*
for(let i = 0; i < 12; i++) {
    console.log("Iteração número" + i);
}

var contador = 0;
while (contador < 12) {
    console.log("Iteração número" + contador);
    contador++;
}

var contador = 0;
do {
    console.log("Iteração número" + contador);
    contador++;
} while (contador < 12);
 */

//---------------------------------------------------------------------------

// Funções
/*
var nom = prompt("Qual é o seu nome?", "João"); // João é valor padrão opcional
if(nom != null) {
    alert("Olá" + nom);
}

alert();
*/

//---------------------------------------------------------------------------

// Declaração de Variáveis
/*
const --> se usa quando o valor da variável for constante, não podendo mudar

ESCOPO
if(1 == 1) {
    var nome = "IFSP";
} --> essas chaves definem o escopo da condição 
console.log(nome);

--> usando 'var' ou apenas declara com o próprio nome da variável você consegue acessar uma variável que
está dentro de um escopo
--> diferente ao usar 'let' ou 'const' que ao tentar acessar uma varável dentro de um escopo, por exemplo,
um IF irá dar erro de variável indefinida  */  

/* EXEMPLO
var no = "Fred";
if(true) {
    no = "Maju";
}
console.log(nome);
*/

//---------------------------------------------------------------------------

// Içamento
/*
console.log(nome); 
var nome = "IFSP"; --> Imprime undefined
let nome = "IFSP"; --> Erro: uso antes da inicialização
const nome = "IFSP"; --> Erro: uso antes da inicialização
nome = "IFSP"; Erro: variável indefinida
*/