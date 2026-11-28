from Bio import SeqIO

# calculates GC% for each gene
# Go through each sequence in the FASTA file
for record in SeqIO.parse("data/genes.fasta", "fasta"):
    seq = record.seq
    gc = (seq.count("G") + seq.count("C")) / len(seq) * 100
    print(record.id, "length:", len(seq), "GC%:", round(gc, 1))
    