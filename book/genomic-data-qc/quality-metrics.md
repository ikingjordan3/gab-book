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

# Quality metrics

```{admonition} Module at a glance
**Lecture:** Data access & quality control &nbsp;·&nbsp; **Prerequisite:** {doc}`fastq-and-phred`

**After this module you should be able to:** (1) interpret the main read-quality metrics, and
(2) connect each one to the failure that produces it.
```

Every later result inherits the quality of the reads, and most later steps cannot detect a problem
that began here. Quality control asks what could have gone wrong before analysis starts. The tool
used throughout this book is FastQC {cite}`andrews2010fastqc`, which summarizes a FASTQ file in a
set of checks, each marked pass, warn or fail.

## What can go wrong, and where

Problems arise at three stages, and the stage decides what can be done about each one.

- **Sample.** Degraded DNA yields short fragments; contamination adds reads from another organism or
  another person.
- **Library.** Fragments shorter than the read let the sequencer read into the adapter; low input or
  too many PCR cycles produce duplicate copies of the same fragment; PCR amplifies fragments with
  extreme GC content poorly {cite}`aird2011analyzing`.
- **Sequencer.** Quality decays along each read as the copies in a cluster fall out of step (see
  {doc}`sequencing-chemistry`), and instrument faults produce uncalled nucleotides, written as `N`.

Only some of these can be fixed by editing the reads. Adapters and poor read ends can be trimmed,
and duplicates can be marked after mapping. Contamination and degraded samples usually mean
sequencing again.

The figures in this module compare two versions of the same data: 500,000 read pairs of the HG002
chromosome 20 reads described in {doc}`data-access`, and a degraded copy of the same reads with
problems planted on purpose for this chapter's lab. Each planted problem matches one FastQC check.

## Quality along the read

```{figure} images/qc_per_base_quality.png
:alt: Per-base quality of read 2 along 148 cycles. The clean reads keep a median of Q34 to the last cycle; the degraded copy falls below Q30 after cycle 100 and to a median of Q8 at cycle 148. Shaded bands show the 25th to 75th and 10th to 90th percentiles.
:width: 680px

Per-base quality of read 2: median, with 25–75% and 10–90% bands. The clean reads stay above Q30;
the degraded copy falls to a median of Q8 by the last cycle.
```

**Per-base sequence quality** shows the distribution of Phred scores at each position of the read.
Clean HG002 read 2 starts near Q40 and settles at Q34–35 to the last cycle; the steps in the line
are Illumina's binning of quality values into a few levels. The degraded copy has a planted 3′
decay, with its nucleotides corrupted at the rate the quality implies: Q8 is about one error in six.
Read 2 is shown because it is usually the weaker mate. The response to quality decay is to trim the
low-quality 3′ ends, not to discard the reads.

## Adapters and short inserts

```{figure} images/qc_adapter_content.png
:alt: Percent of reads containing the Illumina adapter by position. Near zero for the clean reads; for the degraded copy 1.1% from the first position, rising steadily from position 30 to 21% by position 148.
:width: 680px

Adapter content of read 1. Clean HG002 has almost none; the degraded copy reaches 21% by the last
cycle.
```

If a fragment is shorter than the read length – a 120 bp insert read for 148 cycles, say – the read
runs past the end of the insert into the adapter. **Adapter content** reports, for each position,
the percentage of reads in which the Illumina adapter sequence has begun. It rises toward the 3′ end,
and it is high when fragments are short. Clean HG002 has almost none (0.1%). In the degraded copy,
20% of pairs were given inserts of 30–120 bp, so the curve climbs from position 30. The flat 1.1%
from position 1 is **adapter dimers**: two adapters joined with no insert between them. Adapter
sequence does not map and creates false mismatches, so it is cut.

## Duplicates

```{figure} images/qc_duplication.png
:alt: Bar chart of the percentage of reads by number of copies. In the clean reads 99.6% occur once; in the degraded copy 52% occur once and the rest are spread across 2 to 10 or more copies.
:width: 680px

Reads grouped by their first 50 nucleotides. Nearly every clean read is unique; about half the
degraded reads are copies.
```

A **PCR duplicate** is a copy of the same original fragment, not independent evidence. Duplicates
make coverage look higher than it is, and a PCR error copied many times can look like a
well-supported variant. A library with few unique fragments shows high duplication. Clean HG002 was
prepared without PCR: 99.6% of reads are unique by FastQC's measure, which groups reads by their
first 50 nucleotides. In the degraded copy, 40% of pairs were given extra copies, and only 52% of
reads are unique. Duplicates are identified reliably only after mapping, where copies share the same
start position, so they are marked in the next chapter rather than removed here.

## Composition and overrepresented sequences

```{figure} images/qc_gc_content.png
:alt: Per-read GC content. The clean reads follow one curve centered near 40% GC; the degraded copy adds a second hump near 66% GC from a simulated contaminant and a spike near 22% GC from adapter dimers.
:width: 680px

GC content per read. The degraded copy adds a hump at 66% (a simulated contaminant) and a spike at
22% (adapter dimers).
```

Reads from one human genome give a single distribution of **GC content**. The clean HG002
chromosome 20 reads have a mean of 43%. FastQC compares the observed curve with a normal curve
fitted to it, and real human data never match exactly: the shoulder near 50% is GC-rich chromosome
20 sequence, not a problem. The degraded copy carries 6% of pairs from a simulated genome with 66%
GC, which appears as a second hump. A second hump is the usual sign of contamination, often by
bacteria. The contaminant here is random sequence, not a real organism.

The spike near 22% GC is the adapter dimers: adapter sequence followed by a run of A is AT-rich. The
same reads top the **overrepresented sequences** table, which lists any exact sequence making up more
than 0.1% of reads. FastQC identifies the top entry, `AGATCGGAAGAGCACACGTCTGAACTCCAGTCAC…`, 1.1% of
read 1, as an Illumina TruSeq adapter.

## Metrics at a glance

| Metric | Detects | Likely cause | What to do |
|---|---|---|---|
| Per-base quality | poor 3′ ends | chemistry falling out of step | trim ends |
| Adapter content | adapter in reads | short inserts | cut adapters |
| Duplication | repeated fragments | low input, too much PCR | mark after mapping |
| GC content | skewed or second peak | contamination, PCR bias | investigate |
| Overrepresented sequences | one sequence, very often | adapter dimers, contamination | remove |
| N content | uncalled nucleotides | instrument fault | filter reads |

A warning from FastQC is a question, not a verdict. Its thresholds assume a random genomic library,
and some library types fail some checks legitimately.

## Self-check

Pick an answer to see whether it is right and why. You can change your answer as often as you like.

```{code-cell} ipython3
:tags: [remove-input]
import sys; sys.path.insert(0, "..")
from gab_quiz import quiz
quiz("quizzes/quality-metrics.json")
```
