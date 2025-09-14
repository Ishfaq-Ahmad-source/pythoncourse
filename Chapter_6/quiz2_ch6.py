# Write a recursive function to calculate the sum of first n natural numbers?
def calc_sum(n):
    if n == 0:
        return 0
    return calc_sum(n-1) + n
sum = calc_sum(5)
print(sum)

# Write a recursive function to print all elements in a list?
def print_list(my_list, idx):
    print(my_list[0])
    if idx >= len(my_list):
        return
    print(my_list[idx])
fruits = ["mango", "banana", "apples", "litchi"]
print_list(fruits, 3)
