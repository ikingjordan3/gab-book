# The human genome

```{note}
This chapter is being planned. Its modules, quizzes and lab notebook will appear here.
```

The chapter opens where the course does: with the claim that a genome is a store of information, and
that reading it is therefore a computational problem. It then turns the claim into numbers — how large
the human genome is, how it is organized, and how a reference sequence gives every nucleotide an
address that the rest of the course depends on.

## Modules

**Lecture 1 — Computing the human genome**

1. In the beginning there was computation
2. The logic of the tape
3. DNA delivers
4. How much information?
5. Computing the human genome

**Lecture 2 — Human reference genome**

6. Human genome by the numbers
7. Scale and organization
8. The reference as a coordinate system
9. Building the reference
10. One variant, four representations

**Friday lab —** Human genome

## Reading

Each module's reading is listed with it. **Assigned** readings are short and are worth doing before
the lecture; everything else is there for the student who wants the original source.

### In the beginning there was computation

Assigned: Agüera y Arcas (2024) for the frame, and Al-Hashimi (2023) for the
same argument made by a structural biologist. Both are short, and the second is open access.

```{bibliography}
:filter: '"beginning-computation" in keywords'
:list: bullet
```

### The logic of the tape

Assigned: an extract from Schrödinger's *What Is Life?* — chapter 2 for the "code-script" and chapters
5–6 for the "aperiodic crystal", which is seven pages and carries the whole idea. Turing's paper was
read to the London Mathematical Society in November 1936 and printed in the 1937 volume, which is why
it is dated both ways. Von Neumann's self-reproducing automaton appears first in the 1948 Hixon
Symposium lecture and in full in the Illinois lectures of 1949.

```{bibliography}
:filter: '"logic-of-the-tape" in keywords'
:list: bullet
```

### DNA delivers

Assigned: the Watson and Crick structure paper, which is one page — find the sentence about the copying
mechanism yourself — and Hood and Galas (2003), the best short statement of why a genome reduces to
text, written by the man who built the first automated sequencer. The second Watson and Crick paper of
1953 is the one that actually spells out replication, and Franklin and Gosling's paper appeared in the
same issue of *Nature* as the first.

```{bibliography}
:filter: '"dna-delivers" in keywords'
:list: bullet
```

### How much information?

Background only. Shannon is the source of what "information" means once the lecture puts a number on
the genome; Goldman and colleagues encoded Shakespeare's sonnets and the Watson and Crick paper itself
into synthesized DNA and read them back, which is the tape running in the other direction.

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

Reading still to gather. The gene and regulatory-element counts this module uses come from GENCODE
and ENCODE rather than from any of the reference-assembly papers.

### The reference as a coordinate system

Assigned: the 2017 evaluation of GRCh38, which is the build the labs in this course use, and which
shows what an assembly update does to read alignment and annotation — the practical meaning of a
coordinate system changing underneath you.

Church and colleagues describe the assembly model that is still in force: alternate loci and patches,
the Genome Reference Consortium's answer to regions that a single sequence cannot represent. That
model is why a reference is not simply a string, and why coordinates are only meaningful with a build
attached.

```{bibliography}
:filter: '"coordinate-system" in keywords'
:list: bullet
```

### Building the reference

Assigned: the public draft of 2001 and the first complete sequence of 2022 — the two ends of the story.

The rest is the sequence of events. Two drafts appeared in the same week of February 2001, one from
the public consortium and one from Celera; neither was finished, and the 2004 finishing paper is
listed above with the numbers it fixed. T2T-CHM13 closed the remaining 8 per cent in 2022 — 3.055
billion base pairs, gapless for every chromosome but Y, which arrived the following year. The
pangenome draft is the admission that one sequence was never going to be enough, and the 2026 diploid
benchmark is what this course's validation strategy rests on: every variant call in the labs is scored
against a truth set built this way.

```{bibliography}
:filter: '"building-the-reference" in keywords'
:list: bullet
```

### One variant, four representations

Assigned: the VCF paper, which is two pages and defines the format every variant in this course is
delivered in, and the Sequence Ontology paper, which explains why GFF3's type column is a controlled
vocabulary rather than free text.

Each format has a paper and a specification, and they are not the same document. The papers below
introduce the formats and explain the reasoning; the specifications are living documents that the
labs actually follow, and where the two disagree the specification wins. BED is the instructive case:
it was used for two decades with no formal specification at all, only the UCSC browser's description,
until Niu and colleagues wrote one and then tested whether existing tools agreed with it. That is the
whole problem of this module in miniature — a format everyone believes they understand, with the
disagreements only visible once someone writes the rules down.

```{bibliography}
:filter: '"one-variant" in keywords'
:list: bullet
```
