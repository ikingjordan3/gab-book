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

# The reference as a coordinate system

```{admonition} Module at a glance
**Lecture:** Human reference genome &nbsp;·&nbsp; **Prerequisite:** {doc}`scale-and-organization`

**After this module you should be able to:** say what a reference genome is and is not, explain why
variant calling needs one, and give every base an address.
```

## What a reference genome is

A reference genome is a **haploid consensus sequence that gives every nucleotide a coordinate**.
Comparison with the reference is how genetic variants are called.

Each part of that sentence is doing work, and each is a place where intuition goes wrong.

**It is a model, not a person.** GRCh38, the build in general use, is a mosaic assembled from more
than 60 donors. No human being has this genome. Asking whose genome the reference is has no answer,
and the question itself reveals a misunderstanding of what the object is for.

**It is haploid.** You carry two copies of each autosome, which may differ at millions of positions.
The reference carries one allele per position. It is not the "normal" allele, the ancestral allele, or
the most common allele — at many positions the reference carries the minor allele, simply because the
donor whose sequence won that region happened to have it.

**It is a consensus.** Where donors differed, one sequence was chosen. The result is a sequence that
is internally consistent and biologically arbitrary.

```{admonition} A sentence worth being careful with
:class: warning
"Variant" means *difference from the reference*. It does not mean abnormal, deleterious, or rare. Most
of your four to five million variants are shared with millions of other people, and some of them are
positions where the reference is the unusual one.
```

## One strand, one allele

{doc}`dna-structure-and-representation` established that base pairing makes one strand sufficient. Put
that together with haploidy and the definition is complete: a reference genome is **one strand, one
allele per position, written as text**.

```{figure} images/one_strand.png
:alt: A short double-stranded sequence with the plus strand coloured and labelled as stored, and the minus strand greyed out and labelled as implied and never written down.
:width: 660px

The plus strand is stored, written 5′ → 3′. The minus strand is implied by it.
```

## Why variant calling needs one

```{figure} images/reads_vs_reference.png
:alt: Short reads stacked against a reference sequence. Every read covering one column carries a T where the reference carries a G, with a legend marking G as the reference allele and T as the alternate allele.
:width: 780px

Resequencing: map reads to the reference, then report positions and alleles that differ.
```

Reads are 100–300 bp and arrive in no order, from both strands, from a genome six orders of magnitude
longer. The only way to say where a read came from is to find where it matches a sequence that already
has coordinates. Once reads are placed, a variant is a column where the reads disagree with the
reference: a **position** and one or more **alternate alleles**.

This is what "resequencing" means, and it is why this chapter comes before any chapter about variants.
Without the reference there is no position to report.

## The genome is a coordinate system

```{figure} images/address_zoom.png
:alt: Three linked panels: a chromosome 10 ideogram with band q25.2 marked, a two-megabase window along the chromosome, and a short stretch of sequence with one base highlighted, labelled chr10:112,998,590.
:width: 820px

Every base has an address: a chromosome and a position along it.
```

`chromosome : position` — every nucleotide in the genome has a specific position, and the
bioinformatics file formats used in this course have different ways of storing these positions.

The ideogram in that figure is schematic, but the bands on it are real history. Before base-pair
addresses, positions were named by **cytogenetic band**: `10q25.2` means chromosome 10, long arm,
region 2, band 5, sub-band 2 — a scheme defined by what could be seen down a microscope. Clinical
reports still use band notation for large deletions and duplications, so you will meet both systems.

## The assembly is more than a string

A real reference assembly is not quite the flat sequence described so far. The Genome Reference
Consortium maintains two mechanisms for regions where a single sequence cannot do the job:

- **Alternate loci** (alt contigs) give additional sequences for regions too variable between people
  to be represented by one haplotype — the MHC most famously.
- **Patches** correct errors and add sequence between major releases without changing the coordinates
  of the main chromosomes, which would break everything downstream.

This is why aligners need to be told what to do with alt contigs, and why a read can map equally well
to two places that are both "the reference". It is also why a build has a version: GRCh38.p14 is the
same coordinate system as GRCh38, with accumulated patches.

## Self-check

Pick an answer to see whether it is right and why. You can change your answer as often as you like.

```{code-cell} ipython3
:tags: [remove-input]
import sys; sys.path.insert(0, "..")
from gab_quiz import quiz
quiz("quizzes/coordinate-system.json")
```
