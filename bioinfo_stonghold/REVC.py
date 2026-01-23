# Complementing a Strand of DNA - Bioinformatics Stronghold

# Given: A DNA string s of length at most 1000 bp.
# Return: The reverse complement s^c of s.

# Libraries
from Bio.Seq import Seq

# Reading the file
with open('./inputs/rosalind_revc.txt', 'r') as file:
     dna = file.read().strip()

# 1. Using Biopython
dna_seq = Seq(dna)
reverse_compl = dna_seq.reverse_complement()

print(reverse_compl)

# 2. Usign only python functions
reverse_compl = ""

for nt in dna[::-1]:
    if nt == 'A':
        reverse_compl += 'T'
    elif nt == 'T': 
        reverse_compl += 'A'
    elif nt == 'C':
        reverse_compl += 'G'
    elif nt == 'G':
        reverse_compl += 'C'

print(reverse_compl)

# 2.1. Alternative way (better)
complement = {'A':'T', 
              'T':'A', 
              'C':'G', 
              'G':'C'}

temp_reverse = []

for nt in dna[::-1]:
    temp_reverse.append(complement[nt])

reverse_compl = "".join(temp_reverse)

print(reverse_compl)
