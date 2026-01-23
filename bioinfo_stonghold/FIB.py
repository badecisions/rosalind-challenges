# Rabbits and Recurrence Relations - Bioinformatics Stronghold

# Given: Positive integers n≤40 and k≤5.
# Return: The total number of rabbit pairs that will be present after n months, 
# if we begin with 1 pair and in each generation, every pair of reproduction-age rabbits produces a litter of k rabbit pairs (instead of only 1 pair).

# Reading the values and defining the variables
with open('./inputs/rosalind_fib.txt', 'r') as file:
    data = file.readline().split()

n = int(data[0])
a = []
pairs = 0
k = int(data[1])

# Making the algoritm to the adapted Fibronacci
for i in range(0, n):
    if i == 0 or i == 1:
        pairs = 1
        a.append(pairs)
    else:
        pairs = a[i-1] + (a[i-2] * k)
        a.append(pairs)

print(a[n-1])
