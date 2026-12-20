// ---------- Q1: Student Object and JSON Handling ----------
console.log("===== Q1: Student Object and JSON =====");

const student = {
  studentId: 101,
  fullName: "Rahul Patil",
  email: "rahul.patil@example.com",
  course: "Full Stack Development",
  marks: [78, 85, 92]
};

// Object -> JSON string
const studentJSON = JSON.stringify(student);
console.log("JSON String:");
console.log(studentJSON);

// JSON string -> Object
const studentObj = JSON.parse(studentJSON);
console.log("Parsed Object:");
console.log(studentObj);
