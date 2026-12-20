// ---------- Q8: Default Parameters ----------
console.log("===== Q8: Default Parameters =====");

function calculateArea(radius = 1) {
  return Math.PI * radius * radius;
}

console.log("Area (radius = 5):", calculateArea(5));
console.log("Area (default radius = 1):", calculateArea());
