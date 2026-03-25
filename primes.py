# Take input from user
number = int(input("Enter a number: "))

# Check if number is greater than 1
if number > 1:
    # Check for factors
    for i in range(2, int(number**0.5) + 1):
        if number % i == 0:
            print("not a prime number")
            break
    else:
        print("is a prime number")
else:
    print("not a prime number")