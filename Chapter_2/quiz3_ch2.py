# write a program to find the greatest  of three numbers entered by the user?
a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))
c = int(input("Enter the Third number: "))
if a >= b and a >= c:
    print("First number is largest: ",a)
elif b >= c:
        print("Second number is largest: ",b)
else:
 print("Third number is largest: ",c)
 