---
jupytext:
  text_representation:
    extension: .md
    format_name: myst
kernelspec:
  display_name: Python 3
  language: python
  name: python3
---

# Reads and coverage

```{admonition} Module at a glance
**Lecture:** Genomic data &nbsp;·&nbsp; **Prerequisite:** {doc}`assays-in-practice`

**After this module you should be able to:** (1) explain what a sequencing read is and how paired
ends help to place it, and (2) calculate sequencing coverage and explain why it is never even.
```

The previous modules described the machines and the assays. Whatever the assay, the data arrive as
reads. This module describes what a read is, how pairs of reads help to place one another, and how
many reads are needed to cover a genome.

## A read is a random sample

Library preparation breaks the genome into millions of fragments at effectively random positions.
The sequencer reads each fragment without any record of where it came from. A **read** is therefore
a short string of nucleotides, with a quality score for each one (see
{doc}`fastq-and-phred`), and with no coordinate attached.

```{figure} images/random_reads.png
:alt: Short reads drawn as bars stacked above a genome line at random positions, piling up more in some places than others.
:width: 760px

Reads come from random, unknown positions. The read positions in the figure are simulated.
```

Two consequences follow. First, the place each read came from has to be worked out by matching it
against the reference genome, a step called mapping that is described in the next chapter. Second,
because fragments land at random, some positions are read many times and others only a few.

## Paired ends

Illumina sequencing can read both ends of each fragment: read 1 from one end and read 2 from the
other, facing each other. The length of the fragment, called the **insert size**, is not known
exactly for any one pair, but its distribution across the library is known, typically centered at
300–500 bp.

```{figure} images/paired_end.png
:alt: Top, a DNA fragment with read 1 sequenced from one end and read 2 from the other, separated by an insert of about 300 to 500 bp. Bottom, a pair in which read 2 falls in a repeat while read 1, in unique sequence, anchors the pair.
:width: 760px

Two reads from one fragment, a known approximate distance apart. A mate in unique sequence anchors
a mate that falls in a repeat.
```

Pairing buys two things. If one read of a pair falls in a repeat and the other in unique sequence,
the unique read places the pair, which is short-read sequencing's partial answer to the problem of
repeats described in {doc}`sequencing-technologies`. And pairs that map too far apart, too close
together, or in the wrong orientation are evidence of a structural variant, which is how
short-read structural variant callers work.

Paired data come as two files, R1 and R2, whose records are in the same order: the thousandth read
in R1 and the thousandth read in R2 are the two ends of one fragment.

## Coverage

**Coverage**, or depth, is the average number of reads covering each position of the genome: the
total number of sequenced nucleotides divided by the length of the genome.

$$
C = \frac{N \times L}{G}
$$

Here *N* is the number of reads, *L* the read length and *G* the genome length. Thirty-fold
coverage is the conventional standard for short-read germline genomes, enough reads of each allele
to call a heterozygous site with confidence. This python code calculates how many 150 bp reads a
30× human genome needs.

```{code-cell} ipython3
C, L, G = 30, 150, 3.1e9            # coverage, read length (nt), haploid genome length (nt)
N = C * G / L
print(f"{N / 1e6:.0f} million reads ({N / 2e6:.0f} million pairs)")
print(f"{N * L / 1e9:.0f} Gb of sequence")
```

A 30× genome takes 620 million reads, or 310 million pairs, about 93 Gb of sequence. That is the
~100 Gb per genome used to compare platforms in {doc}`sequencing-technologies`.

## Coverage is never even

If reads start at uniformly random positions, the number covering any one position follows a
Poisson distribution with mean *C* {cite}`lander1988genomic`. The figure shows that distribution,
computed exactly for 30× coverage.

```{figure} images/coverage_poisson.png
:alt: Bar chart of the Poisson distribution of read depth with a mean of 30. Most positions have 20 to 40 reads; positions with fewer than 10 reads make up about 7 in a million.
:width: 700px

Random reads make depth a distribution. At a mean of 30×, most positions have 20–40 reads.
```

The probability that a position gets no reads at all is $e^{-C}$. This python code calculates it
for several coverages.

```{code-cell} ipython3
import math
for C in (1, 5, 10, 30):
    p0 = math.exp(-C)
    print(f"{C:>2}x  P(no reads) = {p0:.1e}  ->  {p0 * 3.1e9:,.0f} uncovered positions")
```

At 30× the Poisson model predicts essentially no uncovered positions. At 5×, about 0.7% of the
genome, some 21 million positions, gets no reads at all.

Real coverage is less even than the model. GC-rich and GC-poor fragments amplify poorly, and reads
in repeats cannot be placed. The HG002 reads used in this chapter's lab show the difference: Illumina
reads for chromosome 20 from the Genome in a Bottle sample HG002 {cite}`zook2016extensive`, sampled
to 10%, have a mean depth of 28.2×, yet 2.7% of chromosome 20, about 1.8 Mb, has no reads. These are
not the gaps of random sampling: they are regions where reads cannot be placed, such as gaps in the
reference sequence and the repeats around the centromere.

## Data and information

{doc}`../human-genome/amount-of-information` showed that a haploid human genome holds about 775 MB
of information. A 30× genome is ~100 Gb of sequence. FASTQ files store one character for each
nucleotide and one for its quality score, so uncompressed they hold about two bytes per nucleotide,
roughly 200 GB per genome. The data are about 250 times larger than the information they describe.
Mapping and variant calling, described in the next two chapters, turn the data back into
information: a list of a few million differences from the reference.

## Self-check

Pick an answer to see whether it is right and why. You can change your answer as often as you like.

```{code-cell} ipython3
:tags: [remove-input]
import sys; sys.path.insert(0, "..")
from gab_quiz import quiz
quiz("quizzes/reads-and-coverage.json")
```
