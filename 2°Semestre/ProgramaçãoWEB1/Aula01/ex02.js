var termo1 = 0;
var termo2 = 1;
var temp = termo1 + termo2;
var N = prompt("Digite quantos termos você quer ver da Sequência de Fibonacci: ");
if(N != 0) {
    if(N == 1) {
        console.log(termo1);
    }

    else if(N == 2) {
        console.log(termo1);
        console.log(termo2);
    }

    else {
        console.log(termo1);
        console.log(termo2);
        for(let i = 2; i < N; i++) {
            console.log(temp);
            termo1 = termo2;
            termo2 = temp
            temp = termo1 + termo2;
        }
    }
    
}