add7(10)

function add7(num) {
    return num + 7;
}    

console.log(add7(10));

function multiply(num1, num2) {
    return num1 * num2;
}

console.log(multiply(3, 2));

function capitalize(str) {
    return str.toUpperCase().charAt(0) + str.slice(1).toLowerCase();
}
console.log(capitalize("abcd"));
console.log(capitalize("ABCD"));
console.log(capitalize("aBcD"));

function lastLetter(str) {
    return str.charAt(str.length - 1);
}

console.log(lastLetter("abcd"));
console.log(lastLetter("1234"));

let answer = parseInt(prompt("Please enter the number you would like to FizzBuzz up to: "));