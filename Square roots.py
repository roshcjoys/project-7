import math

h = input("Enter your name: ")
print("Nice to meet you on this fine day", h)

for i in range(5):

    num = int(input("Enter the number you want to find the square root of: "))

    square_root = math.sqrt(num)

    print("The square root of", num, "is", square_root)

    c = input("Would you like to continue yes/no: ")

    if c == "yes":
        print("That is very nice to hear")

    elif c == "no":
        print("Thank you for your valuable time spent with me")
        break

print("Thank you for using the program!")
