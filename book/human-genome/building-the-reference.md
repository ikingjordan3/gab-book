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

# Building the reference

```{admonition} Module at a glance
**Lecture:** Human reference genome &nbsp;·&nbsp; **Prerequisite:** {doc}`coordinate-system`

**After this module you should be able to:** (1) trace changes in the human genome reference from 2001
to the pangenome, and (2) understand how and why to navigate between different builds.
```

The human genome reference sequence is an ongoing work in progress. The reference has been
continuously refined, by different working groups, since the first draft of the human genome was
announced in 2000.

```{figure} images/reference_timeline.png
:alt: Timeline of the human reference genome from the 2001 drafts through the 2004 euchromatic finish, GRCh37, GRCh38, T2T-CHM13 and the draft pangenome.
:width: 820px

Twenty-six years of the reference. Each "completion" was followed by another.
```

## 2001: two drafts in one week

The initial human genome draft assembly – put together by researchers from the University of
California, Santa Cruz (UCSC), using data from the International Human Genome Sequencing Consortium
(IHGSC) – was announced in June 2000. In February 2001, a pair of publications reporting draft
sequences of the human genome were simultaneously released: one from the publicly funded IHGSC in
*Nature* and another from the private company Celera Genomics in *Science*
{cite}`ihgsc2001initial,venter2001sequence`. The IHGSC draft genome included sequences from ~20
donors, while the Celera genome came from a single donor, the company's founder J. Craig Venter.

The human genome reference sequences that are routinely used for bioinformatics sequence analysis are
derived from that original IHGSC draft genome, so that is the version of the human genome that this
book focuses on. The IHGSC draft was ~2.7 Gb, corresponding to 94% of the complete genome. The first
draft genome was highly fragmented; it was assembled into ~150,000 contigs (contiguous sequences),
with the order and orientation of many unresolved.

One of the big surprises from the draft genome was the reported count of 30,000–40,000 protein-coding
genes, which has since fallen to just below 20,000. This number was far lower than many expected –
previous estimates were as high as 100,000 – suggesting that human organismal complexity could not be
explained by gene number alone.

## 2004: the euchromatic finish

For the next several years, the IHGSC labored to complete the human genome draft sequence. The
'complete' genome sequence was finally published in 2004 {cite}`ihgsc2004finishing`. However, this
referred only to the euchromatic portion of the genome, which was 99% complete at the time; most
heterochromatic regions remained uncharacterized. Nevertheless, this version of the reference genome
was indeed far more complete and accurate than the first draft: 2.85 Gb, with only 341 gaps, and an
error rate of 1 in 100,000 nucleotides.

```{admonition} Euchromatin and heterochromatin
:class: note
Chromatin is the complex of DNA wrapped around histone proteins in the nucleus. Euchromatin is
loosely packed, accessible DNA that is actively transcribed, whereas heterochromatin is tightly
packed, inaccessible, and transcriptionally silent. Heterochromatin tends to be highly repetitive and
is thus far more difficult to sequence and assemble.
```

## 2009–2013: the Genome Reference Consortium

Maintenance passed to the GRC, which produced `GRCh37` (2009) and `GRCh38` (2013), and introduced the
assembly model described in {doc}`coordinate-system`: alternate loci for variable regions, and patches
for corrections between releases.

`GRCh38` brought sequence-based representations of the centromeres for the first time, expanded the
alternate loci, and corrected errors — including falsely duplicated regions — that had distorted read
alignment in `GRCh37`. The 2017 evaluation of `GRCh38` is the paper to read on what an assembly update
actually does to downstream analysis, because the answer is "more than you expect".

```{admonition} Which build should you use?
:class: tip
**`GRCh38`**, for anything in this course, and for most current work. `GRCh37`/`hg19` persists in clinical
pipelines and in older summary statistics; `T2T-CHM13` is better but its ecosystem of annotation and
population resources is still catching up. The important thing is not which you choose but that you
**know which one you are on** — see {doc}`one-variant`.
```

## 2022: telomere to telomere

The T2T Consortium's CHM13 assembly closed the remaining 8%: **3.055 billion base pairs**, gapless for
every chromosome except Y, adding nearly 200 Mb of sequence and 1,956 gene predictions, 99 of them
protein-coding.

```{figure} images/t2t_added_bases.png
:alt: Bar chart of sequence added by T2T-CHM13 relative to GRCh38, broken down by region type including satellite arrays, segmental duplications and acrocentric short arms.
:width: 640px

What T2T added: the regions earlier assemblies could not represent at all.
```

What it added was not more of the same. The new sequence is concentrated in centromeric satellite
arrays, segmental duplications, the short arms of the acrocentric chromosomes, and the ribosomal DNA
arrays — regions that are repetitive, functionally important, and had been represented in `GRCh38` as
multi-megabase stretches of `N`. The complete Y chromosome followed in 2023.

CHM13 is a hydatidiform mole cell line, which is effectively homozygous — convenient for assembly,
and a reminder that the easiest genome to assemble is the least representative one.

## 2023: the pangenome

```{figure} images/pangenome_graph.png
:alt: A pangenome graph in which a shared backbone sequence splits into alternative paths at variable sites and rejoins, with several individuals' haplotypes threading different paths.
:width: 680px

A pangenome represents variation as alternative paths rather than as differences from one sequence.
```

The draft human pangenome assembled **94 haplotype assemblies from 47 ancestrally diverse individuals**
into a graph, where variable regions appear as alternative paths rather than as deviations from a
single sequence.

This is the admission that a linear reference was always a compromise. One sequence cannot represent a
species, and the consequences are measurable: reads carrying alleles absent from the reference map
poorly or not at all, which biases variant calling against exactly the people least like the reference
donors. A graph removes that asymmetry in principle. In practice the tooling is young, and almost
everything in this course still assumes a linear reference.

## 2026: a complete diploid benchmark

The most recent step matters more for this course than its place in the timeline suggests. A complete
**diploid** benchmark — both haplotypes of a single individual, finished and validated — is what makes
a variant call *gradeable*.

Every lab in this book scores its output against a truth set of this kind. Without one, a variant
caller produces a list of claims with no way to tell how many are right. This is the external check
described in {doc}`computing-the-human-genome`, and the reason the course can ask you to measure
precision and recall rather than simply admire your output.

## Self-check

Pick an answer to see whether it is right and why. You can change your answer as often as you like.

```{code-cell} ipython3
:tags: [remove-input]
import sys; sys.path.insert(0, "..")
from gab_quiz import quiz
quiz("quizzes/building-the-reference.json")
```
