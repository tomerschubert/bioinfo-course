# My bioinformatics cheat sheet

## Starting a session
| Command | What it does |
|---|---|
| `conda activate bioinfo` | for Python scripts, in `~/bioinfo-course` |
| `conda activate rnaseq` | for the RNA-seq tools, in `~/yeast-rnaseq` |
| `cd ~/bioinfo-course` / `cd ~/yeast-rnaseq` | go to a project folder |

## Environments (conda)
An environment is a separate box of installed programs. Keeping tools in different boxes stops them from breaking each other. The active one shows in brackets at the start of the prompt, e.g. `(rnaseq)`.

| My environment | What's inside | Use it for |
|---|---|---|
| `bioinfo` | Python 3.12, Biopython, pandas, gh | my Python scripts and GitHub |
| `rnaseq` | FastQC 0.13, fastp 1.4, salmon 2.12 | the RNA-seq pipeline |

| Command | What it does |
|---|---|
| `conda activate name` / `conda deactivate` | turn an environment on / off |
| `conda env list` | list my environments (* = active) |
| `conda list` | list what's installed in the active one |
| `conda create -n rnaseq -c conda-forge -c bioconda fastqc fastp salmon` | make a new environment and install tools into it |
| `-c channel` | where conda looks for packages; bioconda = bio tools, conda-forge = everything else |
| `tool --version` | check a tool installed correctly |

Conda installs tools into its own folder (`/opt/anaconda3/envs/...`), so it doesn't matter which folder I'm in when installing.

## RNA-seq project (~/yeast-rnaseq)
- Dataset: PRJNA994119, yeast heat shock, single-end Illumina reads. Runs (SRR numbers) are listed in `samples.csv`.
- Core comparison: control A, B vs heat shock A, B.
- The tools, in pipeline order:

| Tool | Job |
|---|---|
| FastQC | quality report: is my data OK? |
| fastp | cleans reads (trims adapters and bad-quality ends) |
| salmon | matches reads to genes and counts them |

- Keep projects side by side, never one Git repo inside another.
- Run a script from another project with its full path: `python ~/bioinfo-course/scripts/fasta_stats.py file`

### Recipe: from nothing to quality reports
Run one line at a time. Replace SRR... with the run number from `samples.csv`.

| Step | Command | What it does |
|---|---|---|
| 1 | `conda activate rnaseq` | turn on the RNA-seq tools |
| 2 | `mkdir ~/yeast-rnaseq` then `cd ~/yeast-rnaseq` then `git init` | make the project and start Git |
| 3 | `mkdir -p data/raw results/fastqc` | make folders (`-p` = folders inside folders, no error if they exist) |
| 4 | `echo "data/" > .gitignore` then `echo "results/" >> .gitignore` | keep big files out of Git |
| 5 | `df -h ~` | check free disk space ("Avail") |
| 6 | `cd data/raw` | downloads go here |
| 7 | `curl -O https://ftp.sra.ebi.ac.uk/vol1/fastq/SRR252/0XX/SRRxxxxxxxx/SRRxxxxxxxx.fastq.gz` | download one sample's reads |
| 8 | `cd ~/yeast-rnaseq` | back to the project folder |
| 9 | `ls -lh data/raw` | check file sizes (each a few hundred MB) |
| 10 | `gunzip -c data/raw/SRR....fastq.gz \| head -8` | peek at the first 2 reads |
| 11 | `gunzip -c data/raw/SRR....fastq.gz \| wc -l` | count lines; divide by 4 = number of reads |
| 12 | `fastqc --outdir results/fastqc data/raw/*.fastq.gz` | quality report for every file (`*` = all matching files) |
| 13 | `open results/fastqc/SRR...._fastqc.html` | view a report in the browser |

### Downloading from ENA
- Link: ENA project page > row of the run > "FASTQ FTP" column > right-click > Copy Link.
- Change `ftp://` to `https://` (more reliable).
- `-O` is the capital letter O (keep the file's name). `-0` (zero) is something else.
- Link pattern for these runs: `.../vol1/fastq/SRR252/0` + last 2 digits + `/SRRnumber/SRRnumber.fastq.gz` (e.g. SRR25248676 is in `SRR252/076/`).
- Stuck at 0 bytes: Ctrl + C, run fewer downloads at once (ENA limits them), then up arrow + Enter to retry.
- `curl -C - -O URL` resumes a broken download.
- Cmd + T opens a new terminal tab (it starts in the home folder, so `cd` again).

### Reading a FASTQ file (4 lines per read)
| Line | Example | Meaning |
|---|---|---|
| 1 | `@SRR25248677.1 K00408:...:4:1101:3457:1297/1` | read name: run, read number, machine, lane, spot on the chip; `/1` = single-end |
| 2 | `TTGTCGTTGAAAG...` | the sequence (50 bases here) |
| 3 | `+` | separator |
| 4 | `?????...` | quality, one symbol per base; `?` = Q30 = 1 in 1,000 chance of error |

### Reading a FastQC report
- Basic Statistics: Total Sequences = number of reads; %GC should be ~40 for yeast (my genes: 40.2%).
- Must pass: Per base sequence quality, Per base N content, Adapter Content.
- Normal to fail in RNA-seq: Per base sequence content (uneven first ~10 bases from random priming) and Sequence Duplication Levels (busy genes give many identical reads).
- Samples can have different read numbers (my heat shock files are ~2x the controls), so never compare raw counts: normalise first (salmon TPM, DESeq2 later).

### My samples so far
| Run | Sample | Reads |
|---|---|---|
| SRR25248677 | Control A | 11,797,269 |
| SRR25248676 | Control B | 11,958,075 |
| SRR25248679 | Heat shock A | (to fill in) |
| SRR25248678 | Heat shock B | (to fill in) |

## Moving around (terminal)
| Command | What it does |
|---|---|
| `pwd` | show which folder I'm in |
| `ls` / `ls -lh` / `ls -a` | list files / with sizes / including hidden files |
| `cd folder` / `cd ..` / `cd` | go into a folder / up one / home |
| `mkdir name` | make a folder |
| `cp a b` | copy a file |
| `mv a b` | move or rename a file |
| `rmdir folder` | remove an empty folder |
| `rm file` | delete a file for good (no Trash!) |
| Tab | auto-complete names |
| Ctrl + C | cancel / escape a stuck command |
| q | quit a viewer like `less`, `git log` or `(END)` |
| `history \| grep word` | find old commands containing a word |
| Ctrl + R | search command history as you type |

## Looking at files
| Command | What it does |
|---|---|
| `cat file` | print the whole file |
| `head -5 file` / `tail -5 file` | first / last 5 lines |
| `less file` | scroll through a big file (q to quit) |
| `wc -l file` | count lines |
| `grep "text" file` | show lines containing text |
| `grep -c ">" file.fasta` | count sequences in a FASTA file |
| `cmd1 \| cmd2` | pipe: send output of cmd1 into cmd2 |
| `sort -n -k5` | sort lines by the 5th word, as numbers |
| `echo "x" > file` / `>> file` | write (overwrite) / append to a file |

## Downloading data
| Command | What it does |
|---|---|
| `curl -o name.fna.gz URL` | download a file and save it as name.fna.gz |
| `gunzip name.fna.gz` | unpack a .gz file |

## Python
| Command | What it does |
|---|---|
| `python` | interactive Python (`exit()` to leave) |
| `python scripts/myscript.py` | run a script |

- Strings: `len(seq)`, `seq[0:3]`, `seq[-3:]`, `seq[::-1]`, `seq.count("G")`, `seq.find("ATG")`, `seq.replace("A","t")`, `.upper()`
- Lists: `codons = []`, `codons.append(x)`, `codons[0]`, `codons[-1]`
- Loops: `for base in seq:` / `for i in range(0, len(seq), 3):`, `break` to stop
- If: `if x == "G" or x == "C":`, `if codon in ["TAA","TAG","TGA"]:`, `else:`
- Dictionaries: `table = {"ATG": "M"}`, `table["ATG"]`, `table.get(codon, "?")`
- Functions: `def translate(seq): ... return protein`
- Biopython: `SeqIO.parse("file.fasta", "fasta")`, `record.id`, `record.seq`, `Seq(s).translate()`

## Writing files (Python)
- Open for writing: `out = open("results/table.csv", "w")`, then `out.write("text\n")`, then `out.close()`
- `\n` = new line
- f-strings: `f"{gene},{len(seq)},{gc:.1f}\n"` puts values inside text; `:.1f` = 1 decimal place
- Built-ins for lists of numbers: `sum(x)`, `min(x)`, `max(x)`, `len(x)`, `round(n, 1)`

## Command-line tools (Python)
| Code | What it does |
|---|---|
| `import sys` / `import os` | load the system and file tools |
| `sys.argv` | list of words typed after `python`; `sys.argv[1]` = first argument |
| `len(sys.argv) != 2` | check the user gave exactly one argument (`!=` means "not equal") |
| `os.path.exists(path)` | does this file exist? |
| `sys.exit(1)` | stop the program (1 = something went wrong) |
| `os.makedirs("results", exist_ok=True)` | create a folder if it's missing |
| `os.path.basename("data/x.fa")` | just the file name: `x.fa` |

My tool: `python scripts/fasta_stats.py <fasta_file>` prints a summary and saves `results/<file>_stats.csv`.

## pandas
| Code | What it does |
|---|---|
| `import pandas as pd` | load pandas |
| `df = pd.read_csv("file.csv")` | load a table |
| `df.head()` / `df.shape` | first 5 rows / (rows, columns) |
| `df["gc"]` / `df["gc"].mean()` | one column / its average |
| `df.sort_values("length", ascending=False)` | sort, biggest first |
| `df[df["gc"] > 45]` | filter: keep rows where the condition is true |
| `len(df[df["gene"] == "unknown"])` | count rows that match |
| `df["gene"].value_counts()` | count each value, most common first |
| `pd.DataFrame({"name": names, "gc": gcs})` | build a table from lists |
| `df.to_csv("out.csv", index=False)` | save a table without row numbers |

The number on the left of pandas output is the row's original position (the index).

## Git
| Command | What it does |
|---|---|
| `git status` | what changed? |
| `git diff` | show exact changed lines |
| `git add file` / `git add .` | choose changes to save |
| `git commit -m "message"` | save a snapshot |
| `git push` | send commits to GitHub |
| `git log --oneline` | history |
| `git mv a b` | move/rename a tracked file |
| `git restore file` | undo uncommitted changes to a file |
| `.gitignore` | list of files Git should ignore (e.g. `data/*.fna*`) |

## Reading errors
- Read the **last line** of a traceback first: it says what went wrong.
- "No such file or directory": read the path in the error, run `pwd`.
- `dquote>` prompt: a quote isn't closed. Press Ctrl + C.
- `BrokenPipeError` after `| head`: harmless.
- `command not found: ❯`: don't copy the prompt symbol.
- `ModuleNotFoundError: No module named 'Bio'`: the environment isn't active. Run `conda activate bioinfo`.
- `>>>` prompt: you're inside interactive Python. Type `exit()` or press Ctrl + D.
- `KeyError` when slicing: you gave a dictionary where a string was expected.
- `Format string 'FASTA' should be lower case`: use `"fasta"`.
- Terminal does nothing after a command: it may be waiting for input (e.g. `grep` without a file). Press Ctrl + C.
- `UnavailableInvalidChannel ... 404`: the channel name is misspelled (it's `conda-forge`, with a dash).
- `Channel "defaults" has the following notices`: just announcements, not errors. Answer `y` at `Proceed ([y]/n)?`.
- `command not found: fastp` (or salmon, fastqc): the rnaseq environment isn't active.
- `fastqc: error: unrecognized arguments: -o`: my FastQC version wants `--outdir`. Read the usage list in the error for the right option names.
- curl prints `Warning: Binary output can mess up your terminal`: I typed `-0` (zero) instead of `-O` (letter).
- `gunzip: can't stat ... No such file`: the file isn't in this folder. Run `pwd` and `ls`.
- Yellow squiggle under an import in VS Code: Cmd + Shift + P, "Python: Select Interpreter", choose bioinfo.

## VS Code
- New file in the right place: right-click the folder, New File, type only the name.
- Cmd + S = save (a dot on the tab means unsaved). Cmd + Shift + V = Markdown preview.
