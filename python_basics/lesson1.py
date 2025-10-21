#comments in python start with the '#' symbol.
#The purpose of comments is to explain
#the code and make it more explainable
#Comments are ignored by the python interpreter
#They are notes for anyone reading the code

#Variables are used to store data values.
name = "alice" #This is a string variable
#noted by the quotation marks around the text.
age = 30 #This is an integar variable
#Integar variables are used to store whole numbers.
height = 5.5 #This is a float variable
#Float variables are used to store decimal numbers
is_student = True #This is a boolean variable
#Boolean variables are used to store True or False values
#Now we will print the variables in the console.
print("Name:", name)
print("Age:", age)
print("Height:", height)
print("Is Student:", is_student)
#Whyen we make sdentecnes in python
#We can use the + symbol to join strings together
#print("Hello, my name is " + name + ". I am " + str(age) + " years old. I am also " + str(height) "feet tall.")
#Note: We use the str() function to convert the integar 'age' to a string
#so that we can concentrate it with other strings.
print("I am" + str(height) + " Feet tall.")
#This is the classic or old way of formatting strings in python
#There are newer methods like f-strings and the format() method.
print(f"My name is {name}, I am {age} years old and {height} feet tall.")
#challenge: create 5 more strings using f-strings
date = "2024-06-15"
weather = "sunny"
mood = "happy"
hobby = "painting"
city = "New York"
#print a sentence using all the variables above using f-string
print(f"Today is {date}. The weather outside is {weather} and I am {mood}. I sit right now doing my hobby of {hobby} in {city}")