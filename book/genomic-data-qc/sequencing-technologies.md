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

**After this module you should be able to:** (1) compare and contrast the four main genome
sequencing technologies and (2) choose the sequencing technology that best fits a given study design.
```

Chapter 1 contextualized the human genome as a digital store of information that can be computed,
described the history of how the reference was developed and refined over the last quarter century,
and detailed how it serves as a baseline against which sequence reads are compared to call genetic
variants.

This chapter focuses on how genome sequence data are generated, where and how these data can be
accessed, and the process of quality control that is required before the data can be used for
downstream analyses. The sequencing technologies described here all produce sequence reads –
nucleotide text strings inferred from genomic DNA fragments – but they differ in terms of their read length,
accuracy, throughput, and cost. Different sequencing technologies have complementary utility, and the
choice of which technology to use depends on the kind of question that is being asked.

## Evolution of genome sequencing

DNA sequencing technologies have evolved through distinct eras, with all three technologies
described below currently in use.

**Sanger sequencing** (1977) characterizes the sequence of one DNA fragment at a time, generating
reads of ~800–1,000 nucleotides per reaction {cite}`sanger1977dna-ch2`. The first draft of the human
genome sequence was produced using Sanger sequencing, employing 20 sequencing centers across 6
countries over a decade to produce 23 billion base pairs (Gb) of DNA sequence at a cost of
~$300 million {cite}`ihgsc2001initial-ch2,nhgri2021cost`. Sanger sequencing remains the gold standard for per-base accuracy and
is often used to confirm variants discovered with higher-throughput but less accurate methods.

The next-generation sequencing era began almost thirty years after Sanger sequencing was invented,
and it can be divided into second-generation (short-read) sequencing and third-generation
(long-read) sequencing.

**Short-read sequencing** is massively parallel and extremely high-throughput; it characterizes
hundreds of millions to billions of short reads (50–300 bp) in a single run. The first short-read
sequencing platform, 454 pyrosequencing, was released in 2005 {cite}`margulies2005genome`, followed
by Illumina's sequencing-by-synthesis method in 2006 {cite}`bentley2008accurate`. Illumina has been
the most widely used sequencing technology of the NGS era {cite}`goodwin2016coming`. Short-read
sequencing lowered the cost of sequencing a single human genome from hundreds of millions of dollars to
hundreds of dollars.

**Long-read sequencing** methods characterize single DNA molecules and generate sequence reads that
are tens of kilobases in length. PacBio's single-molecule real-time sequencing (SMRT) method was
published in 2009 {cite}`eid2009realtime` and released commercially in 2011. Oxford Nanopore
demonstrated its own continuous single-molecule sequencing in 2009 {cite}`clarke2009continuous`,
with the MinION device released in 2015 {cite}`quick2014reference,ashton2015minion`. Initially, long
reads had high error rates and therefore had to be combined with Illumina short-read data to
increase accuracy. PacBio eventually introduced a high-fidelity (HiFi) version of its technology that
combined long reads with 99.9% per-base accuracy {cite}`wenger2019accurate`, and Oxford Nanopore has
also steadily improved its basecalling chemistry to achieve >99% accuracy. The gapless
telomere-to-telomere human genome assembly (T2T-CHM13) was produced using a combination of PacBio
HiFi and ultra-long Oxford Nanopore reads together with Illumina short reads used for validation and
targeted sequence polishing {cite}`nurk2022complete-ch2`.

The *sequencing chemistry* module describes the underlying biochemistry used by the four most widely
used sequencing technologies: Sanger, Illumina, PacBio, and Oxford Nanopore.

## Differences between sequencing technologies

Sequencing technologies can be compared with respect to:

- **Read length** – the amount of contiguous sequence in a single read. This is crucial for accurate
  read mapping and genome assembly, particularly for repetitive regions of the genome.
- **Accuracy** – the per-base pair error rate and what kind of errors are produced. The error rate
  provides an overall confidence level for the sequence, and the error profile indicates what kind
  of variants can be trusted.
- **Throughput** – how many nucleotides are sequenced in a single sequencing run. 100 Gb of DNA
  sequence is needed to yield 30× coverage of a single human genome, a standard benchmark for human
  whole genome sequencing.
- **Cost** – the cost to sequence a single human genome. The cost figures shown below are for
  sequencing consumables only; DNA library preparation and downstream bioinformatics analysis add to
  these costs.

The metrics for each of these features shown below highlight the complementary utility of the
different sequencing methods.

| | Sanger | Illumina | PacBio HiFi | Oxford Nanopore |
|---|---|---|---|---|
| Read length | ~800 bp | 2 × 150 bp | 15–20 kb | 10–100+ kb |
| Accuracy (per read) | 99.99% | 99.9% | 99.9% | ~99% |
| Main error type | few | substitutions | few, random | insertions and deletions |
| Throughput per run | <0.0001 Gb | 8–10 Tb | 60–120 Gb | 100–200 Gb |
| Cost per genome | — | ~$200 | ~$345 (20×) | ~$1,000 |
| Best suited to | confirming variants | population scale | assembly, structural variants | ultra-long reads, speed |

The values shown in the table are for 2026 manufacturer specifications and list prices
{cite}`illumina2026novaseqx,pacbio2026sprqnx,ont2026promethion`. It should be noted that these values
change every year, particularly for cost, which continues to drop year over year.

```{admonition} Accuracy is an overall rate, but the type of error matters too
:class: warning
A read that is 99.9% accurate has one error per 1,000 nucleotides, giving 100 million errors in the
100 Gb of sequence for a 30× genome coverage. Random errors are typically harmless, since every
position is sequenced ~30 times. Systematic errors that occur in the same position are far more
problematic. For instance, Oxford Nanopore sequencing struggles with runs of a single nucleotide, leading to
systematic errors with small insertions and deletions (indels) {cite}`wang2021nanopore`.
```

## Read length and throughput

These sequencing technologies can also be compared by plotting the read length against the
throughput.

```{figure} images/length_vs_output.png
:alt: Log-log plot of throughput per run against read length. Illumina sits at about 150 bp and 8,000 to 10,500 Gb per run; PacBio HiFi at 15 to 20 kb and 60 to 120 Gb; Oxford Nanopore at 10 to 100 kb and 100 to 200 Gb; Sanger at about 1 kb and under 0.0001 Gb. A dashed line marks one 30x human genome at about 100 Gb.
:width: 720px

Short reads give the highest throughput; long reads give about one genome per run. Both axes are
logarithmic; the boxes span the 2026 specifications in the table above.
```

A single Illumina flow cell can be used to sequence dozens of human genomes to 30× coverage in a
single run, whereas individual PacBio HiFi and Oxford Nanopore flow cells typically yield about one genome. The throughput
of Sanger sequencing is seven orders of magnitude below the other methods; Sanger sequencing is fine
for single gene sequencing, but it is prohibitively slow and time consuming for exome or genome
sequencing.

## Short reads and repetitive DNA

At least half the human genome is made up of repetitive DNA sequences (see
{doc}`../human-genome/genome-by-the-numbers`), which are notoriously difficult to characterize.
Interspersed repeats, mainly transposable elements, make up ~45% of the genome. LINEs (long
interspersed nuclear elements) alone make up 21% of the genome and a single class of SINEs, Alu
elements with >1 million copies, make up 11% {cite}`ihgsc2001initial-ch2`.

```{figure} images/short_vs_long.png
:alt: Schematic genome with two copies of a repeat separated by unique sequence. A short read lying inside the repeat matches both copies, so its position is unknown. A long read spanning the repeat into unique flanking sequence has one position.
:width: 760px

A read must span a repeat, or be anchored outside it, to be accurately mapped.
```

Sequence read length is a rate-limiting factor for accurate read mapping and assembly. A short read
that falls within a repeat sequence will match every copy of that repeat equally well, making it
impossible to accurately map to the reference genome. Multi-mapping reads of this kind are typically
discarded, or mapped randomly, by read-to-genome mapping algorithms. Long reads that span the entire
length of repeats and capture adjacent unique sequence resolve this issue, since they can be
unambiguously mapped to a single genomic region. That is why structural variants are called far more
accurately with long-read sequencing {cite}`logsdon2020longread`. The T2T consortium used long-read
sequencing to characterize repetitive regions, particularly centromeric satellites and segmental
duplications (see {doc}`../human-genome/building-the-reference`), and produce a gapless end-to-end
human genome assembly (T2T-CHM13) {cite}`nurk2022complete-ch2`.

## Choosing the best sequencing technology

Sequencing technologies have strengths and weaknesses, and there is no single best method for any
study. The choice of technology depends on the study design or question that is being asked.

- **Sanger: variant confirmation.** The high accuracy of Sanger sequencing makes it ideal for
  validating genetic variants. Clinical genetic laboratories often confirm variants discovered by
  exome sequencing with Sanger sequencing before they are reported. Sanger sequencing also remains
  the method of choice for sequencing single PCR products.
- **Illumina: sequencing many people.** Its extremely high throughput makes Illumina ideal for
  large-scale genomic studies, such as population biobanks that sequence the genomes of hundreds of
  thousands of participants. The All of Us Research Program used Illumina to sequence 245,388
  participant genomes {cite}`allofus2024genomic`, and the UK Biobank used it to sequence 490,640
  participant genomes {cite}`ukb2025wgs`.
- **PacBio HiFi and Oxford Nanopore: assembly and structural variants.** Long-read sequencing has
  resolved key problems that were intractable with short-read sequencing. Long reads are ideal for
  assembling repetitive regions, characterizing structural variants, and haplotype phasing –
  determining which genetic variants lie on the same chromosome copy {cite}`logsdon2020longread`.
- **Oxford Nanopore: speed and portability.** Bases in Oxford Nanopore reads are called as the DNA
  passes through the pore, allowing bioinformatics analysis to occur
  simultaneously with sequencing. Ultrarapid Oxford Nanopore sequencing, and paired analysis, can provide genetic
  diagnoses to critically ill patients in hours rather than days {cite}`gorzynski2022ultrarapid`.

The throughput and cost of short-read sequencing make it ideal for population-scale studies, whereas
long reads can resolve genomic regions that are inaccessible to short-read sequencing.

## Self-check

Pick an answer to see whether it is right and why. You can change your answer as often as you like.

```{code-cell} ipython3
:tags: [remove-input]
import sys; sys.path.insert(0, "..")
from gab_quiz import quiz
quiz("quizzes/sequencing-technologies.json")
```
