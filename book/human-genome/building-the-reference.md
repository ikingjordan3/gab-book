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

There have been successive eras of human reference genome assembly. The first human genome assemblies
were put together by researchers from the University of California, Santa Cruz (UCSC), using data from
the International Human Genome Sequencing Consortium (IHGSC). UCSC generated assemblies `hg1`–`hg8`
from 2000 to 2001, the National Center for Biotechnology Information (NCBI) took over from 2001 to
2006 (`hg10`–`hg18`), and the previously described GRC has managed assemblies since 2007
(`GRCh37`/`hg19` and `GRCh38`/`hg38`). The telomere-to-telomere (T2T) consortium has maintained a
gapless assembly of a single genome since 2022 (`hs1`).

| Build | Release date | Source |
|---|---|---|
| `hg1` | May 2000 | UCSC |
| `hg2` | June 2000 | UCSC |
| `hg3` | July 2000 | UCSC |
| `hg4` | September 2000 | UCSC |
| `hg5` | October 2000 | UCSC |
| `hg6` | December 2000 | UCSC |
| `hg7` | April 2001 | UCSC |
| `hg8` | August 2001 | UCSC |
| `hg10` (NCBI Build 28) | December 2001 | NCBI |
| `hg11` (NCBI Build 29) | April 2002 | NCBI |
| `hg12` (NCBI Build 30) | June 2002 | NCBI |
| `hg13` (NCBI Build 31) | November 2002 | NCBI |
| `hg15` (NCBI Build 33) | April 2003 | NCBI |
| `hg16` (NCBI Build 34) | July 2003 | NCBI |
| `hg17` (NCBI Build 35) | May 2004 | NCBI |
| `hg18` (NCBI Build 36.1) | March 2006 | NCBI |
| `hg19` (`GRCh37`) | February 2009 | GRC |
| `hg38` (`GRCh38`) | December 2013 | GRC |
| `hs1` (`T2T-CHM13v2.0`) | January 2022 | T2T Consortium |

There is no `hg9` or `hg14`; both numbers were skipped.

## 2001: two drafts in one week

The initial human genome draft assembly – put together by researchers from the University of
California, Santa Cruz (UCSC), using data from the International Human Genome Sequencing Consortium
(IHGSC) – was announced in May 2000. In February 2001, a pair of publications reporting draft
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

The GRC was established in 2007, and it produced the `GRCh37` assembly in 2009, followed by `GRCh38`
in 2013. `GRCh38` has been refined with patches numerous times since its release, and it remains the
most widely used reference genome assembly build.

The `GRCh38` reference includes a number of improvements that facilitate more accurate bioinformatic
analysis of the human genome {cite}`schneider2017evaluation`:

- **Corrected sequence errors.** Over 8,000 single-nucleotide errors were corrected, and rare,
  non-representative, or clinically pathogenic, alleles were replaced with more common alleles.
- **Closed sequence gaps.** More than 100 euchromatic gaps were filled with new sequence data,
  reducing the number of uncharacterized nucleotides (Ns) to ~84 Mb.
- **Expanded alt contigs.** 261 alternate haplotypes were added for 178 structurally variable genomic
  regions.
- **Modeled centromere sequences.** Replaced ~3 Mb of unsequenced centromere gaps with realistic
  alpha-satellite models. This prevented centromeric reads from erroneously mapping to chromosome
  arms.
- **Resolved misassemblies.** Misoriented and incorrectly duplicated regions were resolved to improve
  structural and copy number variant calls.
- **Standardized the mitochondrial reference.** The revised Cambridge Reference Sequence (rCRS)
  version of the mitochondrial genome sequence was adopted.

## Which build should you use?

This book relies on `GRCh38` (`hg38`), which is currently the most widely used human genome reference.
Nevertheless, the `GRCh37` (`hg19`) remains widely used in clinical applications and still exists in
many data sets in circulation. `T2T-CHM13` is a superior assembly, but it has not yet been adopted for
wide use, partially because of analytical inertia but more so owing to a lack of deep annotation
compared to `GRCh38`. In any case, knowing which reference genome you are working on is far more
important than which one you choose (see {doc}`One variant, four representations <one-variant>`).

## 2022: telomere to telomere

The T2T Consortium released its `T2T-CHM13` assembly in 2022, adding close to 200 Mb of new sequence,
representing 8% of the human genome {cite}`nurk2022complete`. `T2T-CHM13` was assembled using DNA
isolated from a hydatidiform mole cell line, which results in a genome that is nearly homozygous and
thus effectively haploid, and long-read sequencing technology. These technological innovations
eliminated phasing errors and enabled gapless reconstruction of entire chromosomes, including highly
repetitive heterochromatic regions.

```{figure} images/t2t_added_bases.png
:alt: Bar chart of sequence added by T2T-CHM13 relative to GRCh38, broken down by region type including satellite arrays, segmental duplications and acrocentric short arms.
:width: 640px

What T2T added: the regions earlier assemblies could not represent at all.
```

`T2T-CHM13` added 1,956 new genes to the reference genome, including 99 predicted protein-coding
genes. Nearly all of the new protein-coding genes were paralogs (duplicates) of highly duplicated gene
families rather than entirely new genes. The vast majority of added sequence was from repetitive
regions that were previously impossible to sequence and assemble: 76% from centromeric satellites,
19% from segmental duplications, and 4% from ribosomal DNA (rDNA) arrays on the short arms of
acrocentric chromosomes.

Hydatidiform mole cell lines are homozygous for the X chromosome (46,XX), because the 46,YY karyotype
is not viable. Thus, `T2T-CHM13`, while nearly complete, did not include a Y chromosome sequence. The
T2T consortium completed a gapless Y chromosome assembly in 2023, yielding a truly complete human
genome reference sequence for the very first time – `T2T-CHM13v2.0` (`hs1`) {cite}`rhie2023complete`.

## 2023: the pangenome

Despite all of the aforementioned improvements to the reference genome, it is not possible to capture
the full extent of global human genetic diversity with a single, linear reference genome. Pangenomes
are designed to do just that. A pangenome is a collection of reference genome sequences from multiple
individuals; it contains the core genome shared among individuals as well as accessory genome
sequences containing population-specific alleles and structural variants. In 2023, the Human
Pangenome Reference Consortium (HPRC) released 94 haplotype assemblies from 47 ancestrally diverse
individuals {cite}`liao2023draft`.

```{figure} images/pangenome_graph.png
:alt: A pangenome graph in which a shared backbone sequence splits into alternative paths at variable sites and rejoins, with several individuals' haplotypes threading different paths.
:width: 680px

A pangenome represents variation as alternative paths rather than as differences from one sequence.
```

Unlike traditional linear reference genomes represented as a single string of text, the pangenome
represents global human diversity as a sequence graph. Variants appear as alternative paths in the
pangenome, rather than differences from a single reference sequence. The pangenome graph structure
captures sequences that are missing from linear references that only represent one haplotype per
locus. This improves both read mapping and variant calling by facilitating the mapping of reads that
would be too different from the reference sequence to map accurately. This is especially relevant for
reads bearing complex structural variants.

The human pangenome and its associated bioinformatics tools are still very much an active area of
development. As such, most human genome analysis pipelines, including the ones described in this book,
still rely on linear genome reference sequences (`GRCh38` and `T2T-CHM13`).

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
