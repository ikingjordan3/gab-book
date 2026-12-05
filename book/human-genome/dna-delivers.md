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

# DNA delivers

```{admonition} Module at a glance
**Lecture:** Computing the human genome &nbsp;·&nbsp; **Prerequisite:** {doc}`logic-of-the-tape`

**After this module you should be able to:** explain how base pairing makes DNA a copyable digital
store, and why a genome therefore reduces to a text file.
```

Three predictions were on the table by 1949: a tape of discrete symbols, an aperiodic crystal carrying
a code-script, and a description that is both interpreted and copied. In 1953 a structure turned up
that satisfies all three at once.

## Watson and Crick, 1953

The paper is one page. It proposes a double helix: two sugar-phosphate backbones running in opposite
directions, with bases paired across the middle — adenine with thymine, guanine with cytosine.

```{figure} images/dna_schematic.png
:alt: Schematic double helix with two antiparallel backbones and base pairs A-T and G-C spanning the middle.
:width: 420px

The structure. Two antiparallel backbones; bases paired A–T and G–C across the middle.
```

The structural claim is modest. The consequence is not, and it is stated in a single sentence near the
end of the paper — worth finding for yourself rather than having quoted at you. Specific pairing
implies a **copying mechanism**: if the two strands come apart, each one specifies what must be laid
down opposite it. Nothing else needs to be invented. The structure explains heredity.

This is von Neumann's dual role, made of atoms. The same molecule is interpreted — read out to make
RNA and then protein — and copied, strand by strand, into the next cell.

## Why the alphabet matters

A four-letter alphabet, discrete and exact, is what makes the whole thing work:

- **Discrete.** A base is A, T, G or C. There is no intermediate value to drift.
- **Exact.** Pairing rules admit no near-misses. A has one partner.
- **Unconstrained in order.** The backbone is regular; the sequence is free. This is Schrödinger's
  aperiodic crystal exactly.

Compare this with any analogue carrier. A concentration copied a thousand times is noise. A sequence
of discrete symbols copied a thousand times, with error correction, is the same sequence.

## One strand is enough

Base pairing is redundancy. Given one strand you can write the other, so storing both would double the
space for no information gained.

```{figure} images/one_strand.png
:alt: A short double-stranded sequence with the top strand coloured and the bottom strand greyed out, labelled as implied rather than stored.
:width: 660px

A reference genome stores one strand, written 5′ → 3′. The other is implied.
```

This is why a FASTA record for a chromosome is a single strand, and it is also the source of a great
deal of confusion later on: the strand that gets stored is an arbitrary choice of the assembly, not a
property of the chromosome. About half of all genes are transcribed from the other one. A variant
reported in a paper as C>T on a gene's coding strand may appear as G>A in a VCF file for exactly this
reason. {doc}`coordinate-system` returns to this.

Reverse-complementing is therefore a routine operation, and a short one:

```{code-cell} ipython3
COMPLEMENT = str.maketrans("ACGTacgt", "TGCAtgca")

def reverse_complement(seq):
    return seq.translate(COMPLEMENT)[::-1]

top = "GATCACAGGTCTATCA"
print("stored strand :", top)
print("implied strand:", reverse_complement(top))
```

Reading a sequence and its reverse complement gives the same molecule described from the other side —
which is why a read that maps to the minus strand carries no less information than one that maps to
the plus strand.

## From molecule to file

Put the three properties together — discrete symbols, exact pairing, one strand sufficient — and a
chromosome becomes a string over a four-letter alphabet. Writing it down loses nothing. That is a
strong statement, and it is the licence for everything that follows in this book: alignment, variant
calling, annotation and interpretation are all string operations.

It is also, as it happens, reversible. In 2013 Goldman and colleagues encoded Shakespeare's sonnets
and the Watson and Crick paper itself into synthesized DNA and read them back out. The tape runs in
both directions.

```{admonition} What the file does not contain
:class: warning
The sequence is not the whole of heredity. Methylation, chromatin state and three-dimensional
organization all affect what is read and when, and none of them appears in a FASTA file. The genome is
digital; the cell is not only digital.
```

## Self-check

Pick an answer to see whether it is right and why. You can change your answer as often as you like.

```{code-cell} ipython3
:tags: [remove-input]
import sys; sys.path.insert(0, "..")
from gab_quiz import quiz
quiz("quizzes/dna-delivers.json")
```
