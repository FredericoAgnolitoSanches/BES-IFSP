function palindromo(valor){
    lowerValor = valor.toLowerCase();
    valorReverse = valor.reverse().toLowerCase();
    if(lowerValor != valorReverse){
        return false;
    }
    else{
        return true;
    }
    
}

let vetorPalavras = ["oVO", "anA", "José", "Rezer", "osso"];
const resultado = vetorPalavras.filter(palindromo);
console.log(resultado);