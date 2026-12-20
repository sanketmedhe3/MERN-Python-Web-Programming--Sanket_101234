const arr1 = [] // array in JS
arr1.push(5)
arr1.push(15)
arr1.push(25)
arr1.push(35)

arr1[6] = 45

console.log(arr1)

// for (let i = 0; i < arr1.length; i++) {
//   console.log(arr1[i])
// }

for (let e of arr1) {
  console.log(e)
}
