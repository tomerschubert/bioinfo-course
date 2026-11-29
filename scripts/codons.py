seq = "CCATGAAACGTTGGTAAGC"

gc = 0
for base in seq:
    if base == "G" or base == "C":
        gc = gc + 1
print("G+C bases:", gc)

codons = []
for i in range(0, len(seq), 3):
    codons.append(seq[i:i+3])
print(codons)
print(len(codons), codons[0], codons[-1])

start = seq.find("ATG")
print("start at", start)

for i in range(start, len(seq) - 2, 3):
    codon = seq[i:i+3]
    if codon in ["TAA", "TAG", "TGA"]:
        print("stop", codon, "at", i)
        print(seq[start:i+3])
        break