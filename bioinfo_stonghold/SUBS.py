# Finding a Motif in DNA - Bioinformatics Stronghold

# Given: Two DNA strings s and t (each of length at most 1 kbp).
# Return: All locations of t as a substring of s.

# reading the file
with open("inputs/rosalind_subs.txt", "r") as file:
    s = file.readline().strip()
    t = file.readline().strip()

# variables
locations = []

# using a for loop
for i in range(0, len(s)):
    if t == s[i:i+len(t)]:
        locations.append(i+1)

# priting the result
print(" ".join(str(loc) for loc in locations))
