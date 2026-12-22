# My bioinformatics cheat sheet

## Starting a session
| Command | What it does |
|---|---|
| `conda activate bioinfo` | for Python scripts, in `~/bioinfo-course` |
| `conda activate rnaseq` | for the RNA-seq tools, in `~/yeast-rnaseq` |
| `conda activate opentrons` | for robot protocols, in `~/opentrons-qpcr` |
| `conda activate deseq2` | for running R scripts by hand (Snakemake switches to it on its own) |
| `conda activate nextflow` | for Nextflow and nf-core, in `~/nextflow-practice` |
| `cd ~/bioinfo-course` / `cd ~/yeast-rnaseq` / `cd ~/opentrons-qpcr` | go to a project folder |

## Environments (conda)
An environment is a separate box of installed programs. Keeping tools in different boxes stops them from breaking each other. The active one shows in brackets at the start of the prompt, e.g. `(rnaseq)`.

| My environment | What's inside | Use it for |
|---|---|---|
| `bioinfo` | Python 3.12, Biopython, pandas, gh | my Python scripts and GitHub |
| `rnaseq` | FastQC, fastp, salmon, Snakemake, MultiQC, pandas, Biopython, graphviz | the whole RNA-seq pipeline |
| `opentrons` | Python 3.12, opentrons, pytest, gh | Opentrons protocols in `~/opentrons-qpcr` |
| `deseq2` | R, DESeq2, ggplot2, ggrepel, pheatmap | statistics and plots in `~/yeast-rnaseq` |
| `nextflow` | Nextflow, nf-core tools, FastQC, fastp | `~/nextflow-practice` (nf-core pipelines bring their own tools in Docker) |

| Command | What it does |
|---|---|
| `conda activate name` / `conda deactivate` | turn an environment on / off |
| `conda env list` | list my environments (* = active) |
| `conda list` | list what's installed in the active one |
| `conda create -n rnaseq -c conda-forge -c bioconda fastqc fastp salmon` | make a new environment and install tools into it |
| `-c channel` | where conda looks for packages; bioconda = bio tools, conda-forge = everything else |
| `tool --version` | check a tool installed correctly |
| `conda env create -f environment.yml` | make an environment from a project's recipe file |
| `conda env export -n deseq2 --from-history > environment-deseq2.yml` | save an environment's recipe (only the packages I asked for) |
| `conda run -n deseq2 Rscript x.R` | run one command inside another environment without switching |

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
| MultiQC | combines all FastQC and fastp reports into one page |
| DESeq2 (R) | tests which genes really changed, using raw counts and replicates |
| Snakemake | runs all the steps in order, and only reruns what changed |

- Keep projects side by side, never one Git repo inside another.
- Run a script from another project with its full path: `python ~/bioinfo-course/scripts/fasta_stats.py file`

### Running the pipeline with Snakemake (the normal way now)
Run from `~/yeast-rnaseq` with `conda activate rnaseq`. The recipes below are the manual steps that Snakemake now does for me.

| Command | What it does |
|---|---|
| `snakemake -n` | dry run: show what would run and why, without running |
| `snakemake -c 4` | run everything that's missing or out of date, using 4 cores |
| `snakemake -c 4 --forceall` | redo every step |
| `snakemake -c 4 --forcerun deseq2` | redo one rule and everything after it |
| `snakemake --rulegraph \| dot -Tpng > docs/pipeline.png` | draw the pipeline diagram |
| `open results/multiqc/multiqc_report.html` | open the combined QC report |

Files: `Snakefile` (the rules), `config.yaml` (settings), `samples.csv` (sample list), `environment.yml` (tools), `environment-deseq2.yml` (R tools).

- `rule all` lists the FINAL files I want. Snakemake works backwards and makes everything in between.
- A rule's inputs = every file the script reads; outputs = every file it writes, with the exact names the script uses.
- One script = one rule, even if it makes several files.

### R and DESeq2
Run R scripts with `conda activate deseq2` then `Rscript scripts/x.R`. In the pipeline: rules `deseq2`, `volcano`, `pca_heatmap`.

| R | What it does | Python version |
|---|---|---|
| `x <- 5` | store a value | `x = 5` |
| `read.csv("f.csv")` | load a table | `pd.read_csv` |
| `df$col` | one column | `df["col"]` |
| `df[rows, cols]` | pick rows and columns (blank = all) | `df.loc[...]` |
| `head(df, 10)` / `dim(df)` | first rows / rows and columns | `df.head(10)` / `df.shape` |
| `x[1]` | first item (R counts from 1!) | `x[0]` |
| `order(a, -abs(b))` | sort by a, then by biggest b | `sort_values` |
| `library(DESeq2)` | load a package | `import` |
| `saveRDS(x, "f.rds")` / `readRDS("f.rds")` | save / load any R object | pickle |

DESeq2 recipe: raw counts (salmon NumReads, rounded, not TPM) + sample table with condition (control as reference) -> `DESeqDataSetFromMatrix` -> `DESeq` -> `results`.

| Column | Meaning |
|---|---|
| `baseMean` | average normalized count (how highly expressed) |
| `log2FoldChange` | 1 = 2x up, 3.3 = 10x up, -1 = 2x down |
| `padj` | adjusted p-value; < 0.05 = significant. SMALLER = more significant |

- Significant does not mean big: with deep data tiny changes are significant. Use padj < 0.05 AND |log2FC| > 1.
- Huge log2FC but not significant = gene with very few reads (noise).
- Volcano plot: x = log2FC, y = -log10(padj); higher = more significant (y 10 = p 1e-10).
- PCA: each sample is a dot; PC1 = the biggest difference. Replicates should sit together.
- Heatmap: red/blue = above/below that gene's average; the trees (dendrograms) join similar rows/columns.
- My results: 4,546 significant, 2,188 more than 2x; PC1 99% = heat shock vs control.

How a rule looks (indent: 4 spaces for `input:` etc., 8 for their contents):

    rule fastp:
        input:
            "data/raw/{run}.fastq.gz"
        output:
            fastq="data/clean/{run}.fastq.gz",
            json="results/fastp/{run}.json"
        params:
            options=config["fastp_options"]
        shell:
            "fastp -i {input} -o {output.fastq} --json {output.json} {params.options}"

| Word | Meaning |
|---|---|
| rule | one step: output made from input with a command |
| `{run}` | wildcard: filled in with each sample ID |
| `expand("x/{run}.txt", run=RUNS)` | list of files, one per sample |
| `rule all` | first rule; lists the final files I want |
| `{output.fastq}` | a named output; same for input and params |
| `threads: 4` / `{threads}` | cores a rule may use |
| `directory(...)` | output is a whole folder |
| `config["name"]` | a setting from `config.yaml` |
| "Nothing to be done" | everything is up to date |
| "Code/params have changed" | I edited a rule, so its outputs (and everything after) rerun |
| "missing provenance/metadata" | files made outside Snakemake; `--forceall` once fixes it |

### Asking an AI for pipeline code
A good request names: the inputs (all samples or one?), the exact output file and folder (never an existing file!), the tool and its settings, and how it joins the pipeline (add it to `rule all`). Then read the code and predict what `snakemake -n` will do before running it.

### Recipe part 1: download and quality check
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

ENA's files had `?` on every base (flattened quality). NCBI's copy (Heat Shock A) has the real, varying scores.

### Reading a FastQC report
- Basic Statistics: Total Sequences = number of reads; %GC should be ~40 for yeast (my genes: 40.2%).
- Must pass: Per base sequence quality, Per base N content, Adapter Content.
- Normal to fail in RNA-seq: Per base sequence content (uneven first ~10 bases from random priming) and Sequence Duplication Levels (busy genes give many identical reads).
- Samples can have different read numbers (my heat shock files are ~2x the controls), so never compare raw counts: normalise first (salmon TPM, DESeq2 later).

### Plan B: download from NCBI (when ENA is slow)
| Command | What it does |
|---|---|
| `conda create -n sra -c conda-forge -c bioconda sra-tools` | install the NCBI tool in its own environment (once) |
| `conda activate sra` | turn it on |
| `fasterq-dump --progress SRR25248679` | download and convert to plain `.fastq` (big, ~6 GB) |
| `gzip SRR25248679.fastq` | compress to `.fastq.gz` (silent, takes minutes; done when the prompt returns) |
| `gunzip -t file.fastq.gz` | check a gz file is complete (no output = OK) |

### Recipe part 2: clean and count
Run from `~/yeast-rnaseq`.

| Step | Command | What it does |
|---|---|---|
| 14 | `conda activate rnaseq` | tools environment |
| 15 | `mkdir -p data/clean results/fastp` | folders for clean reads and reports |
| 16 | fastp loop (below) | clean all samples |
| 17 | `mkdir -p ref` then `cp ~/bioinfo-course/data/yeast_cds.fna ref/` | gene sequences for salmon |
| 18 | `echo "ref/" >> .gitignore` | keep reference files out of Git |
| 19 | `salmon index -t ref/yeast_cds.fna -i ref/salmon_index -k 25` | build the lookup table (once) |
| 20 | salmon loop (below) | count reads per gene for all samples |
| 21 | `conda activate bioinfo` then `python scripts/merge_counts.py` | one table with gene names + fold change -> `results/tpm_table.csv` |

fastp loop (type each fastp/salmon command as ONE line):

    for run in SRR25248677 SRR25248676 SRR25248679 SRR25248678
    do
    fastp -i data/raw/$run.fastq.gz -o data/clean/$run.fastq.gz --html results/fastp/$run.html --json results/fastp/$run.json --cut_front --cut_tail
    done

salmon loop:

    for run in SRR25248677 SRR25248676 SRR25248679 SRR25248678
    do
    salmon quant -i ref/salmon_index -l A -r data/clean/$run.fastq.gz -p 4 -o results/salmon/$run
    done

### Shell for loops
- `for run in A B C` / `do` / ... / `done`: repeat the commands once per item.
- `$run` = "the value of the variable run" (like a Python variable).
- The prompt shows `for>` while it waits for `done`.
- `\` at the end of a line = "command continues on the next line". Nothing (not even a space) may come after it. Safer: write the command on one line.
- `cmd1 && cmd2` runs cmd2 only if cmd1 worked.

### fastp options and output
| Option | Meaning |
|---|---|
| `-i` / `-o` | input / output reads |
| `--html` / `--json` | report for me / for programs (MultiQC) |
| `--cut_front --cut_tail` | trim weak bases from both ends (window of 4 bases, average below Q20) |

- Read the "Filtering result" block: reads passed, failed (low quality, too many N, too short).
- My data: >99.99% of reads kept, no adapters, duplication 65-75% (normal for RNA-seq).
- Q20 / Q30 = share of bases at least that good. Above ~80% Q30 is good.

### salmon options and output
| Option | Meaning |
|---|---|
| `salmon index -t genes.fna -i folder -k 25` | build the index; `-k` = piece length (smaller for short reads) |
| `salmon quant -i index` | count reads against the index |
| `-l A` | detect library type automatically (mine: SR = stranded) |
| `-r file` | single-end reads |
| `-p 4` | use 4 processor cores |
| `-o folder` | output folder per sample |

- The "quantified (xx%)" line = share of reads assigned to genes. 80-90% is good (mine: 84-87%).
- Output: `results/salmon/<run>/quant.sf`, one row per gene.

| quant.sf column | Meaning |
|---|---|
| Name | ID from the FASTA header (`..._cds_NP_xxxxxx.x_n`; the NP part is the protein ID) |
| Length / EffectiveLength | gene length / length adjusted for where reads can land |
| TPM | expression normalised for gene length and sequencing depth: compare THIS between samples |
| NumReads | raw read count (can be a fraction when a read matches 2 genes) |

- Top genes: `sort -k5 -gr results/salmon/<run>/quant.sf | head -5`
- Gene name for an ID: `grep "NP_011708.3" ref/yeast_cds.fna` (look for `[gene=...]`)
- One gene in all samples: `grep "NP_116640.1" results/salmon/*/quant.sf`
- Fold change = heat shock / control (TPM averages). 55 = 55x up, 0.1 = 10x down. `+1` on both sides avoids dividing by 0.

## Opentrons project (~/opentrons-qpcr)
Robot: Opentrons **Flex** (the current `opentrons` package only simulates the Flex; OT-2 needs separate software).

| Command | What it does |
|---|---|
| `opentrons_simulate protocols/x.py` | run a protocol on the laptop; prints every step |
| `python scripts/resource_summary.py protocols/x.py` | tips used and uL taken from each tube |
| `pytest` | run all tests on all protocols (dot = pass, F = fail) |

A protocol's skeleton:

    from opentrons import protocol_api
    metadata = {"protocolName": "Name", "author": "Tomer"}
    requirements = {"robotType": "Flex", "apiLevel": "2.20"}

    def run(protocol: protocol_api.ProtocolContext):
        tips = protocol.load_labware("opentrons_flex_96_tiprack_200ul", "C1")
        plate = protocol.load_labware("corning_96_wellplate_360ul_flat", "D2")
        trash = protocol.load_trash_bin("A3")
        pipette = protocol.load_instrument("flex_1channel_1000", "right", tip_racks=[tips])
        pipette.transfer(100, plate["A1"], plate["A2"])

| Word | Meaning |
|---|---|
| deck slots | Flex grid: rows A to D, columns 1 to 3 (e.g. "C1"); trash usually A3 |
| `load_labware(name, slot)` | put a plate / tip rack / tube rack / reservoir on the deck |
| `plate["A1"]` | one well |
| `plate.rows()[0]` | list of wells across row A (A1..A12) |
| `plate.wells()[i]` | counts DOWN the columns: A1, B1, C1 ... H1, A2 |
| `transfer(vol, source, dest)` | pick up tip, aspirate, dispense, drop tip (lists are paired up) |
| `distribute(vol, source, [wells])` | aspirate once, dispense into many wells; adds a `disposal_volume` (pipette minimum, 5 uL) that is blown out into the trash |
| `new_tip="once"` | default: one tip for the whole call |
| `new_tip="always"` | new tip per aspirate (with distribute, that can still be one tip for many wells!) |
| `mix_after=(3, 50)` | after dispensing, mix 3 times with 50 uL |
| `pick_up_tip()`, `aspirate(v, where)`, `dispense(v, where)`, `drop_tip()` | the basic steps, for things transfer can't do (e.g. dispense into the trash) |
| `protocol.comment(f"...")` | print my own note in the simulation |

Lab logic the simulator does NOT check (my job, or the tests'):
- Off-by-one: Python counts from 0, so sample number 4 is `rows()[3]` = row D.
- Negative volumes (e.g. a sample more dilute than the target) run silently.
- An overdrawn tube (needs more than it holds) runs silently.
- Cross-contamination: a tip that touches one gene's master mix must not go into another gene's wells.
- Hidden defaults (new_tip, disposal_volume): read the simulation output, check the docs, or ask the AI what defaults it uses.

Normalization (C1V1 = C2V2): sample vol = target conc x final vol / sample conc; water = final vol - sample vol.

## Nextflow and nf-core (~/nextflow-practice)
Nextflow thinks in **channels**: data flows from one **process** to the next. Snakemake thinks in files (which output comes from which input). Repo: https://github.com/tomerschubert/nextflow-practice

| Command / word | What it means |
|---|---|
| `nextflow run main.nf` | run my own pipeline |
| `-resume` | reuse finished jobs (cached) and only run what changed |
| `process NAME { input / output / script }` | one step; `publishDir "results/x", mode: 'copy'` copies its output somewhere readable |
| `channel.fromPath("data/*.fastq.gz")` | a channel with one item per file; each item becomes its own job |
| `emit: reads` then `FASTP.out.reads` | name a process output so the next process can use it |
| `work/ab/12cd...` | each job's folder: `.command.sh` (what ran), `.command.err` (errors), `.exitcode` |
| exit status 127 | the tool isn't installed (in the env, or in the container) |
| `docker run hello-world` | test Docker. Image = the downloaded tool box; container = one running copy |
| `nf-core pipelines list` | list nf-core pipelines (stars, latest version) |
| `-profile test,docker` | run a pipeline's tiny built-in test data, with Docker containers |
| `-c local.config` | extra settings; mine caps jobs at 4 CPUs / 7 GB so they fit my Mac |
| `--input samplesheet.csv` | nf-core samplesheet: `sample,fastq_1,fastq_2,strandedness` (empty fastq_2 = single-end, `auto` = let salmon decide) |

My nf-core/rnaseq run on the 4 yeast samples (from `~/nextflow-practice/yeast`, one line):
`nextflow run ../rnaseq-3.28.0 -profile docker -c local.config --input samplesheet.csv --outdir results --fasta ref/<genome>.fa.gz --gtf ref/<genes>.gtf.gz --trimmer fastp --skip_alignment --pseudo_aligner salmon`
- `--trimmer fastp` = fastp instead of Trim Galore; `--skip_alignment --pseudo_aligner salmon` = salmon only, no STAR. 45 jobs, 17 min.
- Output: `results/salmon/salmon.merged.gene_tpm.tsv` (and `gene_counts`), `results/multiqc/`.
- Strandedness: `grep expected_format results/salmon/<sample>/lib_format_counts.json` (SF forward, SR reverse, U unstranded). My data = SR.
- nf-core vs Snakemake: TPM ~4-5% different (different reference), fold change the same.
- Ensembl GTF: the file number isn't the release number (release-116 has `...R64-1-1.63.gtf.gz`). List the folder to find the name.
- Pulling a pipeline was very slow: `git clone --depth 1 --branch 3.28.0 https://github.com/nf-core/rnaseq.git rnaseq-3.28.0`, then `nextflow run ./rnaseq-3.28.0 ...`.

## Disk space
Tools and intermediate files are huge, results are small (nf-core run: 27 GB of Docker images + 2.8 GB `work/` for 19 MB of results). Before a run, skip steps I don't need (Docker only downloads images for steps that run). After checking results, clean up.

| Command | What it does |
|---|---|
| `df -h ~` | how much free disk the Mac has |
| `du -sh folder` | how big a folder is |
| `docker system df` | how much Docker images take |
| `nextflow clean -f` | delete the last run's `work/` folders (can't `-resume` it after) |
| `docker image prune -a` | delete all unused Docker images (they download again if needed) |
| `conda clean --all` | delete conda's download cache (environments keep working) |

Habit: measure, delete what can be regenerated (downloads, `work/`, images, caches), measure again. Never delete raw data or results I can't remake.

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
| `pd.read_csv("quant.sf", sep="\t")` | read a tab-separated file |
| `df["gene"] = df["Name"].map(my_dict)` | new column by looking up each value in a dictionary |
| `df[["gene", "TPM"]]` | pick several columns (double brackets) |
| `df.insert(0, "gene", values)` | add a column at position 0 (first) |
| `df["mean"] = (df["a"] + df["b"]) / 2` | calculate a new column from others |

The number on the left of pandas output is the row's original position (the index).

## Git
| Command | What it does |
|---|---|
| `git status` | what changed? |
| `git diff` | show exact changed lines |
| `git add file` / `git add .` | choose changes to save |
| `git commit -m "message"` | save a snapshot |
| `git push` | send commits to GitHub |
| `gh repo create name --public --source=. --push` | make a new GitHub repo from this folder and upload it |
| `git log --oneline` | history |
| `git mv a b` | move/rename a tracked file |
| `git rm file` | delete a tracked file and record the deletion |
| `git restore file` | undo uncommitted changes to a file |
| `.gitignore` | list of files Git should ignore (e.g. `data/*.fna*`) |
| `echo "x/" >> .gitignore` | add a line (`>>` adds; `>` replaces the whole file!) |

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
- `undefined option: --htmlresults/...` (plus a huge help text): a space is missing. Only the FIRST line of a long error matters.
- `command not found: --html`: a `\` line break failed (space after it). Put the command on one line.
- `cp: ref: No such file or directory`: the folder doesn't exist yet (`mkdir -p ref` first). When errors come in a chain, fix the first one.
- `zsh: permission denied: scripts/x.py`: I forgot `python` at the start.
- `No module named 'pandas'` in yeast-rnaseq: Python scripts need `conda activate bioinfo`; tools need `rnaseq`.
- Script output didn't change after editing: not saved, or VS Code was editing a copy in another folder (hover over the tab to see its path).
- `Workflow defines configfile config.yaml but it is not present`: the file isn't saved in the project folder. Check with `ls`.
- Snakemake `IndentationError` / `SyntaxError`: `input:`, `output:`, `params:`, `shell:` must line up; a comma is missing between list items.
- `multiqc: command not found` / exit status 127: the tool isn't installed in the active environment.
- `opentrons_simulate: error: can't open 'protocols/x.py'`: wrong folder (`pwd`) or wrong file name (type the start and press Tab).
- `This protocol is designed for an OT-2 robot`: use `"robotType": "Flex"` and Flex labware/slots.
- `TypeError` on a `transfer(...)` into the trash: transfer only takes wells; use aspirate/dispense/drop_tip.
- `gh repo ... unknown flag`: a word is missing (e.g. `create`); read the usage line.
- `git status` in my home folder lists everything: `git init` ran in the wrong folder.
- Stuck in a screen full of `~` (git log): press `q`.
- Snakemake `MissingInputException` with two file names glued together (`...htmlresults/...`): a comma is missing between list items.
- Snakemake "missing provenance/metadata": files were made by hand, not by Snakemake. Not an error; `--forcerun rule` makes them properly.
- `MissingOutputException`: the rule's output name doesn't match what the script actually saves.
- Many padj = 0 and a "top 10" in chromosome order: p-values too small to store; sort ties with a second column.
- ggrepel "unlabeled data points (too many overlaps)": add `max.overlaps = Inf`.
- `zsh: command not found: code`: use `open -a "Visual Studio Code" file`, or in VS Code Cmd + Shift + P, "Shell Command: Install 'code' command in PATH".
- Red squiggles in a Snakefile: VS Code thinks it's plain Python; ignore, or install the Snakemake extension.
- Yellow squiggle under an import in VS Code: Cmd + Shift + P, "Python: Select Interpreter", choose bioinfo.
- Nextflow `Cannot find script file: ../rnaseq-3.28.0` / `configuration file does not exist`: wrong folder. Relative paths only work from where the command expects; run `pwd`.
- Nextflow `Process X terminated with an error exit status (127)`: the tool is missing in the environment (or Docker isn't running).
- `command not found: docker` right after installing: open Docker Desktop, then a new terminal tab.
- `command not found: nf-core`: the `nextflow` env isn't active (and it's `nf-core pipelines list`, plural).
- curl downloads a tiny file / 404 Not Found: the URL is wrong. List the folder and copy the real file name.

## VS Code
- New file in the right place: right-click the folder, New File, type only the name.
- Cmd + S = save (a dot on the tab means unsaved). Cmd + Shift + V = Markdown preview.
- File > Open Folder: open the project I'm working on (the sidebar title shows which). Run scripts from the terminal with `python ...`, not the play button, so I know which folder they run from.
