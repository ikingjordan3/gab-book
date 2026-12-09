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

# DNA structure and representation

```{admonition} Module at a glance
**Lecture:** Computing the human genome &nbsp;·&nbsp; **Prerequisite:** {doc}`logic-of-the-tape`

**After this module you should be able to:** (1) explain how base pairing rules make DNA a copyable store
of information, and (2) explain why a genome can therefore be faithfully represented as a text file.
```

By 1949, three predictions had been made about the nature of life as an information carrying and
processing machine: a tape made up of discrete symbols, an aperiodic crystal carrying a code-script,
and a machine description that can be independently interpreted and copied. The structure of DNA
reported in 1953 satisfied all three of these predictions at once.

## Watson and Crick, 1953

James Watson and Francis Crick's seminal *Nature* paper reporting the structure of DNA
(deoxyribonucleic acid) runs
a single page {cite}`watson1953structure`. The structure that they proposed is a **double helix** made up of two sugar-phosphate
backbones running in opposite directions, with pairs of hydrogen-bonded nitrogenous bases on the
inside {cite}`wilkins1953molecular,franklin1953configuration`. Adenine (A) pairs with thymine (T) and guanine (G) pairs with cytosine (C). 5′ ("five prime")
and 3′ ("three prime") describe the two ends of each single DNA strand, corresponding to which carbon
atom on the deoxyribose sugar molecule is exposed.

```{figure} images/dna_helix.png
:alt: Illustration of the DNA double helix: two antiparallel ribbons labelled 5-prime to 3-prime in opposite directions, with rungs across the middle showing the base pairs A-T and G-C.
:width: 165px

The structure of DNA. Two antiparallel backbones, with bases paired A–T and G–C across the middle.
```

The DNA structure they proposed is modest in its simplicity, and the paper's tone is
decidedly low-key. The implications of the structure, on the other hand, are profound. The famous line
at the end of their paper drives this home: "*It has not escaped our notice that the specific pairing we have postulated immediately suggests a possible copying mechanism for the genetic material.*" Indeed, the structure
points directly to a copying mechanism, with each strand serving as a template that specifies the
sequence of its complement. In short, their DNA structural model explained the molecular mechanism of
heredity {cite}`watson1953genetical`.

Their structural model also embodies the duality of von Neumann's self-replicating machines. The
same DNA molecule can alternatively be interpreted — transcribed to make RNA, which is then translated
to make protein — or copied into the next cell and across generations.

## Why the DNA alphabet matters

DNA's four-letter alphabet, both discrete and exact, is the physical essence of heredity
{cite}`hood2003digital`:

- **Discrete.** The bases are A, T, G or C. There are no intermediate values that can drift into
  noise.
- **Exact.** The base-pairing rules are exact. Each base has one and only one partner.
- **Unconstrained in order.** While the backbone is regular, the sequence of bases is free to vary.
  This is exactly like Schrödinger's aperiodic crystal.

It is useful to compare this discrete code with an analog carrier of information. For instance, an
analog concentration or gradient that is copied thousands of times will quickly become noise. A
sequence of discrete symbols copied thousands of times, with error correction, remains the same in
perpetuity.

```{admonition} On the fidelity of DNA replication
:class: warning
DNA replication is not completely error-free. Even with proofreading and repair, roughly one error
slips through for every billion to ten billion bases copied {cite}`kunkel2004dna`, and the mutations
introduced by those rare copying errors are the raw material for evolution.
```

## One DNA strand is enough

Base pairing provides the DNA structure with informational redundancy. Given the DNA sequence of one
strand, oriented in the 5′ to 3′ direction by convention, you know the sequence of the other. For this
reason, you can store a single DNA strand as text, thereby reducing the amount of data needed by half,
without any loss of information.

The **FASTA** format is the simplest and most widely used plain-text file format used to store nucleotide
(DNA or RNA) and amino acid (protein) sequences using single letter codes {cite}`pearson1988improved`. The redundancy of DNA
sequence means that FASTA records only contain the sequence of a single strand in 5′ to 3′
orientation. The choice of which strand is stored in any FASTA record, referred to as the **plus strand**,
is an arbitrary one typically based on the orientation of the larger sequence assembly or chromosome
in which its sub-sequence is located. Thus, for any given chromosome, approximately half of all genes
are transcribed from one (plus) strand and half from the other (minus) strand. Practically, this means
that a genetic variant reporting a change from a C to T nucleotide (C>T) on a gene's coding strand
could appear as G>A in a variant annotation, if that gene is transcribed from the minus strand.
The {doc}`reference as a coordinate system <coordinate-system>` module covers this issue in detail and provides insight on how to deal with
it.

```{figure} images/strand_variant.png
:alt: Three stacked panels. The first shows a FASTA record holding a single strand. The second shows the same sequence as double-stranded DNA, with the plus strand marked as the one in the file and the minus strand as implied, and an arrow showing a gene transcribed right to left from the minus strand. The third shows the same variant written as C to T on the gene's coding strand and as G to A against the reference.
:width: 820px

One variant, two ways of representing it. The FASTA file holds the plus strand only, so a change
reported on a minus-strand gene's own coding strand appears complemented when it is written against
the reference.
```

For bioinformatics, generating the reverse-complement of a DNA sequence is a routine computational
operation, and a short one. The python code below returns the original strand and reverse complement
of a short DNA sequence, try it yourself:

```{code-cell} ipython3
COMPLEMENT = str.maketrans("ACGTacgt", "TGCAtgca")

def reverse_complement(seq):
    return seq.translate(COMPLEMENT)[::-1]

plus = "GATCACAGGTCTATCA"
print("plus strand :", plus)
print("minus strand:", reverse_complement(plus))
```

Note that reading the original stored sequence (plus strand) and its reverse complement (minus
strand), both in 5′ to 3′ orientation, gives equivalent DNA sequences. In other words, a sub-sequence
that corresponds to the minus strand carries no less, or more, information than one that corresponds
to the plus strand.

## From molecule to file format

Considering all three of these DNA properties together — discrete symbols, exact base pairing, and one
strand sufficient — genome sequences can be represented as strings from a four-letter alphabet. In
practice, the string alphabet used to represent DNA sequences is actually more complicated owing
to additional letters that represent incompletely specified nucleotide positions: e.g., R for puRine
(A or G), Y for pYrimidine (C or T), and N for aNy base, among others. Storing DNA sequences as
strings in this way entails no loss of information; in computer science parlance, it is **lossless**.
This basic fact facilitates all of the bioinformatics analyses that follow in this book: sequence
alignment, variant calling, and the myriad variant interpretation tools that we will deploy all rely
on string operations.

As a slightly less prosaic aside, the process I just described happens to be reversible. In 2013
Goldman and colleagues encoded Shakespeare's sonnets and the Watson and Crick paper itself into
synthesized DNA and read them back out {cite}`goldman2013towards`. The tape of life runs in both directions.

```{admonition} What DNA does not contain
:class: warning
It is important to recall that DNA does not cover the whole of heredity. Epigenetic changes like
methylation and chromatin modifications, along with the three-dimensional organization of the genome
within the nucleus, all affect how genetic information is read and executed. While the genome
sequence is indeed digital, the nucleus and genome structure are far more complex.
```

## Self-check

Pick an answer to see whether it is right and why. You can change your answer as often as you like.

```{code-cell} ipython3
:tags: [remove-input]
import sys; sys.path.insert(0, "..")
from gab_quiz import quiz
quiz("quizzes/dna-structure-and-representation.json")
```
