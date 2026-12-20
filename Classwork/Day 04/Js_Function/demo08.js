function arithmeticExecuter(fn, n1, n2) {
  const res = fn(n1, n2)
  console.log(`Result - ${res}`)
}

arithmeticExecuter((n1, n2) => n1 + n2, 50, 5)
arithmeticExecuter((n1, n2) => n1 - n2, 50, 5)
arithmeticExecuter((n1, n2) => n1 * n2, 50, 5)
arithmeticExecuter((n1, n2) => n1 / n2, 50, 5)
