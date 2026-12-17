var numN = prompt("Digite quantos primeiros números primos você deseja ver: ");
var N = Number(numN);
if(isNaN(N)) {
    alert("Digite um número e não outra coisa");
}

else {
    if(N != 0) {
        console.log(2);
        var temp = 3;

        for(let i = 1; i < N;) {
            var validador = temp;
            var checagem = 0;
            for(let j = 1; j <= validador; j++) {
                if(validador % j == 0) {
                    checagem += 1;
                    }
                }
            if(checagem === 2) {
                console.log(validador);
                i += 1
                } 
            temp += 2;
            
        }   
    }
}
