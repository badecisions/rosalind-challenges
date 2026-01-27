# Counting Point Mutations - Bioinformatics Stronghold

# Given: Two DNA strings s and t of equal length (not exceeding 1 kbp).
# Return: The Hamming distance dH(s,t).

# reading the input file
with open('inputs/rosalind_hamm.txt', "r") as file:
    s = file.readline().strip()
    t = file.readline().strip()

# variables
diff_count = 0

# loop to compare
for i in range(0, len(s)):
    if s[i] != t[i]:
        diff_count += 1

# printing the difference
print(diff_count)

# redefining variables
diff_count = 0

# alternative way
for nt_1, nt_2 in zip(s, t):
    if nt_1 != nt_2:
        diff_count += 1

# printing the difference
print(diff_count)
