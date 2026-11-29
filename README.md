# bioinfo-course

My hands-on journey into bioinformatics with Python and Biopython.

## Scripts
- `scripts/gc_content.py` – Finds GC% and length of each sequence in a FASTA file
- `scripts/revcomp.py` – Creates a reverse complement of a DNA sequence
- `scripts/codons.py` – Splits DNA into codons and finds the first open reading frame (ATG to stop)
- `scripts/translate.py` – Translates DNA to protein with a codon dictionary; output matches Biopython
- `scripts/gene_table.py` – Turns a genome FASTA into a CSV table of gene name, length and GC%
- `scripts/explore.py` – Explores that table with pandas: averages, sorting and filtering

## Data
The yeast (*S. cerevisiae*, R64) protein-coding sequences come from NCBI and are not stored in this repository. To download them into `data/`:

```
cd data
curl -o yeast_cds.fna.gz https://ftp.ncbi.nlm.nih.gov/genomes/all/GCF/000/146/045/GCF_000146045.2_R64/GCF_000146045.2_R64_cds_from_genomic.fna.gz
gunzip yeast_cds.fna.gz
```

## First findings on the yeast genome
- 6,027 protein-coding genes; 733 of them have no gene name yet
- Average GC content of genes: 40.2%
- Longest gene: REA1 (midasin), 14,733 bp
- Most GC-rich gene: SRX1 (sulfiredoxin), 59.1%

## How to run
```
conda activate bioinfo
python scripts/gc_content.py
python scripts/gene_table.py
python scripts/explore.py
```
