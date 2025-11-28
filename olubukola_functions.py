# Week 7 - Functions Assignment
# Author: Olubukola Abraham
# These functions demonstrate basic function definitions, parameters, return values, and variable scopes in Python.

#Task 1: Function to greet the user
def greet_user():
    return f"Welcome to Python programming!"
print(greet_user())

#Task 2: Function to greet and display full name of user
def display_full_name(first_name, last_name):
    return f"Hello, {first_name} {last_name}. Nice to meet you!"
print(display_full_name("Olubukola", "Adewale"))

#Task 3: Function to add two numbers and return the sum
def add_numbers(a, b):
    total = a + b
    return total
final_output = add_numbers(5, 10)
print(f"The sum is: {final_output}")

#Task 4: Function that uses global and local variables
school_name = "Obafemi Awolowo University" # Global variable
def print_school():
    level = "200L" # Local variable
    return f"The name of your school is {school_name}, and you are in {level}."
print(print_school())

#Ready for submission!
