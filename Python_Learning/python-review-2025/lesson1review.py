#Part one: For each line of code below, write what type of variable is being stored (string, integer, or float). Write your answer as a comment next to each line of code.

first_name = "Bro" # for example: this is a string
food = "pizza" # This would be a string variable
email = "Bro123@fake.com" # This would be a string variable
age = 25 # This would be an integer variable
quantity = 3 # This would be a integer variable
price = 10.99 # This would be a float variable
gpa = 3.2 # This would be a float variable
distance = 5.5 # This would be a float variable

#Part 2 – Predict the Output

#Without running the code, predict what each line will print:
print(f"Hello {first_name}") # for example: Hello Bro
print(f"You like {food}") # for example: You like pizza
print(f"Your email is: {email}") # Your email is Bro123@fake.com
print(f"You are {age} years old") # You are 25 years old
print(f"You are buying {quantity} items") # You are buying 3 items
print(f"The price is ${price}") # The price is 10.99
print(f"Your GPA is {gpa}") # Your GPA is 3.2
print(f"You ran {distance} km") # You ran 5.5 km 


# Part 3 – Fix the Errors

# The following code has two mistakes.
# Find and fix them so it runs correctly.

name = "Bro"
food = "pizza"
print(f"Hello {name}")
print(f"You like {food}")

# Missing quotes and wrong variable name
food = "pizza"
print(f"You like {food}")

# Wrong f-string format
age = 17
print(f"You are {age} years old")

# Mismatched parentheses
price = 12.99
print(f"The total price is ${price}")
      

# Variable name spelled incorrectly
name = "Bro"
print(f"Hello {name}")

# Using + instead of commas
name = "Bro"
print("Hello  + {name}")

# Mixing single and double quotes incorrectly
email = "Bro123@fake.com"
print(f"Your email is: {email}")

# Forgot to include the f before the string
age = 21
print(f"You are {age} years old")

# Trying to use a number as a variable
cool = "yes"
print(f"Am I cool? {cool}")

# Rules for Variables
# No numbers in front of variables
# Incorrect = 2cool = "yes"
# Correct = cool = "yes"
# No spaces in variables
# Incorrect = Hot Potato = "No"
# Correct = Hotpotato = "No"
# No special characters
# Incorrect = my-variable = 5
# Correct = my_variable = 5
# No reserved keywords like class, def, and return

# Missing curly braces
quantity = 3
print(f"You are buying {quantity} items")

# Using a reserved keyword
Pod = "ECS"
print(f"You are in {Pod}")



# Part 4 – Create Your Own

# Write a short Python program that:

# Creates at least three variables (a string, an integer, and a float)

# Prints a formatted message using f-strings that combines all three.
#  Example:
movie = "Inception"
rating = 9.5
year = 2010
print(f"My favorite movie is {movie}, released in {year}, rated {rating}/10!")

School = "Hancock"
Year = "2022"
Gpa = "4.0"

print(f"My freshman year at {School} in {Year}, I had a {Gpa}.")