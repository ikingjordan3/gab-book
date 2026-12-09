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
drive. This book provides an introduction to how bioinformatics can help us to convert that raw
sequence information into actionable knowledge.

## From information to knowledge

Applied bioinformatic analysis of the human genome involves a sequence of steps, each one leading
closer to a meaningful interpretation of human genetic variation:

| Stage | What you have | What it takes to get there |
|---|---|---|
| Sequence | Reads from an instrument | A sequencing experiment |
| Alignment | Reads placed on a reference | A reference genome and an aligner |
| Variants | Differences from the reference | A variant caller |
| Annotation | Variant functional consequences | Gene models and variant effect databases |
| Interpretation | What this means for this person | Allele frequencies, clinical evidence, statistical genetics |

Each step in this process results in a **loss of information** but a **gain in knowledge**. 150 GB of
sequence reads does not tell us anything about an individual, whereas 4.5 million variants gets us a
lot closer to biological insight. Indeed, a single genetic variant with a known clinical consequence can
be directly actionable. A pathogenic G>T variant at position 682 of the *LDLR* gene coding sequence —
c.682G>T (p.Glu228Ter) — resulting in a premature stop codon, causes familial hypercholesterolemia
{cite}`hobbs1992molecular`. This variant not only
causes disease, but it is **actionable**. Early, aggressive lipid-lowering therapy can greatly reduce the
risk of disease for variant carriers, and family cascade screening can identify relatives who carry
the same variant and are thus at high risk of disease.

The first three lines in the table represent analysis steps that are mechanical and for the most part
solved. There are widely used, best practice tools that can execute each of these steps, yielding
reliable results. The last two steps, focused on these genetic variants – what genetic variation
means for how we differ – are where the open problems remain. Most of the book is squarely focused on these last two areas in
light of the challenges that they entail and the opportunities that they provide.

## What makes results reliable

For the results of any genome analysis to be reliable, they must be checked against an external source
of **ground-truth**.

- Variant calls can be scored against a benchmark genome with known variants
  {cite}`hansen2026complete`.
- Clinical associations can be checked against known findings.
- Polygenic scores can be validated in a held-out cohort.

This is often not the case in other computational disciplines. With bioinformatics and genomics, we
can often, but not always, find out if our analysis is reliable. Any bioinformatics pipeline that
produces a result that cannot be externally validated is one that should be treated with extreme
caution. This is especially relevant in the age of artificial intelligence (AI), where the
implementation and execution of bioinformatics pipelines are increasingly outsourced to AI agents.

## Structure and content of the book

The chapters of this book follow the dependency order of the bioinformatics analyses that are
presented; every concept is presented before the next chapter where it is needed. Chapters 1-4 cover
the concepts and tools needed to generate a reliable set of human genetic variants. The remaining
chapters are about the biological interpretation of these genetic variants -- what genetic variation
means for who we are. Chapters 5-7 cover genome variation and ancestry, and chapters 8-14 cover
various aspects of clinical genetics.

| Ch | Chapter | What it adds |
|---|---|---|
| 1 | The human genome | The nature of the human genome and its reference sequence |
| 2 | Genomic data & quality control | Accessing human genome sequence data and assessing its quality |
| 3 | Read to genome mapping | Mapping sequence reads to the human genome reference |
| 4 | Variant calling | Analyzing mapped sequence reads to call genetic variants |
| 5 | Genetic variation & population genetics | Allele and genotype frequencies, Hardy-Weinberg, heterozygosity, $F_{ST}$ |
| 6 | Genetic ancestry & admixture | Genotype-based ancestry inference: principal components and admixture |
| 7 | Local & fine-scale ancestry | Haplotype-based ancestry inference, chromosome by chromosome |
| 8 | Rare, monogenic disease | Discovery of genetic variants that cause disease |
| 9 | Clinical genetic testing | Testing for genetic variants that cause disease |
| 10 | Complex traits & GWAS | Genetic associations with common, complex disease |
| 11 | Post-GWAS analysis | Going from genetic associations to biological insight |
| 12 | Polygenic risk scores | Turning association statistics into disease risk prediction |
| 13 | Cancer genomics | Somatic variation, and the tumor profile that guides treatment |
| 14 | Pharmacogenomics | Variation that predicts how a person responds to a drug |

## Genomics and Applied Bioinformatics textbook

*Computing the Human Genome* was written as the companion textbook for the Genomics & Applied
Bioinformatics (BIOS 4150 / BIOL 6150) course that I teach at Georgia Tech. Each chapter corresponds
to one week of class material. Each module corresponds to a single lecture block, with more
information than the lecture has time to cover. For students of my course, the expectation is that
you will work through the modules in order prior to class, answer the self-check questions for each
module, attend Monday and Wednesday lectures, and arrive at the Friday lab session having already
assimilated the concepts that you will then put into action with your class projects.

## Self-check

Pick an answer to see whether it is right and why. You can change your answer as often as you like.

```{code-cell} ipython3
:tags: [remove-input]
import sys; sys.path.insert(0, "..")
from gab_quiz import quiz
quiz("quizzes/computing-the-human-genome.json")
```
