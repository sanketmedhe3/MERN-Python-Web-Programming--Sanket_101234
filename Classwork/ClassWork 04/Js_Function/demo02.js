// Default Argument Function
function add(n1 = 0, n2 = 0, n3 = 0, n4 = 0) {
  console.log(`Addition - ${n1 + n2 + n3 + n4}`)
}

add() // 0
add(5) // 5
add(5, 15) // 20
add(5, 15, 25) // 45
add(5, 15, 25, 35) // 80
add(5, 15, 25, 35, 45) // 80

// if the argumets are not passed while calling the function the deafult value
// will be considered
