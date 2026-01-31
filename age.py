try:
    age = int(input("Enter your age: "))
    if age < 0 or age > 150:
        print("Invalid age entered.")
    else:
        if age % 2 == 0:
            print(f"Age {age} is even.")
        else:
            print(f"Age {age} is odd.")
except ValueError:
    print("Error: Please enter a valid integer for age.")