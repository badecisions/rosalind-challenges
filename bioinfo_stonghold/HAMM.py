# Counting Point Mutations - Bioinformatics Stronghold

# Given: Two DNA strings s and t of equal length (not exceeding 1 kbp).
# Return: The Hamming distance dH(s,t).

# reading the input file
with open('inputs/rosalind_hamm.txt', "r") as file:
    data = file.readlines()    

# variables
s = data[0]
t = data[1]
diff_count = 0

# loop to compare
for i in range(0, len(s)):
    if s[i] != t[i]:
        diff_count += 1

# printing the difference
print(diff_count)
