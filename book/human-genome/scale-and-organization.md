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

# Scale and organization

```{admonition} Module at a glance
**Lecture:** Human reference genome &nbsp;·&nbsp; **Prerequisite:** {doc}`genome-by-the-numbers`

**After this module you should be able to:** relate gene structure and regulatory elements to the
scale of the genome, and explain why most functional sequence is not coding.
```

## Everything on one axis

```{figure} images/size_scale.png
:alt: Logarithmic axis in base pairs showing a transcription factor binding site, nucleosome, exon, enhancer, intron, gene, mitochondrial genome, chromosome and the haploid genome.
:width: 760px

From a binding site to a genome, on a logarithmic axis. Roughly eight and a half orders of magnitude.
```

The axis is logarithmic, which the eye does not read as logarithmic. A transcription factor binding
site is about 10 bp; a nucleosome wraps 147 bp; a typical exon is around 150 bp; a gene runs from
10 kb to several hundred kb; a chromosome is 47–250 Mb; the haploid genome is 3.1 Gb. That is
8.5 orders of magnitude between the ends.

Two readings are worth drawing out. The mitochondrial genome sits between a gene and a chromosome — it
is a genome by function, not by size. And a binding site is about the length of a sequencing read's
seed, which is the structural reason regulatory variants are easy to sequence and hard to interpret.

## Gene structure

```{figure} images/gene_structure.png
:alt: A gene drawn with narrow exons and long introns: promoter and four exons on the DNA, transcription to pre-mRNA with splice arcs, and splicing to a mature mRNA whose exons are contiguous.
:width: 820px

Exons are short; introns are long. The figure is drawn closer to scale than most.
```

Most textbook diagrams draw fat exons separated by thin gaps, which gets the proportions backwards. A
human exon averages about 150 bp. A human intron averages several thousand, and the largest run past a
megabase. The *DMD* gene is 2.2 Mb of genomic sequence encoding an mRNA of about 14 kb.

The consequences are practical:

- A gene's **coding sequence** is a small fraction of its genomic footprint. Across the genome,
  protein-coding exons are about 1% of the sequence.
- **Splice sites** are therefore high-value targets. A variant at an intron–exon boundary can remove
  an entire exon from the transcript, and such variants are a recurring cause of disease in
  {doc}`../monogenic-disease/index`.
- An **exome** capture experiment sequences roughly 1–2% of the genome, which is why it is cheap, and
  misses everything regulatory, which is why it is limited.

## Transcribed does not mean coding

A gene's promoter sits immediately upstream of its transcription start site. **Enhancers** need not:
they can be tens or hundreds of kilobases away, in an intron of the same gene, in an intron of a
different gene, or on the other side of a neighbouring gene entirely. The DNA loops so that an
enhancer and its target promoter come into contact, and the linear distance on the chromosome says
little about which gene an enhancer controls.

```{figure} images/enhancer_promoter.png
:alt: An enhancer far from its target gene contacts the promoter through a loop in the DNA, skipping over an intervening gene.
:width: 640px

An enhancer reaches its promoter by looping, and may skip the gene in between.
```

ENCODE mapped these elements across 147 cell types and found biochemical activity over roughly 80% of
the genome — a figure that provoked an immediate and useful argument about whether biochemical
activity is the same thing as function. Treat the number as a measurement of activity, not a count of
functional bases.

This is why a variant's nearest gene is not reliably the gene it affects — a point that returns with
force in {doc}`../complex-traits-gwas/index`, where most association signals fall outside coding
sequence.

```{code-cell} ipython3
genome = 3.1e9
coding = 0.01 * genome
print(f"protein-coding exons: {coding/1e6:.0f} Mb, about {100*coding/genome:.0f}% of the genome")
print(f"an exome experiment therefore reads roughly {coding/1e6:.0f}–{2*coding/1e6:.0f} Mb")
```

## Why this matters for the reference

Scale explains why a reference genome is indispensable. Reads are 100–300 bp for short-read
sequencing. A gene is three to four orders of magnitude longer; a chromosome, six. Nothing about a
single read tells you where it came from. The only way to place it is to compare it with a sequence
that already has coordinates — which is the subject of {doc}`coordinate-system`.

## Self-check

Pick an answer to see whether it is right and why. You can change your answer as often as you like.

```{code-cell} ipython3
:tags: [remove-input]
import sys; sys.path.insert(0, "..")
from gab_quiz import quiz
quiz("quizzes/scale-and-organization.json")
```
