# Mendel's First Law - Bioinformatics Stronghold

# Given: Three positive integers k, m, and n, representing a population containing k+m+n organisms: 
# k individuals are homozygous dominant for a factor, m are heterozygous, and n are homozygous recessive.

# Return: The probability that two randomly selected mating organisms will produce an individual possessing a dominant allele 
# (and thus displaying the dominant phenotype). Assume that any two organisms can mate.

# opening the file and getting the values
with open('inputs/rosalind_hamm.txt') as file:
    all_values = file.read().split(sep=' ')


# adding the value to variables
k = all_values[0]
m = all_values[1]
n = all_values[2]

