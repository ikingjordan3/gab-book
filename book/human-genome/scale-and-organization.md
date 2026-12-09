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

**After this module you should be able to:** (1) relate gene structure and regulatory elements to the
size of the genome, and (2) explain why most functional sequence is non-coding.
```

## Scale of genome features

```{figure} images/size_scale.png
:alt: Logarithmic axis in base pairs showing a transcription factor binding site, nucleosome, exon, enhancer, intron, gene, mitochondrial genome, chromosome and the haploid genome.
:width: 760px

From a binding site to a genome, on a logarithmic axis. Roughly eight and a half orders of magnitude.
```

The figure above shows the sizes, and size ranges, for some of the distinct sequence elements that
encode the human genome's function. The figure's axis is logarithmic, which makes it a bit difficult
to appreciate the massive size differences for the genomic features shown. A typical transcription factor binding site is
~10 bp; nucleosomes are wrapped twice by ~147 bp of DNA {cite}`luger1997crystal`; a typical exon is ~150 bp, whereas introns
average ~3–6 kb. Protein-coding genes normally range in size from ~10–50 kb, but the shortest
protein-coding gene (*MLDHR*) is 96 bp {cite}`mudge2025gencode`, and the longest (*RBFOX1*) is
~2.5 Mb {cite}`piovesan2019human`. Chromosomes range from
47–250 Mb, and the haploid genome is 3.1 Gb. There is an 8.5 order of magnitude difference between
the extremes of this size range.

A couple of other observations on the sizes of genomic features bear mentioning. The entire
mitochondrial genome is much closer in size to a gene than a nuclear chromosome, underscoring its
unique origin and distinct function. The small size of transcription factor binding sites makes them
simultaneously easy to sequence and difficult to characterize.

## Gene structure

```{figure} images/gene_structure.png
:alt: A gene drawn with narrow exons and long introns: promoter and four exons on the DNA, transcription to pre-mRNA with splice arcs, and splicing to a mature mRNA whose exons are contiguous.
:width: 820px

Exons are short; introns are long. The figure is drawn closer to scale than most.
```

Many textbook figures render wide exons separated by narrow introns, which gets gene proportions
exactly backwards. Introns are typically an order of magnitude larger than exons, with the largest
introns measuring more than 1 Mb. By way of example, the *DMD* gene covers 2.2 Mb of sequence, but
encodes only 14 kb of exon sequence.

There are several practical consequences of the exon–intron size difference:

- **Protein-coding sequences are a small fraction of total gene sequence.** Protein-coding exons are
  ~1% of the genome sequence, compared to ~40% for complete gene sequences (exons and introns)
  {cite}`piovesan2019human`.
- **Exome sequencing** covers ~1–2% of the genome, which is why it is relatively inexpensive, but it
  does not capture much of the regulatory sequence, which is why it is limited.
- **Splice site variants are functionally important.** A variant at an intron–exon boundary can
  remove an entire exon from the transcript, and such variants are a recurring cause of rare,
  monogenic disease.

This python code calculates the amount of genome sequence covered by an exome sequencing
experiment.

```{code-cell} ipython3
genome = 3.1e9
coding = 0.01 * genome
print(f"protein-coding exons: {coding/1e6:.0f} Mb, about {100*coding/genome:.0f}% of the genome")
print(f"an exome experiment therefore reads roughly {coding/1e6:.0f}–{2*coding/1e6:.0f} Mb")
```

## Transcribed does not mean coding

Genes' **core promoter** sequences are located immediately upstream of their transcription start sites.
**Enhancers**, on the other hand, can be tens or hundreds of kilobases away from the genes that they
regulate. In addition to being upstream of the genes they regulate, as shown in the figure below,
enhancers can be found in introns of the genes they regulate or introns of different genes, or on the
other side of one or more neighboring genes. This is because DNA loops bring enhancers and their
target promoters into contact, underscoring the importance of the three-dimensional structure of the
genome {cite}`liebermanaiden2009comprehensive,rao2014threedimensional`. In fact, the linear distance between enhancers and their target promoters says little about
which genes are regulated by which enhancers.

```{figure} images/enhancer_promoter.png
:alt: An enhancer far from its target gene contacts the promoter through a loop in the DNA, skipping over an intervening gene.
:width: 640px

An enhancer reaches its promoter by looping, and may skip the gene in between.
```

The ENCODE consortium mapped regulatory elements and chromatin modifications across 147 cell types
and concluded that 80% of the genome showed evidence of biochemical activity, consistent with a
functional role for the majority of the human genome {cite}`encode2012integrated`. If this were true,
it would have been a major paradigm shift. However, this claim led to a major pushback from
evolutionary biologists
who emphasized the far smaller portion of the genome (2–15%) that was under **purifying selection**,
which would be expected for functionally relevant sequences
{cite}`graur2013immortality,doolittle2013junk`. The 80% figure is best considered as a measure of
activity, much of which may be spurious, rather than biological function *per se*.

Bearing these facts about regulatory sequences in mind, it should be stressed that a genetic
variant's nearest gene is not always the one that it affects. This point will become particularly
relevant in the chapters on complex traits and GWAS, where most genetic associations map to
non-protein-coding sequences.

## Why this matters for the reference

The sizes of the genomic features described here highlight the importance of the human reference
genome. Short-read sequencing reads are typically 100–300 bp in length. Genes are 3–4 orders of
magnitude longer, and chromosomes are 6 orders of magnitude longer. For the most part, reads from the
newer long-read sequencing technology don't come close to the lengths of genes or chromosomes either.
Individual sequence reads mean nothing without their broader genomic context. They must be mapped to
the coordinate system and sequence context provided by the human genome reference sequence and its
annotations. The {doc}`reference as a coordinate system <coordinate-system>` module explains how the
reference sequence facilitates the interpretation of sequence read data.

## Self-check

Pick an answer to see whether it is right and why. You can change your answer as often as you like.

```{code-cell} ipython3
:tags: [remove-input]
import sys; sys.path.insert(0, "..")
from gab_quiz import quiz
quiz("quizzes/scale-and-organization.json")
```
