#Let's create a function total_calc() that helps us calculate and print out the total amount paid at a restaurant. Given a bill amount and the percentage of the bill amount you decide to pay us a tip (tip_perc ), this function calculates the total amount you should pay.
def total_calc(bill_amount,tip_waiter):
    total = bill_amount*(1+0.01*tip_waiter)
    total = round(total,2)
    print(f"Please pay ${total}")
total_calc(250,5.75)
#Define a function to find a cube and define another function which let execute the cube function if the number is divisible by 3
def cube(num):
    return num*num*num
def by_three(num):
    if num %3 == 0:
        return cube(num)
    else:
        return False
print(by_three(12))
print(by_three(15))
#Write a program to find the factorial using recursive function
def factorial(x):
    if x == 0 or x == 1:
        return 1
    else:
        return x*factorial(x-1)
print(factorial.__doc__)
print("The Factorial of 0:", factorial(0))
print("The Factorial of 1:", factorial(1))
print("The Factorial of 3:", factorial(3))
print("The Factorial of 5:", factorial(5))
print("The Factorial of 7:", factorial(7))
print("The Factorial of 9:", factorial(9))
print("The Factorial of 10:", factorial(10))

#Write a program to create a function for the addition and subtraction of values and take 2 inputs from the user.
def addition_values(num_1, num_2):
    return num_1, num_2
def subtraction_values(num_1, num_2):
    return num_1, num_2
try:
    input1 = int(input("Enter your first number: "))
    input2 = int(input("Enter your second number: "))
except ValueError:
  print("Invalid input. Please enter numerical values.")
else:
  sum_result = addition_values(input1, input2)
  difference_result = subtraction_values(input1, input2)
print(f"The sum of {input1} and {input2} is: {sum_result}")
print(f"The difference of {input1} and {input2} is: {difference_result}")

#Write a program to create a function for getting all your employee's details.

def get_all_employee_details():
    employees = [
        {"id": 101, "name": "Alice Smith", "department": "HR", "salary": 60000},
        {"id": 102, "name": "Bob Johnson", "department": "Engineering", "salary": 85000},
        {"id": 103, "name": "Charlie Brown", "department": "Marketing", "salary": 72000},
        {"id": 104, "name": "David Lee", "department": "Sales", "salary": 75000},
    ]
    return employees
all_employees = get_all_employee_details()
print("All Employee Details:")
for employee in all_employees:
    print(employee)