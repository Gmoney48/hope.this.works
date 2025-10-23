#comments in Python start with the '#' symbol
# The purpose of comments is to explain
# the code and make it more understandable for humans. 
# Comments are ignored by the Python interpreter.
# they are notes for anyone reading the code. 

# variables are used to store data values.
name = "Gael" # This is a string variable. 
#string variables are used to store text data. 
# noted by the quotation marks around the text. 
age = 17 # This is an integer variable
# Integer variables are used to store whole numnbers. 
height = 5.9 # This is a float variable 
# Float variables are used to store decimal numbers.
is_student = True # This is a boolean varaible 
# Boolean variables are used to store True or False values.  
print("name:", name)
print("age:", age)
print("height:", height)
print("is student:",is_student)

# when we make sentences in python
# we can use the + symbol to join together. 
#concatenation is  the process of joining strings using the + operater.
print("Hello, my name is " + name + ". I am " + str(age) + " years old," + " and " + str(height) + " feet tall")
# Note: We can use the str() function to convert the integer "age" to a string
#so that we can concatenate it with other strings. 
# this is trhe old or classic way of formatting strings in python. 
# There are newer methods like f-strings and the format () method
print (f"my name is {name}, I am {age} years old and {height} tall.")
#challenge: create 5 more strings using f-strings
date = "2025-10-21"
Weather = "cloudy and cold"
city = "chicago"
school = "hancock"
food = "tacos"
print (f"the weather is bad today and I cant believe its {Weather}")
print (f"the date is {date}")
print (f"I am from {city} and went to {school}")
print (f"I go to {school} and what about you?")
print (f" my favorite food is {food} amd my favorite is from {city}")

print("we did it!")
print("we are finally done")
