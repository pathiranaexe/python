# Input student name
name = input("Enter student name: ")

# Input marks for 3 subjects
mark1 = float(input("Enter mark for subject 1: "))
mark2 = float(input("Enter mark for subject 2: "))
mark3 = float(input("Enter mark for subject 3: "))

# Calculate average
average = (mark1 + mark2 + mark3) / 3

# Display results
print("\nStudent Name:", name)
print("Average Marks:", average)

if average >= 75:
    print("Result: A")
elif average >= 60:
    print("Result: B")
elif average >= 40:
    print("Result: C")
else:
    print("Result: Fail")
