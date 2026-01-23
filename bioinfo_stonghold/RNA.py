# Transcribing DNA into RNA - Bioinformatics Stronghold

# Given: A DNA string t having length at most 1000 nt.
# Return: The transcribed RNA string of t.

# Libraries
from Bio.Seq import Seq

# Reading the file
with open('./inputs/rosalind_rna.txt', 'r') as file:
     dna = file.read().strip()

# 1. Using Biopython library
my_seq = Seq(dna)
transcribed_seq = my_seq.transcribe()

print(f'{transcribed_seq}')

# 2. Only python fuctions
rna = dna.replace("T", "U")

print(f'{rna}')
