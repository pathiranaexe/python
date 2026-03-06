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
    print()
