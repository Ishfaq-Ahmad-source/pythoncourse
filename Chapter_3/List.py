"""List: lists are ordered collection of data items,
It can store elements if different types(int,float,string ect),they can
 store multiple items in a single variable. Lists are changeable meaning
 we can alter them after creation, square brackets[] are used in list, list are mutable we can change after creation of it"""
marks = [1,2,3,4,5,6,7,8,9]
print(len(marks))
print(type(marks))
print(marks[0])
print(marks[1])
print(marks[2])
print(marks[3])
# List slicing
print(marks[0:5])
print(marks[4:6])
print(marks[3:])
print(marks[:7])
print(marks[::-1]) # Print the list in reverse order(starts from the end)
print(list(reversed(marks))) # It also works the same
print(marks[0:9:4]) #It jumps by skipping three(3) elements from the list
# List methods
list_marks = [13,12,61,96,45,16,37,82,19]
list_marks.append(246)
print(list_marks)
list_marks.remove(246)
print(list_marks)
list_marks.sort()
print(list_marks)
list_marks.pop(4)
print(list_marks)




