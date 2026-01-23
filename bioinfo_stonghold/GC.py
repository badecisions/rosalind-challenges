# Computing GC Content - Bioinformatics Stronghold

# Given: At most 10 DNA strings in FASTA format (of length at most 1 kbp each).
# Return: The ID of the string having the highest GC-content, followed by the GC-content of that string. 
# Rosalind allows for a default error of 0.001 in all decimal answers unless otherwise stated; please see the note on absolute error below.

# Libraries
from Bio import SeqIO

# Making a function to calc the gc content
def calculate_gc_content(dna_sequence):
    """Receives a DNA string and return the %GC (float)"""
    GC_count = dna_sequence.count('G') + dna_sequence.count('C')
    return (GC_count / len(dna_sequence)) * 100


# Defining variables
gc_results = {}
seq_temp = ''
seqs_header = ''
num_seqs = 0

# Reading the file dataset
with open('./inputs/rosalind_gc.txt', 'r') as file:

# 1. Using only python functions
    for line in file:
        if line[0] == '>':
            if seqs_header == '':
                seqs_header = line.strip()
                num_seqs += 1
            else:
                clean_id = seqs_header[1:]
                gc_results[clean_id] = calculate_gc_content(seq_temp)
                seq_temp = ''
                seqs_header = line.strip()
                num_seqs += 1
        elif line[0] != '>':
            seq_temp += line.strip()

if num_seqs > len(gc_results):
    clean_id = seqs_header[1:]
    gc_results[clean_id] = calculate_gc_content(seq_temp)
    num_seqs += 1


# 1.1 Selecting the biggest value
max_id = max(gc_results, key=gc_results.get)
max_gc = gc_results[max_id]

# 1.2 Printing the ID and GC content
print(f'{max_id}\n{max_gc:.6f}')

# Blanking the dictionary
gc_results = {}

# 2. Using Biopython
file_bio = 'inputs/rosalind_gc.txt'
for record in SeqIO.parse(file_bio, 'fasta'):
    gc_results[record.id] = calculate_gc_content(record.seq)

# # 2.1 Selecting the biggest value
max_id = max(gc_results, key=gc_results.get)
max_gc = gc_results[max_id]

# # 2.2 Printing the ID and GC content
print(f'{max_id}\n{max_gc:.6f}')