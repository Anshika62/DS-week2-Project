import utils.transport
import utils.session
# #                          PROGRAM-1
# #Create a program that gives different messages based on time of day

# Time = int(input("Enter the hour(0-23): "))

# if(0>Time or Time>23):
#     print("You have Entered Wrong time, Please Enter Correct time!")
# elif(5<=Time and Time<12):
#     print("Good Morning! Have a Good day!!")
# elif(12<=Time and Time<17):
#     print("Good Afternoon! Hope your day is going well")
# elif(17<=Time and Time<21):
#     print("Good Evening!")
# else:
#     print("Good Night! Time to take rest!!")  


# #                         PROGRAM-2 
# # Build a number guessing game using if-else statement

# actual_number= 5
# guess_number = int(input("Enter any number from 0 to 10 : "))
# if(guess_number == actual_number):
#     print("Yeahhh! You gussed the right one!")
# else:
#     print("Ohh No! Guess again You are litter closer to that number")


# #                         PROGRAM-3
# # Use for loop to print numbers from 1 to 100

# for i in range(1,101):
#     print(i)

# #                          PROGRAM-4
# # Create a function that calculates area of rectangle

# def Area_of_rect(length, width):
#     Area= length * width
#     return(Area)
# print("The area of rectangle is : ",Area_of_rect(2,6))


# #                          PROGRAM-5
# #Make a simple calculator that can add, subtract, multiply, divide 
# def calculator():
#     print("Simple Calculator")
#     print("1. Add")
#     print("2. Subtract")
#     print("3. Multiply")
#     print("4. Divide")

#     choice = input("Enter choice (1/2/3/4): ")
#     num1 = float(input("Enter first number: "))
#     num2 = float(input("Enter second number: "))

#     if choice == '1':
#         print("Result:", num1 + num2)
#     elif choice == '2':
#         print("Result:", num1 - num2)
#     elif choice == '3':
#         print("Result:", num1 * num2)
#     elif choice == '4':
#         if num2 != 0:
#             print("Result:", num1 / num2)
#         else:
#             print("Error: Cannot divide by zero!")
#     else:
#         print("Invalid choice!")
# calculator()


#                           PROGRAM-6
# Practice with real-life scenarios: grading system, age categories
#                         Gradient System

marks = int(input("Enter your marks: "))

if marks >= 90:
    print("Grade: A")
elif marks >= 75:
    print("Grade: B")
elif marks >= 60:
    print("Grade: C")
elif marks >= 40:
    print("Grade: D")
else:
    print("Grade: F (Fail)")


#                        Age Cateogry
age = int(input("Enter your age: "))

if age < 0:
    print("Invalid age!")
elif age <= 12:
    print("Category: Child")
elif age <= 19:
    print("Category: Teenager")
elif age <= 59:
    print("Category: Adult")
else:
    print("Category: Senior Citizen")






        
    












