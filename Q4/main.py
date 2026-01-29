def check_multiple(num1, num2):
    if num1 == 0 or num2 == 0:
        return False
    
    if num1 % num2 == 0 or num2 % num1 == 0:
        return True
    else:
        return False

def main():    
    print("--- Multiples Checker ---")
    print("Enter -1 to stop the program. \n")

    while True:
        num1 = int(input("Enter first number: "))
        if num1 == -1:
            print("Exiting program...")
            break

        num2 = int(input("Enter second number: "))
        if num2 == -1:
            print("Exiting program...")
            break
    
        if check_multiple(num1, num2):
            print("One number is a multiple of the other. \n")
        else:
            print("The numbers are not multiples. \n")

if __name__ == "__main__":
    main()