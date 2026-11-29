seq = "AAACCCGGT"
rc = seq[::-1].replace("A","t").replace("G","c").replace("C","g").replace("T","a").upper()
print(seq, "->", rc)
