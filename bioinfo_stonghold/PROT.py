# Translating RNA into Protein - Bioinformatics Stronghold

# Given: An RNA string s corresponding to a strand of mRNA (of length at most 10 kbp).
# Return: The protein string encoded by s.

# reading the file
with open('inputs/rosalind_prot.txt', "r") as file:
    s = file.read().strip()

# 1. Using only Python
# 1.1 defining the protein dictionary
proteins = {"UUU":"F", "CUU":"L", "AUU":"I", "GUU": "V",
            "UUC":"F", "CUC":"L", "AUC":"I", "GUC":"V",
            "UUA":"L", "CUA":"L", "AUA":"I", "GUA":"V",
            "UUG":"L", "CUG":"L", "AUG":"M", "GUG":"V",
            "UCU":"S", "CCU":"P", "ACU":"T", "GCU":"A",
            "UCC":"S", "CCC":"P", "ACC":"T", "GCC":"A",
            "UCA":"S", "CCA":"P", "ACA":"T", "GCA":"A",
            "UCG":"S", "CCG":"P", "ACG":"T", "GCG":"A",
            "UAU":"Y", "CAU":"H", "AAU":"N", "GAU":"D",
            "UAC":"Y", "CAC":"H", "AAC":"N", "GAC":"D",
            "UAA":"Stop", "CAA":"Q", "AAA":"K", "GAA":"E",
            "UAG":"Stop", "CAG":"Q", "AAG":"K", "GAG":"E",
            "UGU":"C", "CGU":"R", "AGU":"S", "GGU":"G",
            "UGC":"C", "CGC":"R", "AGC":"S", "GGC":"G",
            "UGA":"Stop", "CGA":"R", "AGA":"R", "GGA":"G",
            "UGG":"W", "CGG":"R", "AGG":"R", "GGG":"G"}

# 1.2 defining the variables
codon = ''
aa = ''
seq_aa = ''

# 1.2 comparing the codons
for i in range(0, len(s), 3):
    codon = s[i:i+3]
    aa = proteins[codon]
    
    if aa == 'Stop':
            break
    
    seq_aa += aa

# 1.3 printing the result protein string
print(seq_aa)
