import sys
import os
from Bio import SeqIO
import pandas as pd

def gc_percent(seq):
    gc = seq.count("G") + seq.count("C")
    return gc / len(seq) * 100


def get_name(record):
    desc = record.description
    if "[gene=" in desc:
        start = desc.find("[gene=") + 6
        end = desc.find("]", start)
        return desc[start:end]
    return record.id

if len(sys.argv) != 2:
    print("Usage: python scripts/fasta_stats.py <fasta_file>")
    sys.exit(1)

fasta_file = sys.argv[1]

if not os.path.exists(fasta_file):
    print("Error: file not found:", fasta_file)
    sys.exit(1)

names = []
lengths = []
gcs = []

for record in SeqIO.parse(fasta_file, "fasta"):
    names.append(get_name(record))
    lengths.append(len(record.seq))
    gcs.append(gc_percent(record.seq))

print("File:", fasta_file)
print("Sequences:", len(names))
print("Total length:", sum(lengths))
print("Shortest:", min(lengths))
print("Longest:", max(lengths))
print("Average length:", round(sum(lengths) / len(lengths), 1))
print("Average GC%:", round(sum(gcs) / len(gcs), 1))

table = pd.DataFrame({"name": names, "length": lengths, "gc": gcs})
table["gc"] = table["gc"].round(1)

os.makedirs("results", exist_ok=True)
base = os.path.basename(fasta_file)
out_file = "results/" + base + "_stats.csv"
table.to_csv(out_file, index=False)
print("Saved table to", out_file)