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

# Trimming and filtering

```{admonition} Module at a glance
**Lecture:** Data access & quality control &nbsp;·&nbsp; **Prerequisite:** {doc}`quality-metrics`

**After this module you should be able to:** (1) choose between trimming, filtering and leaving reads
alone, and (2) explain why paired reads must be filtered together and what trimming cannot fix.
```

{doc}`Quality metrics <quality-metrics>` showed how to find problems in reads. This module describes
what to do about them. The guiding rule is to fix only what is broken, with the gentlest tool that
fixes it. The tool used in this book is fastp {cite}`chen2018fastp`, which trims, filters and
reports in a single pass. Trimmomatic {cite}`bolger2014trimmomatic` and cutadapt
{cite}`martin2011cutadapt` do the same jobs.

## Trim, filter, or leave alone

There are three possible responses to a problem in a read.

- **Trim** removes part of a read. Adapter sequence is cut where it begins, and low-quality 3′ ends
  are cut, usually by sliding a window along the read and stopping where the mean quality of the
  window falls below a threshold such as Q20.
- **Filter** removes whole reads: reads left shorter than a minimum length after trimming, often 36
  or 50 nucleotides, and reads with too many uncalled nucleotides (`N`).
- **Leave alone** is often the right answer. Aligners clip mismatching read ends during mapping, and
  variant callers weigh each nucleotide by its quality score, so a mild loss of quality costs little.

Trimming too hard loses information. Shorter reads map less uniquely, for the reason described in
{doc}`sequencing-technologies`, and aggressive quality trimming discards sequence that downstream
tools could have used {cite}`delfabbro2013extensive`. For current Illumina data, removing adapters plus light quality
trimming is the usual practice.

A typical fastp command for paired reads detects adapters from overlapping read pairs, trims 3′
ends whose four-nucleotide window falls below Q20, drops reads shorter than 50 nucleotides or with
any `N`, and writes a report:

```bash
fastp -i R1.fastq.gz -I R2.fastq.gz -o R1.trim.fastq.gz -O R2.trim.fastq.gz \
      --detect_adapter_for_pe --cut_tail --cut_tail_mean_quality 20 \
      --length_required 50 --n_base_limit 0 --json report.json
```

Every count fastp reports – reads in, reads passing, reads too short, reads with too many `N`, reads
with adapters trimmed – is in its JSON report, so the effect of each choice can be measured exactly.

## Pairs must stay pairs

The R1 and R2 files of a paired-end dataset correspond record by record: the thousandth record of R1
and the thousandth record of R2 are the two ends of one fragment ({doc}`reads-and-coverage`).
Mappers rely on that order. If a filter removes a read from R1 but leaves its mate in R2, every later
record is paired with the wrong mate, and the mapping is wrong without any error message.

Tools that handle pairs process both files together. When one read of a pair fails, they either
drop both or move the surviving mate to a separate file of unpaired reads. fastp does this when it
is given both files.

## What trimming cannot fix

Trimming repairs individual reads. Some problems are not in individual reads.

- **Contamination.** A read from a contaminating organism is a perfectly good read of the wrong
  genome. Trimming leaves it intact, and the second GC peak in {doc}`quality-metrics` survives
  trimming unchanged. Contaminating reads are removed by screening against likely contaminants, or
  they fail to map to the human reference.
- **Duplicates.** After the degraded HG002 copy described in {doc}`quality-metrics` was trimmed,
  FastQC's duplication check passed and fastp estimated a duplication rate below 1%. The duplicates
  had not gone anywhere. Trimming had cut each copy to a different length, and sequencing errors had
  made the copies differ, so tools that compare read sequences no longer recognized them. That is
  why duplicates are marked after mapping, where copies of one fragment share a start position.
- **A degraded sample.** If most fragments are short, trimming adapters leaves short reads, and short
  reads cannot be placed in repeats. Better data come only from a better sample.

After trimming, the same checks are run again. A clean report shows that the reads are ready to
map; a report that still fails shows which problems trimming could not fix.

## Self-check

Pick an answer to see whether it is right and why. You can change your answer as often as you like.

```{code-cell} ipython3
:tags: [remove-input]
import sys; sys.path.insert(0, "..")
from gab_quiz import quiz
quiz("quizzes/trimming-and-filtering.json")
```
