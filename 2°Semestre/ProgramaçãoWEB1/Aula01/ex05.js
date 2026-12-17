var num1 = prompt("Digite um número: ");
var num2 = prompt("Digite outro número: ");
temp1 = Number(num1);
temp2 = Number(num2);
if(temp1 > temp2) {
    var maior = temp1;
} else {
    var maior = temp2;
}
console.log(maior % temp1);
console.log(maior % temp2);
while(maior % temp1 != 0 || maior % temp2 != 0) {
    console.log(maior % temp1);
    console.log(maior % temp2)
    maior += 1;
    if (maior % temp1 != 0 && maior % temp2 != 0){
        break
    }
}
console.log(maior);