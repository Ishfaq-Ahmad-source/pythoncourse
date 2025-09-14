"""Loop: Loop is a technique through which a statement or set of
statements are execute for a specific number of time or until some
condition remains true, loops are used to repeat instructions.

# 1. While Loop: while loop is a control flow statement that allows code
to be executed repeatedly based on a given boolean condition
"""
count = 5
while count <= 10:
    print("Hello! this is Ishfaq Ahmad")
    count =  count + 1

x = 1
while x <=20:
    print("Hi Coders")
    x += 1
# print numbers from 1 to 10
y = 1
while y <= 10:
    print(y)
    y +=1

# Break: Keyword is used to terminate the loop when encountered
i = 1
while i <= 10:
    print(i)
    if(i==5):
        break
    i += 1
print("end of loop")

# Continue: Terminates execution in the current iteration and continues execution of the loop with the next iteration
j = 1
while j <= 15:
    if(j==10):
      j += 1
      continue
    print(j)
    j+=1

#For loop: for loop generally used for sequential traversal. For traversing string, list and tuple etc.
veggies = ["potatoes","Brinjal","ladyfinger","cucumber"]
for value in veggies:
    print(value)
    # using for loop in tuples
tup = (1,2,3,4,5,6,7,8,9,10)
for numbers in tup:
    print(numbers)

str = "humanizedArtificialIntelligence"
for letters in str:
    if("a" in letters):
        print("a Found")
        break
    print(letters)
else:
    print("terminated the code")
