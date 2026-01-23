# Conditions and Loops - Python Village

# Given: Two positive integers a and b (a<b<10000).
# Return: The sum of all odd integers from a through b, inclusively.

# defining a, b and result
a = 4986
b = 9694
result = 0

# the loop
for i in range(a, b):
    if i % 2 == 1:
        result += i 

# printing result
print(result)
