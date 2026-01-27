# Mendel's First Law - Bioinformatics Stronghold

# Given: Three positive integers k, m, and n, representing a population containing k+m+n organisms: 
# k individuals are homozygous dominant for a factor, m are heterozygous, and n are homozygous recessive.

# Return: The probability that two randomly selected mating organisms will produce an individual possessing a dominant allele 
# (and thus displaying the dominant phenotype). Assume that any two organisms can mate.

# opening the file and getting the values
with open('inputs/rosalind_iprb.txt') as file:
    k, m, n = map(int, file.read().split(sep=' '))

# adding the value to total variable
total = k + m + n

# calculating the probability of recessives
# the base is: one org is selected (prob = org/total), after without replacement another is selected, p2 = org/(total-1), and the breeding occours with 
# the classical Pungett Square. 
# Case 1: two recessives -> 100% of a recessive
p_rec_rec = (n/total) * ((n-1)/(total-1)) * 1

# Case 2: one recessive and one heterozygous -> 50% recessive
p_rec_het = (((n/total) * (m/(total-1))) + ((m/total) * (n/(total-1)))) * 0.5

# Case 3: two heterozygous -> 25% recessive
p_het_het = (m/total) * ((m-1)/(total-1)) * 0.25

# Chance to born with the recessive fenotype is equal to
born_rec = p_het_het + p_rec_het + p_rec_rec

# Chance to born with the Dominant fonotype is equal to
born_dom = 1 - born_rec
print(f'{born_dom:.5f}')
