// Q3: Select main heading using getElementById() and display in console
const mainHeading = document.getElementById("mainHeading");
console.log("Q3 - getElementById:", mainHeading);

// Q4: Select all course rows using getElementsByClassName() and display in console
const courseRows = document.getElementsByClassName("course");
console.log("Q4 - getElementsByClassName:", courseRows);

// Q5: Select all table row elements using getElementsByTagName() and display in console
const allRows = document.getElementsByTagName("tr");
console.log("Q5 - getElementsByTagName:", allRows);

// Q6: querySelector() operations
const headingByQS = document.querySelector("#mainHeading");   // by ID
const firstCourseRow = document.querySelector(".course");     // by class (first match)
const courseTable = document.querySelector("table");          // by tag name

console.log("Q6 - Main heading (ID):", headingByQS);
console.log("Q6 - First course row (class):", firstCourseRow);
console.log("Q6 - Course table (tag):", courseTable);

// Q7: Change main heading using innerText
mainHeading.innerText = "Sunbeam Academic Management System";

// Q8: Modify subheading using innerHTML (bold text)
const subHeading = document.getElementById("subHeading");
subHeading.innerHTML = "<b>Available Courses at Sunbeam Infotech</b>";
