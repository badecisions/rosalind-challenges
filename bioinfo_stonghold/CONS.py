# Consensus and Profile - Bioinformatics Stronghold

# Given: A collection of at most 10 DNA strings of equal length (at most 1 kbp) in FASTA format.
# Return: A consensus string and profile matrix for the collection. (If several possible consensus strings exist, then you may return any one of them.)

# variables
seqs = []
num_a = []
num_c = []
num_t = []
num_g = []
prof_nt = {'A':num_a, 'C':num_c, 'G':num_g, 'T':num_t}
temp_nt = []
consensus = []
num_seqs = 0
seq_temp = ''

# reading the file
with open("inputs/rosalind_cons.txt", "r") as file:
    for line in file:
        if line[0] != '>':
            seq_temp += line.strip()
        elif line[0] == '>':
            if num_seqs == 0:
                num_seqs += 1
                pass
            else:
                seqs.append(seq_temp)
                seq_temp = ''
                num_seqs += 1

if num_seqs > len(seqs):
    seqs.append(seq_temp)

# for loop to compare presence of each nt in that position
for i in range(0, len(max(seqs))):
    for nt in range(0, len(seqs)):
        temp_nt.append(seqs[nt][i])

    num_a.append(temp_nt.count("A"))
    num_c.append(temp_nt.count("C"))
    num_t.append(temp_nt.count("T"))
    num_g.append(temp_nt.count("G"))

    # generating the consensus sequence
    if num_a[i] == max(num_a[i], num_c[i], num_t[i], num_g[i]):
        consensus.append("A")
    elif num_c[i] == max(num_a[i], num_c[i], num_t[i], num_g[i]):
        consensus.append("C")
    elif num_t[i] == max(num_a[i], num_c[i], num_t[i], num_g[i]):
        consensus.append("T")
    elif num_g[i] == max(num_a[i], num_c[i], num_t[i], num_g[i]):
        consensus.append("G")

    # cleaning the temp list
    temp_nt = []

# priting the result
print("".join(consensus))
print(f"A: {" ".join(str(a) for a in prof_nt['A'])}")
print(f"C: {" ".join(str(c) for c in prof_nt['C'])}")
print(f"T: {" ".join(str(t) for t in prof_nt['T'])}")
print(f"G: {" ".join(str(g) for g in prof_nt['G'])}")
