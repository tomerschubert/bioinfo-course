from Bio.Data import CodonTable
full = CodonTable.unambiguous_dna_by_id[1].forward_table

codon_table = {"ATG": "M", "AAA": "K", "CGT": "R", "TGG": "W", "TAA": "*"}

print(codon_table["ATG"])
print(len(codon_table))
print(codon_table.get("GGG", "?"))

print(len(full))

def translate(seq):
    protein = ""
    for i in range(0, len(seq) - 2, 3):
        codon = seq[i:i+3]
        if codon in ["TAA", "TAG", "TGA"]:
            protein = protein + "*"
        else:
            protein = protein + full.get(codon, "?")
    return protein

print(translate("ATGAAACGTTGGTAA"))
print(translate("ATGGGGTAA"))


from Bio.Seq import Seq
print(Seq("ATGGCGTACGTTAGCTAA").translate())
print(translate("ATGGCGTACGTTAGCTAA"))