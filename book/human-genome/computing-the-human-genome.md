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

# Computing the human genome

```{admonition} Module at a glance
**Lecture:** Computing the human genome &nbsp;·&nbsp; **Prerequisite:** {doc}`amount-of-information`

**After this module you should be able to:** describe the path from sequence to interpretation that
the rest of this book follows, and say what each stage adds.
```

The previous four modules established that a genome is information, that the information is digital,
and that it is small enough to fit on a disc. None of that tells you anything about a person. Turning
sequence into something that can be acted on is the work of the field this course is about.

## From information to knowledge

Applied bioinformatics is a sequence of translations, each one discarding detail and adding meaning:

| Stage | What you have | What it takes to get there |
|---|---|---|
| Sequence | Reads from an instrument | A sequencing experiment |
| Alignment | Reads placed on a reference | A reference genome and an aligner |
| Variants | Differences from the reference | A variant caller, and a truth set to check it |
| Annotation | Which variants fall in genes, and what they do | Gene models and databases |
| Interpretation | What this means for this person | Population frequencies, clinical evidence, statistics |

Each row throws information away. That is not a defect; it is the point. A hundred gigabytes of reads
is not knowledge about anybody. Four million variants is closer. One variant with a known clinical
consequence is actionable.

The upper rows are mechanical and nearly solved. The lower rows are where the open problems are, and
they are where this course spends most of its time.

## What makes a result trustworthy

A theme runs through every lab in this book, and it is worth stating before the first one: **every
analysis is checked against something external**.

- Variant calls are scored against a benchmark genome with a known answer.
- Ancestry estimates are compared with reference panels.
- Polygenic scores are evaluated in a held-out cohort.

This is unusual among computational disciplines, and it is a gift. In genomics you can often find out
whether you were right. Any pipeline that produces an answer without a way of checking it is a
pipeline you should not trust, including your own.

## What the rest of the book does

The chapters follow dependency order rather than historical order. Each one needs the one before it:

1. **The human genome** — this chapter. What a genome is, and the reference that gives every base an
   address.
2. **Genomic data and quality control** — where sequence data comes from and how to tell whether it is
   any good.
3. **Read mapping and variant calling** — turning reads into differences, and checking them against a
   truth set.
4. **Genetic inheritance** and **rare, monogenic disease** — how variants travel through families, and
   what happens when one of them breaks a gene outright.
5. **Clinical genetic testing** — how a laboratory decides whether a variant means anything.
6. **Complex traits, GWAS and polygenic scores** — what to do when thousands of variants each
   contribute a little.
7. **Cancer genomics** and **pharmacogenomics** — somatic variation, and variation that predicts drug
   response.
8. **Genetic diversity, PCA, ancestry and admixture** — the population structure that all of the above
   depends on.

Interpretation is the destination. The early chapters exist to get you there with results you can
defend.

## The textbook

This book, *Computing the Human Genome*, is the reading for the course. Each chapter corresponds to a
week; each module to a block of a lecture, with more detail than the lecture has time for. Work through
the modules in order, answer the self-check questions, and arrive at the Friday lab having already met
the ideas you are about to use.

## Self-check

Pick an answer to see whether it is right and why. You can change your answer as often as you like.

```{code-cell} ipython3
:tags: [remove-input]
import sys; sys.path.insert(0, "..")
from gab_quiz import quiz
quiz("quizzes/computing-the-human-genome.json")
```
