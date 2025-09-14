# Recursion: When a function calls itself repeatedly
def show(n):  # Recursive function
    if(n==0):
     return
    print(n)
    show(n-1)
show(5)

# calculating factorial
def fact(n):
    if n == 0 or n == 1:   # base case
        return 1
    else:
        return fact(n-1) * n
print(fact(6))

