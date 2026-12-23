function f1(n1, n2) {
    console.log("Inside f1(n1,n2)")
}

f1(50, 100)
f1(50, 100, 150)
f1(50)
f1()

function f2(value) {
    console.log(`value - ${value} , type of value - ${typeof value}`)
}

f2(50)
f2(22.55)
f2("Sanket")
f2("JavaScript", 100)
f2()