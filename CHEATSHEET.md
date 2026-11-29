My bioinformatics cheat sheet
Starting a session
conda activate bioinfo        # turn on the course Python environment
cd ~/bioinfo-course           # go to the project folder
Moving around (terminal)
Command	What it does
pwd	show which folder I'm in
ls / ls -lh / ls -a	list files / with sizes / including hidden files
cd folder / cd .. / cd	go into a folder / up one / home
mkdir name	make a folder
cp a b	copy a file
mv a b	move or rename a file
rmdir folder	remove an empty folder
Tab	auto-complete names
Ctrl + C	cancel / escape a stuck command
q	quit a viewer like less, git log or (END)
Looking at files
Command	What it does
cat file	print the whole file
head -5 file / tail -5 file	first / last 5 lines
less file	scroll through a big file (q to quit)
wc -l file	count lines
grep "text" file	show lines containing text
grep -c ">" file.fasta	count sequences in a FASTA file
cmd1 | cmd2	pipe: send output of cmd1 into cmd2
sort -n -k5	sort lines by the 5th word, as numbers
echo "x" > file / >> file	write (overwrite) / append to a file
Downloading data
curl -o name.fna.gz <URL>     # download and save as name.fna.gz
gunzip name.fna.gz            # unpack a .gz file
Python
python                        # interactive Python (exit() to leave)
python scripts/myscript.py    # run a script
Strings: len(seq), seq[0:3], seq[-3:], seq[::-1], seq.count("G"), seq.find("ATG"), seq.replace("A","t"), .upper()
Lists: codons = [], codons.append(x), codons[0], codons[-1]
Loops: for base in seq: / for i in range(0, len(seq), 3):, break to stop
If: if x == "G" or x == "C":, if codon in ["TAA","TAG","TGA"]:, else:
Dictionaries: table = {"ATG": "M"}, table["ATG"], table.get(codon, "?")
Functions: def translate(seq): ... return protein
Biopython: SeqIO.parse("file.fasta", "fasta"), record.id, record.seq, Seq(s).translate()
Git
Command	What it does
git status	what changed?
git diff	show exact changed lines
git add file / git add .	choose changes to save
git commit -m "message"	save a snapshot
git push	send commits to GitHub
git log --oneline	history
git mv a b	move/rename a tracked file
git restore file	undo uncommitted changes to a file
.gitignore	list of files Git should ignore (e.g. data/*.fna*)
Reading errors
Read the last line of a traceback first: it says what went wrong.
"No such file or directory": read the path in the error, run pwd.
dquote> prompt: a quote isn't closed. Press Ctrl + C.
BrokenPipeError after | head: harmless.
command not found: ❯: don't copy the prompt symbol.
Only one thing: we added one line to .gitignore. At the start of Lesson 4 you ran:

echo "data/*.fna*" >> ../.gitignore
So the file went from 1 line to 2:

.DS_Store
data/*.fna*
The new line tells Git to ignore any file in data/ whose name contains .fna, like yeast_cds.fna and the .fna.gz download. The genome file stays on your laptop but never goes to GitHub.

You can see the change yourself:

git diff .gitignore
It shows the new line with a +. Committing it saves that rule in your project history.

(Your gc_content.py edit was undone by git restore, so that file is back to exactly how it was.)

2m ago
is there a way i can store the stuff i learned in terminal? So that i can refer to it later

now
Yes! The best place is inside your project, as a notes file. It’s searchable and backed up on GitHub, and it shows employers you document your work.

I’ve made a starter cheat sheet with everything from week 1 and today: terminal, files, pipes, Python, Git, and how to read errors. It’s attached here as cheatsheet.md.

To add it to your project:

In VS Code, right-click the top-level area of the sidebar, choose New File, and name it CHEATSHEET.md.
Open the attached file, copy everything, paste it into the new file, and save.
Commit it together with your .gitignore change:
git add .
git commit -m "Add cheat sheet, ignore data"
git push
Make it yours: add notes in your own words as you go. Writing it yourself is what makes it stick.

Two terminal tricks for finding old commands:

history | grep curl shows every past command that contained “curl”.
Ctrl + R, then start typing, searches your history as you type. Press Enter to reuse the command it finds.

md
cheatsheet.md

now


