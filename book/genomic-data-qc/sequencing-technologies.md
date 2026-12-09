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

# Sequencing technologies

```{admonition} Module at a glance
**Lecture:** Genomic data &nbsp;·&nbsp; **Prerequisite:** {doc}`../human-genome/coordinate-system`

**After this module you should be able to:** (1) compare the four main sequencing technologies by
read length, accuracy, throughput and cost, and (2) choose the technology that fits a given question.
```

Chapter 1 described the human genome as information and the reference genome as a model of it.
This chapter turns to data: how the sequence of a genome is read, and how the resulting data are
obtained and checked before they are trusted. Every technology described here produces the same
kind of output – **reads**, strings of nucleotides copied from fragments of DNA – but they differ
widely in how long those reads are, how accurate they are, and how many of them a single run
produces.

## Three eras of sequencing

DNA sequencing has gone through three eras, and all three are still in use.

**Sanger sequencing** (1977) reads one DNA fragment at a time, about 800–1,000 nucleotides per
reaction {cite}`sanger1977dna-ch2`. The Human Genome Project produced the first draft of the human
reference almost entirely by this method, over more than a decade {cite}`ihgsc2001initial-ch2`.

**Short-read sequencing**, often called next-generation sequencing, reads hundreds of millions to
billions of short fragments in parallel. The first commercial platform appeared in 2005
{cite}`margulies2005genome`, and Illumina's sequencing-by-synthesis chemistry, used to sequence a
whole human genome in 2008 {cite}`bentley2008accurate`, has dominated since
{cite}`goodwin2016coming`. Massively parallel sequencing is what brought the cost of a genome down
from millions of dollars to hundreds.

**Long-read sequencing** reads single DNA molecules tens of kilobases long. PacBio's single-molecule
real-time sequencing was published in 2009 {cite}`eid2009realtime`, and Oxford Nanopore's platform
produced ultra-long reads from a human genome in 2018 {cite}`jain2018nanopore`. Early long reads
were noisy. PacBio's HiFi reads, introduced in 2019, combined long reads with high accuracy
{cite}`wenger2019accurate`. The gapless telomere-to-telomere human genome was assembled from HiFi
and ultra-long nanopore reads together {cite}`nurk2022complete-ch2`.

The {doc}`sequencing chemistry <sequencing-chemistry>` module describes how each of these
technologies reads DNA.

## What differs between technologies

Four properties are enough to compare every platform described in this book:

- **Read length** – how much contiguous sequence one read gives. It decides what can be placed
  uniquely in the genome.
- **Accuracy** – how often a nucleotide is called wrong, and what kind of error it is. The error
  type decides which variants can be trusted.
- **Throughput** – how many nucleotides one run produces. A 30× human genome needs about 100 Gb
  of sequence, so throughput divided by 100 Gb gives genomes per run.
- **Cost** – what one genome costs to sequence. The figures below are for sequencing consumables;
  library preparation and computing add to them.

The four trade against each other, and no platform leads on all of them.

| | Sanger | Illumina | PacBio HiFi | Oxford Nanopore |
|---|---|---|---|---|
| Read length | ~800 bp | 2 × 150 bp | 15–20 kb | 10–100+ kb |
| Accuracy (per read) | 99.99% | 99.9% | 99.9% | ~99% |
| Main error type | few | substitutions | few, random | insertions and deletions |
| Output per run | <0.0001 Gb | 8–10 Tb | 60–120 Gb | 100–200 Gb |
| Cost per genome | — | ~$200 | ~$345 (20×) | ~$1,000 |
| Best suited to | confirming variants | population scale | assembly, structural variants | ultra-long reads, speed |

Values are 2026 manufacturer specifications and list prices
{cite}`illumina2026novaseqx,pacbio2026sprqnx,ont2026promethion`, rounded. They change every year,
and the cost row changes fastest. The nanopore cost is the least certain figure in the table: it
depends on how many genomes share a flow cell.

```{admonition} Accuracy is a rate, and the type of error matters too
:class: warning
A read that is 99.9% accurate still carries about one error per 1,000 nucleotides, or roughly
100 million errors in the 100 Gb of a 30× genome. Most are harmless, because the same position is
read many times and random errors rarely agree. Errors that repeat in the same place are harder to correct. Nanopore reads miscount
the length of runs of one repeated nucleotide, so their errors are mostly small insertions and
deletions {cite}`wang2021nanopore`.
```

## Read length and throughput

Plotting read length against output per run shows how far apart the technologies are.

```{figure} images/length_vs_output.png
:alt: Log-log plot of output per run against read length. Illumina sits at about 150 bp and 8,000 to 10,500 Gb per run; PacBio HiFi at 15 to 20 kb and 60 to 120 Gb; Oxford Nanopore at 10 to 100 kb and 100 to 200 Gb; Sanger at about 1 kb and under 0.0001 Gb. A dashed line marks one 30x human genome at about 100 Gb.
:width: 720px

Short reads give enormous output; long reads give about one genome per run. Both axes are
logarithmic; the boxes span the 2026 specifications in the table above.
```

One Illumina flow cell holds dozens of human genomes, and one HiFi or nanopore flow cell holds
about one. Sanger sequencing sits seven orders of magnitude below the rest: fine for checking one
exon, impossible for a genome.

## Short reads and long repeats

Read length matters most because about half of the human genome is repetitive (see
{doc}`../human-genome/genome-by-the-numbers`). Alu elements are ~300 bp long, with about a million
copies; L1 elements are up to 6 kb; segmental duplications run to hundreds of kilobases, and some
copies are more than 99% identical {cite}`logsdon2020longread`.

```{figure} images/short_vs_long.png
:alt: Schematic genome with two copies of a repeat separated by unique sequence. A short read lying inside the repeat matches both copies, so its position is unknown. A long read spanning the repeat into unique flanking sequence has one position.
:width: 760px

A read must span a repeat, or be anchored outside it, to be placed.
```

A short read that falls entirely inside one copy of a repeat matches every copy equally well, so
its position cannot be determined. A long read that spans the repeat into unique sequence on
either side has exactly one place to go. That is why short-read genomes still miss a few percent
of the genome, why the complete T2T assembly needed long reads {cite}`nurk2022complete-ch2`, and why
structural variants are called more completely from long reads {cite}`logsdon2020longread`.

## Which technology for what

Each technology has a use it does best.

- **Sanger: confirm one variant.** Clinical laboratories often confirm a finding by Sanger
  sequencing before it is reported. It is also the method of choice for checking a single PCR
  product.
- **Illumina: sequence many people.** The All of Us Research Program released 245,388 short-read
  genomes in 2024 {cite}`allofus2024genomic`, and UK Biobank published 490,640 in 2025
  {cite}`ukb2025wgs`.
- **HiFi and nanopore: resolve what short reads miss.** Long reads are used for genome assembly,
  structural variants and phasing – sorting variants onto the two copies of a chromosome
  {cite}`logsdon2020longread`.
- **Nanopore: speed and portability.** Nanopore reads are basecalled as the DNA passes through the
  pore, so analysis can start before the run ends. Ultrarapid nanopore sequencing has delivered
  genetic diagnoses to critically ill patients in hours rather than days
  {cite}`gorzynski2022ultrarapid`.

Short reads are cheap enough for whole populations, and long reads complete the parts of the genome
that short reads cannot place.

## Self-check

Pick an answer to see whether it is right and why. You can change your answer as often as you like.

```{code-cell} ipython3
:tags: [remove-input]
import sys; sys.path.insert(0, "..")
from gab_quiz import quiz
quiz("quizzes/sequencing-technologies.json")
```
