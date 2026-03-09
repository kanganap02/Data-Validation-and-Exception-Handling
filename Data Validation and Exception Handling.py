# Assignment 4 - Data Validation and Exception Handling

try:
    # Data Type Validation
    age = int(input("Enter your age: "))

    # Range Validation
    if age >= 0 and age <= 100:
        print("Valid age")

        # Nested IF Statement
        if age >= 18:
            print("You are an adult.")
        else:
            print("You are a minor.")

    else:
        print("Error: Age must be between 0 and 100.")

    # Structured validation example
    code = input("Enter course code (CS101): ")

    if len(code) == 5 and code[:2] == "CS":
        print("Course code accepted")
    else:
        print("Invalid course code format")

# Exception Handling
except ValueError:
    print("Error: Please enter a valid number for age.")
