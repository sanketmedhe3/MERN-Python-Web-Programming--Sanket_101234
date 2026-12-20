// ---------- Q3: Marks Processing Using Array Methods ----------
console.log("===== Q3: Marks Processing =====");

let marks = [35, 67, 82, 49, 90, 58];

// 1. Passed students (marks >= 50)
const passedMarks = marks.filter(m => m >= 50);
console.log("Passed Marks:", passedMarks);

// 2. Convert to percentage format
const percentMarks = marks.map(m => m + "%");
console.log("Percentage Format:", percentMarks);

// 3. Any student scored above 85?
const hasAbove85 = marks.some(m => m > 85);
console.log("Any student scored above 85?", hasAbove85);
