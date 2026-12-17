/* EXERCÍCIO PRIMOS
function mostraPrimos(vetor, N){

    vetor.push(1);
    if(N > 1){
        let num = 2;
        for(let i = 1; i < N;){
            let checagem = 0;
            for(let j = 1; j <= num; j++){
                if(num % j == 0){
                    checagem++;
                }
            }
            if(checagem == 2){
                i++;
                vetor.push(num);
            }
            num++;            
        }
    }
    return vetor;
}


do{
    let strN = prompt("Digite quantos primeiros primos você deseja ver: ");
    N = Number(strN);
} while(N < 0);
let vetorPrimos = Array();
let resp = mostraPrimos(vetorPrimos, N);
console.log(resp);
*/

function apenasUnicos(vetor){
    let novoVetor = [0];
    for(let i = 0; i < vetor.length; i++){
        if(vetor[i] != novoVetor[i]){
            novoVetor.push(vetor[i]);
        }
    }
    return novoVetor;
}

vetor = [3, 6, 9, 9, 12, 0, 3];
console.log(apenasUnicos(vetor));