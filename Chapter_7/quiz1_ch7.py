"""Create a new file "Practice.txt" using python. and add the following data it?
Hi everyone
We are learning file I/O
using Python
I like programming in Python
"""
# Step 1: Write to file
with open("practice.txt", "w") as new_file:
    new_file.write("Hi everyone\n we are learning file I/O\n using Java\n I like programming in Java")
# Step 2: Read from file
with open("practice.txt", "r") as f:
    data = f.read()
# Step 3: Replace text
new_data = data.replace("Java", "Python")
print(new_data)

# 1. Search if a word exists in the whole file
def check_for_word(word):
    with open("practice.txt", "r") as f:
        data = f.read()
        if word in data:
            print("found")
        else:
            print("not found")
