#example1
name = input("Enter string: ")
try:
    if name != name[::-1]:
        raise Exception("Not a palindrome")
    else:
        print("It is a palindrome")

except NameError as e:
    print(e)

finally:
    print("Done")
#example2
try:
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    if num2 == 0:
        raise ZeroDivisionError("Division by zero is not allowed")

    result = num1 / num2

except ValueError:
    print("Error: Please enter numbers only")

except ZeroDivisionError as e:
    print("Error:", e)

except Exception as e:
    print("Unexpected error:", e)

else:
    print("Division result:", result)
    print("Program executed successfully")

finally:
    print("Program execution completed")