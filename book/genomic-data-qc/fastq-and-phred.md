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

# FASTQ and Phred scores

```{admonition} Module at a glance
**Lecture:** Data access & quality control &nbsp;·&nbsp; **Prerequisite:** {doc}`data-access`

**After this module you should be able to:** (1) read a FASTQ record, and (2) convert between quality
characters, Phred scores and error probabilities.
```

Sequencing reads are stored in **FASTQ** files: FASTA, described in chapter 1, plus a quality score
for every nucleotide {cite}`cock2010sanger`. This module reads one record from the HG002 data and
decodes its quality scores.

## Anatomy of a FASTQ record

Every FASTQ record is exactly four lines.

```{figure} images/fastq_record.png
:alt: A real four-line FASTQ record from HG002 chromosome 20. Line 1 is a HiSeq read name beginning with @; line 2 shows the first 40 of 148 nucleotides; line 3 is a plus sign; line 4 is a quality string with one character per nucleotide. One nucleotide, T, is highlighted with its quality character, 5.
:width: 760px

One read from the HG002 data, showing the first 40 of its 148 nucleotides. Each nucleotide has a
quality character directly below it.
```

1. A **header** that begins with `@` and names the read. Illumina read names record where the read
   came from: instrument, run, flow cell, lane, tile, and the x and y position of the cluster. The
   read in the figure, `HISEQ1:26:HA2RRADXX:1:2113:6064:54440`, came from run 26 on flow cell
   `HA2RRADXX`, lane 1, tile 2113.
2. The **sequence**: the nucleotides called.
3. A **separator**, `+`, sometimes followed by the read name again.
4. A **quality string**, exactly as long as the sequence, with one character per nucleotide.

A 30× human genome holds about 620 million such records ({doc}`reads-and-coverage`).

## Phred quality scores

Each quality character encodes a **Phred score**, *Q*, the sequencer's estimate of how likely it is
that the base call is wrong. The scale is named for Phred, the base-calling program written by Brent
Ewing and Phil Green for Sanger traces {cite}`ewing1998basecalling`. If *P* is the probability that
the call is wrong,

$$
Q = -10 \log_{10} P \qquad\text{so}\qquad P = 10^{-Q/10}
$$

The scale is logarithmic: every 10 points means ten times fewer errors.

| Phred score | Probability the call is wrong | Accuracy |
|---|---|---|
| Q10 | 1 in 10 | 90% |
| Q20 | 1 in 100 | 99% |
| Q30 | 1 in 1,000 | 99.9% |
| Q40 | 1 in 10,000 | 99.99% |

**Q30** is the field's shorthand for good. The accuracy row of the table in
{doc}`sequencing-technologies` can be read in these terms: Illumina's 99.9% is Q30, nanopore's
~99% is Q20, and Sanger's 99.99% is Q40. A score is an estimate, calibrated against known
sequence. It is reliable on average but not for any single nucleotide, which is one reason variant
callers recalibrate quality scores.

## Quality as a character

To keep one character per nucleotide, each score is stored as the character whose ASCII code is
*Q* + 33. The character `!` has ASCII code 33, so it stands for Q0. Decoding reverses the
arithmetic: subtract 33 from the character's ASCII code. This encoding is called **Phred+33**, and
all current data use it {cite}`cock2010sanger`.

This python code decodes the first 40 quality characters of the read in the figure.

```{code-cell} ipython3
seq  = "TAAATGATAATTGGATGTGAGAAGAGGCCGGGGGTGGTAT"
qual = "@CCFFFFFGHGHHJJGIGIJJIEIJJEGGGIJGI5:B<CE"
for i in (0, 3, 14, 34, 35):
    c = qual[i]
    Q = ord(c) - 33
    print(f"position {i + 1:>2}  {seq[i]}  '{c}'  ASCII {ord(c)}  Q{Q}  P(error) = {10 ** (-Q / 10):.5f}")
```

The highlighted T at position 35 has quality character `5`: ASCII 53, so Q20, one chance in a
hundred that the call is wrong. Its neighbors are `I` (Q40) and `:` (Q25).

```{admonition} An older encoding
:class: warning
Some Illumina data produced before 2011 use **Phred+64**, in which `@` stands for Q0. A Phred+64
file decoded as Phred+33 reports every quality 31 points too high. Quality-control tools detect the
encoding from the range of characters present {cite}`cock2010sanger`. The quality character `+` is
also a reminder to parse FASTQ by counting four lines per record, never by searching for `@` or `+`,
since both can appear in a quality string.
```

The sequence says what was read, and the quality string says how far to trust each nucleotide of it.

## Self-check

Pick an answer to see whether it is right and why. You can change your answer as often as you like.

```{code-cell} ipython3
:tags: [remove-input]
import sys; sys.path.insert(0, "..")
from gab_quiz import quiz
quiz("quizzes/fastq-and-phred.json")
```
