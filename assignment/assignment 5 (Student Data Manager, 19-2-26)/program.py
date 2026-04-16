# Function to assign grades
def get_grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 75:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 50:
        return "D"
    else:
        return "F"

# Main Program
students = []

# Input for 5 students
for i in range(5):
    name = input("Enter student name: ")
    marks = float(input("Enter marks: "))
    
    student = {"name": name, "marks": marks}
    students.append(student)

# Initialize variables
total = 0
topper = students[0]

# Processing data
for student in students:
    total += student["marks"]
    
    if student["marks"] > topper["marks"]:
        topper = student

# Calculate average
average = total / len(students)

# Display details
print("\n--- Student Details ---")
for student in students:
    grade = get_grade(student["marks"])
    print(f"{student['name']} : Marks = {student['marks']}, Grade = {grade}")

# Display results
print("\n--- Results ---")
print(f"Topper : {topper['name']} ({topper['marks']} marks)")
print(f"Class Average : {average:.2f}")