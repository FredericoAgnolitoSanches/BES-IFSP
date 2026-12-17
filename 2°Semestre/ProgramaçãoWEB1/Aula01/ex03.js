var numA = prompt("Digite um número inteiro para A: ");
var numB = prompt("Digite um número inteiro para B: ");
var numC = prompt("Digite um número inteiro para C: ");

var A = Number(numA);
var B = Number(numB);
var C = Number(numC);

if(isNaN(A) || isNaN(B) || isNaN(C)) {
    alert("Porfavor digite apenas números e não outra coisa");
}

else {
    var delta = (B ** 2) - 4 * A * C;
    if(delta > 0) {
        var raiz1 = (-B + (delta ** 1/2)) / 2 * A;
        var raiz2 = (-B - (delta ** 1/2)) / 2 * A;
        console.log(`As raizes da equação do segundo grau com esses valores é ${raiz1} e ${raiz2}`);
    }
    else if(delta == 0) {
        var raizUnica = (-B + (delta ** 1/2)) / 2 * A;
        console.log(`Essa equação do segundo grau possui apenas ${raizUnica} como raiz real`);
    }

    else {
        console.log("Essa equação do segundo grau não possui nenhuma raiz real");
    }
}