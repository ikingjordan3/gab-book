# The human genome

The two sections in this chapter provide an overview of the human genome and describe how sequence
data are represented in bioinformatics data and analysis. The first section, *Computing the human
genome*, uses computation as a metaphor to describe the structure and function of the human genome in
terms of the storage, copying, and execution of information. The second section, *Human reference
genome*, provides an overview of the scale and organization of the genome, detailing the development
of the reference sequence over the last 25 years and how it is used to ground human genome analyses.

As with every chapter, students should work through the modules in order, each of which ends with a
short self-check quiz.

| Lecture | Module | After this module you should be able to… |
|---|---|---|
| Computing the human genome | {doc}`In the beginning there was computation <beginning-computation>` | State the claim that living things compute, and say what distinguishes it from a metaphor. |
| Computing the human genome | {doc}`The logic of the tape <logic-of-the-tape>` | Map Turing's tape, Schrödinger's aperiodic crystal and von Neumann's self-description onto DNA, and say where each mapping fails. |
| Computing the human genome | {doc}`DNA delivers <dna-delivers>` | Explain how base pairing makes DNA a copyable digital store, and why a genome reduces to a text file. |
| Computing the human genome | {doc}`How much information? <how-much-information>` | Compute the information content of a genome in bits and bytes, and explain why the files are so much larger. |
| Computing the human genome | {doc}`Computing the human genome <computing-the-human-genome>` | Describe the path from sequence to interpretation that the rest of the book follows. |
| Human reference genome | {doc}`Human genome by the numbers <genome-by-the-numbers>` | State the size and organization of the nuclear and mitochondrial genomes, and say where each number comes from. |
| Human reference genome | {doc}`Scale and organization <scale-and-organization>` | Relate gene structure and regulatory elements to the scale of the genome, and explain why most functional sequence is not coding. |
| Human reference genome | {doc}`The reference as a coordinate system <coordinate-system>` | Say what a reference genome is and is not, explain why variant calling needs one, and give every base an address. |
| Human reference genome | {doc}`Building the reference <building-the-reference>` | Trace the reference from 2001 to the pangenome, and say which build to work on and why. |
| Human reference genome | {doc}`One variant, four representations <one-variant>` | Write one variant's position across two builds and two coordinate conventions, and convert between them. |

```{admonition} Friday lab
:class: note
The lab for this chapter, *Human genome*, is still being written. It will work with chromosome 20 of
GRCh38: measuring what is actually in a FASTA file, converting between coordinate conventions, and
lifting a variant between builds.
```

## Reading

The reading for this course is this book. The papers below are the sources behind it, listed with the
module they belong to, for anyone who wants to go to the original.

A few are marked, following the convention of the *Current Opinion* journals:

- **••** *Of outstanding interest* — a paper that changed the field, and that anyone working in it
  should have read.
- **•** *Of special interest* — an important contribution, a useful method, or the clearest statement
  of an idea the chapter depends on.

A marked reference carries a sentence or two saying why. Roughly one reference in five is marked, so
a module of five or six papers usually has one or two.

### In the beginning there was computation

Agüera y Arcas's book is the frame for the whole lecture; its opening claim, that everything alive is
a computer, is where this module's title comes from. Al-Hashimi (2023) makes the same argument from
inside structural biology, and is open access. The *Computational Life* preprint is the experimental
work behind the argument — random programs, no fitness landscape, and self-replicators arise anyway.

```{bibliography}
:filter: '"beginning-computation" in keywords'
:list: bullet
```

### The logic of the tape

In Schrödinger's *What Is Life?*, chapter 2 introduces the "code-script" and chapters 5–6 the
"aperiodic crystal" — seven pages that carry the whole idea. Turing's paper was read to the London
Mathematical Society in November 1936 and printed in the 1937 volume, which is why it is dated both
ways. Von Neumann's self-reproducing automaton appears first in the 1948 Hixon Symposium lecture and
in full in the Illinois lectures of 1949.

```{bibliography}
:filter: '"logic-of-the-tape" in keywords'
:list: bullet
```

### DNA delivers

The Watson and Crick structure paper is one page, and the sentence about the copying mechanism is
worth finding for yourself. Their second paper of 1953 is the one that actually spells out
replication, and Franklin and Gosling's paper appeared in the same issue of *Nature* as the first.

```{bibliography}
:filter: '"dna-delivers" in keywords'
:list: bullet
```

### How much information?

Shannon is the source of what "information" means once this chapter puts a number on the genome.
Goldman and colleagues encoded Shakespeare's sonnets and the Watson and Crick paper itself into
synthesized DNA and read them back, which is the tape running in the other direction.

```{bibliography}
:filter: '"how-much-information" in keywords'
:list: bullet
```

### Computing the human genome

The course textbook, *Computing the Human Genome*, is the reading for this module.

### Human genome by the numbers

The numbers quoted in this module have a source and a date. The 2004 paper is where the familiar
euchromatic figures come from — 2.85 billion nucleotides interrupted by 341 gaps, covering about 99
per cent of euchromatin — and it is worth knowing that those are the numbers of a sequence that was
not yet complete. The current count, 3.055 billion base pairs, comes from T2T-CHM13, listed under
*Building the reference* below.

```{bibliography}
:filter: '"genome-by-the-numbers" in keywords'
:list: bullet
```

### Scale and organization

The gene and regulatory-element counts in this module come from GENCODE and ENCODE rather than from
any of the assembly papers. GENCODE's release papers appear here in three versions on purpose: the
2012 paper written for ENCODE, the 2019 update, and the current one. Comparing the gene counts across
them is the quickest demonstration that an annotation is a moving object, and that quoting a gene
count without a release is quoting nothing.

ENCODE mapped transcription, transcription factor binding, chromatin structure and methylation across
147 cell types, and reported biochemical activity for about 80 per cent of the genome. Whether
biochemical activity amounts to *function* was disputed immediately and vigorously, and that argument
is worth following: it is the clearest available lesson in how much work the word "functional" is
doing whenever you see it.

```{bibliography}
:filter: '"scale-and-organization" in keywords'
:list: bullet
```

### The reference as a coordinate system

The 2017 evaluation covers GRCh38, the build the labs in this course use, and shows what an assembly
update does to read alignment and annotation — the practical meaning of a coordinate system changing
underneath you.

Church and colleagues describe the assembly model that is still in force: alternate loci and patches,
the Genome Reference Consortium's answer to regions that a single sequence cannot represent. That
model is why a reference is not simply a string, and why coordinates are only meaningful with a build
attached.

```{bibliography}
:filter: '"coordinate-system" in keywords'
:list: bullet
```

### Building the reference

Two drafts appeared in the same week of February 2001, one from the public consortium and one from
Celera; neither was finished, and the 2004 finishing paper is listed above with the numbers it fixed.
T2T-CHM13 closed the remaining 8 per cent in 2022 — 3.055 billion base pairs, gapless for every
chromosome but Y, which arrived the following year. The pangenome draft is the admission that one
sequence was never going to be enough, and the 2026 diploid benchmark is what this course's validation
strategy rests on: every variant call in the labs is scored against a truth set built this way.

```{bibliography}
:filter: '"building-the-reference" in keywords'
:list: bullet
```

### One variant, four representations

The VCF paper is two pages and defines the format every variant in this course is delivered in; the
Sequence Ontology paper explains why GFF3's type column is a controlled vocabulary rather than free
text.

Each format has a paper and a specification, and they are not the same document. The papers introduce
the formats and explain the reasoning; the specifications are living documents that the labs actually
follow, and where the two disagree the specification wins. BED is the instructive case: it was used
for two decades with no formal specification at all, only the UCSC browser's description, until Niu
and colleagues wrote one and then tested whether existing tools agreed with it. That is the whole
problem of this module in miniature — a format everyone believes they understand, with the
disagreements only visible once someone writes the rules down.

```{bibliography}
:filter: '"one-variant" in keywords'
:list: bullet
```
