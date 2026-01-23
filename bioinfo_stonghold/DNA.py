# Counting DNA Nucleotides - Bioinformatics Stronghold

# Given: A DNA string s of length at most 1000 nt.
# Return: Four integers (separated by spaces) counting the respective number of times that the symbols 'A', 'C', 'G', and 'T' occur in s.

# libraries
from Bio.Seq import Seq

# reading the dna
with open("./inputs/rosalind_dna.txt", 'r') as file:
    str_dna = file.read().strip()

# Counting the nucleotides
count_a = str_dna.count("A")
count_t = str_dna.count("T")
count_c = str_dna.count("C")
count_g = str_dna.count("G")

#printing the values
print(f'{count_a} {count_c} {count_g} {count_t}')

# Using Biopython library
with open("./inputs/rosalind_dna.txt", 'r') as file:
    dna_biopy = Seq(file.read().strip())

print(f"{dna_biopy.count('A')} {dna_biopy.count('C')} {dna_biopy.count('G')} {dna_biopy.count('T')}")
