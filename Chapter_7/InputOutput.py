f = open("demo.txt","r")
data = f.read(10) # It prints 10 character of the demo.txt file
print(data)
line1 = f.readline()
print(line1)
line2 = f.readline()
print(line2)

# this is used to write something into my text file from this code
f = open("demo.txt","a")
f.write("\nthen i will move to the data science course which is my dream field")
f.write("\n after that i'll move to the machine learning")
f.close()
f = open("qazi.txt","w")
f.write("how are you doing in this incredible journey of python ")
f.write("\n are you enjoying this language coding with....")



