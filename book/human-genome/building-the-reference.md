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

**After this module you should be able to:** trace the reference from 2001 to the pangenome, and say
which build to work on and why.
```

The human reference sequence is a continuous work in progress, with constant refinements over the last
26 years.

```{figure} images/reference_timeline.png
:alt: Timeline of the human reference genome from the 2001 drafts through the 2004 euchromatic finish, GRCh37, GRCh38, T2T-CHM13 and the draft pangenome.
:width: 820px

Twenty-six years of the reference. Each "completion" was followed by another.
```

## 2001: two drafts in one week

Two draft sequences appeared in February 2001, one from the publicly funded International Human Genome
Sequencing Consortium in *Nature* and one from Celera Genomics in *Science*. Neither was finished. The
public draft covered about 94% of the genome in roughly 150,000 pieces, with the order and orientation
of many segments unresolved.

Read the 2001 paper for the analysis as much as the sequence. Its most quoted result was a
disappointment: 30,000–40,000 protein-coding genes, against pre-sequencing expectations of 100,000.
The count has fallen since, and the gap between gene number and organismal complexity is one of the
questions the next two decades of genomics was built around.

## 2004: the euchromatic finish

The consortium then spent three years converting the draft into something usable. The 2004 paper
reports **2.85 billion nucleotides interrupted by only 341 gaps**, covering about 99% of the
euchromatic genome, accurate to roughly one error per 100,000 bases.

This is the version most people mean when they say the genome was "completed" — and the qualifier
*euchromatic* is carrying all the weight. The heterochromatic regions were not merely unfinished; they
were out of reach of the technology.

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
