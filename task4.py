while True:
    # Input student name
    name = input("Enter student name (or 'Exit' to quit): ")
    
    if name.lower() == "exit":
        break
    
    # Input marks for 3 subjects with validation
    marks = []
    for i in range(1, 4):
        while True:
            try:
                mark = float(input(f"Enter mark for subject {i}: "))
                if 0 <= mark <= 100:
                    marks.append(mark)
                    break
                else:
                    print("Mark must be between 0 and 100. Try again.")
            except ValueError:
                print("Invalid input. Please enter a valid number.")
    
    # Calculate average
    average = sum(marks) / 3
    
    # Determine grade
    if average >= 75:
        grade = "A"
    elif average >= 60:
        grade = "B"
    elif average >= 40:
        grade = "C"
    else:
        grade = "Fail"
    
    # Display results
    print("\n" + "="*40)
    print(f"Student Name: {name}")
    print(f"Average Marks: {average:.2f}")
    print(f"Grade: {grade}")
    print("="*40 + "\n")
