# Working with Files - Python Village

# Given: A file containing at most 1000 lines.
# Return: A file containing all the even-numbered lines from the original file. Assume 1-based numbering of lines.

# reading the file
f = open('./inputs/rosalind_ini5.txt', 'r')

# creating a new object to write a output file
out = open('output.txt', 'w')

# the main loop
for i in f.readlines()[1::2]:
    out.write(i)

# closing all files
f.close()
out.close()
