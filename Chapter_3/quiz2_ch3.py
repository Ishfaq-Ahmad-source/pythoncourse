# Write a program to check the list contains a palindrome of elements(use copy method)
list1 = [1,2,3,4,3,2,1]
copylist1 = list1.copy()
copylist1.reverse()
if copylist1 == list1:
    print("palindrome")
else:
    print("not palindrome")
