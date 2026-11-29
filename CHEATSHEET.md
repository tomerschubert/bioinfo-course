# My bioinformatics cheat sheet

## Starting a session
| Command | What it does |
|---|---|
| `conda activate bioinfo` | turn on the course Python environment |
| `cd ~/bioinfo-course` | go to the project folder |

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
| Tab | auto-complete names |
| Ctrl + C | cancel / escape a stuck command |
| q | quit a viewer like `less`, `git log` or `(END)` |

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
