from Bio import SeqIO

out = open("results/gene_stats.csv", "w")
out.write("gene,length,gc\n")

for record in SeqIO.parse("data/yeast_cds.fna", "fasta"):
    desc = record.description
    if "[gene=" in desc:
        start = desc.find("[gene=") + 6
        end = desc.find("]", start)
        gene = desc[start:end]
    else:
        gene = "unknown"

    seq = record.seq
    gc = (seq.count("G") + seq.count("C")) / len(seq) * 100
    out.write(f"{gene},{len(seq)},{gc:.1f}\n")

out.close()
print("done")