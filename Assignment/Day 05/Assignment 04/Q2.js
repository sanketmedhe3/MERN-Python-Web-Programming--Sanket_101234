// ---------- Q2: Student List Using Arrays ----------
console.log("===== Q2: Student List Using Arrays =====");

const students = ["Amit", "Sneha", "Rahul", "Priya"];

// Print list
console.log("Student List:", students);

// Add new student (at end)
students.push("Neha");
console.log("After adding Neha:", students);

// Remove first student
const removed = students.shift();
console.log("Removed student:", removed);
console.log("After removing first student:", students);

// Total number of students
console.log("Total students:", students.length);

// Last student
console.log("Last student:", students[students.length - 1]);
