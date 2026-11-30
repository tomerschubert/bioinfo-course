# bioinfo-course

My hands-on journey into bioinformatics with Python and Biopython.

## Main tool: [`fasta_stats.py`](scripts/fasta_stats.py)
A command-line tool that summarises any FASTA file and saves a per-sequence table.

```
conda activate bioinfo
python scripts/fasta_stats.py data/yeast_cds.fna
```

Example output on the yeast protein-coding genes:

```
File: data/yeast_cds.fna
Sequences: 6027
Total length: 8825064
Shortest: 51
Longest: 14733
Average length: 1464.3
Average GC%: 40.2
Saved table to results/yeast_cds.fna_stats.csv
```

The table has one row per sequence with its name, length and GC%. If the file name is missing or wrong, the tool prints a short help message instead of crashing.

## Other scripts (step by step from the course)
- [`scripts/gc_content.py`](scripts/gc_content.py) – Finds GC% and length of each sequence in a FASTA file
- [`scripts/revcomp.py`](scripts/revcomp.py) – Creates a reverse complement of a DNA sequence
- [`scripts/codons.py`](scripts/codons.py) – Splits DNA into codons and finds the first open reading frame (ATG to stop)
- [`scripts/translate.py`](scripts/translate.py) – Translates DNA to protein with a codon dictionary; output matches Biopython
- [`scripts/gene_table.py`](scripts/gene_table.py) – Turns a genome FASTA into a CSV table of gene name, length and GC%
- [`scripts/explore.py`](scripts/explore.py) – Explores that table with pandas: averages, sorting and filtering

## Skills practised
My notes on everything below are in the [cheat sheet](CHEATSHEET.md).

- **Terminal:** navigating folders, inspecting big files without opening them (`head`, `less`, `wc`, `grep`), combining tools with pipes (`|`, `sort`, `tail`), downloading data with `curl`
- **Python:** strings and slicing, lists, loops and `if`, dictionaries, functions, reading command-line arguments (`sys.argv`), handling bad input, writing files
- **Biopython:** reading FASTA files with `SeqIO`, translating DNA, using the standard codon table
- **pandas:** building tables, sorting, filtering and counting, saving CSV files
- **Git and GitHub:** commits, `.gitignore` for large data, keeping a project documented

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

## How to run the other scripts
```
conda activate bioinfo
python scripts/gc_content.py
python scripts/gene_table.py
python scripts/explore.py
```
