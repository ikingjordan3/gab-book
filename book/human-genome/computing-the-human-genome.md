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

**After this module you should be able to:** (1) describe the path from genome sequence to variant
interpretation that the rest of this book follows, and (2) indicate what each stage adds to the
analysis.
```

The previous four modules in this chapter established that the human genome is information, that the
information is stored as a digital code, and that it is small enough to fit on a compact disc or USB
drive. None of that tells you anything about how the DNA code specifies an individual person. This
book is an introduction to how bioinformatics can help us to convert raw sequence information into
actionable knowledge.

## From information to knowledge

Applied bioinformatics is a sequence of analysis steps, each one leading closer to a meaningful
interpretation of human genetic variation:

| Stage | What you have | What it takes to get there |
|---|---|---|
| Sequence | Reads from an instrument | A sequencing experiment |
| Alignment | Reads placed on a reference | A reference genome and an aligner |
| Variants | Differences from the reference | A variant caller |
| Annotation | Variant functional consequences | Gene models and variant effect databases |
| Interpretation | What this means for this person | Allele frequencies, clinical evidence, statistical genetics |

Each step in this process results in a loss of information but a gain in knowledge. 100 GB of
sequence reads does not tell us anything about an individual, whereas 4 million variants gets us a lot
closer to biological insight. Indeed, a single genetic variant with a known clinical consequence can
be directly actionable. A pathogenic G>T variant at position 682 of the *LDLR* gene coding sequence,
resulting in a premature stop codon, causes familial hypercholesterolemia. This variant not only
causes disease, but it is actionable. Early, aggressive lipid-lowering therapy can greatly reduce the
risk of disease for variant carriers, and family cascade screening can identify affected relatives at
high risk of disease.

The first three lines in the table represent analysis steps that are mechanical and for the most part
solved. There are widely used, best practice tools that can execute each of these steps, yielding
reliable results. The last two steps are where the open problems remain. Most of the book is squarely
focused on these last two areas in light of the challenges that they entail and the opportunities that
they provide.

## What makes results trustworthy

For the results of any genome analysis to be reliable, they must be checked against an external source
of ground-truth.

- Variant calls can be scored against a benchmark genome with known variants.
- Clinical associations can be checked against known findings.
- Polygenic scores can be validated in a held-out cohort.

This is often not the case in other computational disciplines. With bioinformatics and genomics, we
can often, but not always, find out if our analysis is reliable. Any bioinformatics pipeline that
produces a result that cannot be externally validated is one that should be treated with extreme
caution. This is especially relevant in the age of artificial intelligence (AI), where the
implementation and execution of bioinformatics pipelines are increasingly outsourced to AI agents.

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
