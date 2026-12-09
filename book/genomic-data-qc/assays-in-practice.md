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

# Assays in practice

```{admonition} Module at a glance
**Lecture:** Genomic data &nbsp;·&nbsp; **Prerequisite:** {doc}`sequencing-technologies`

**After this module you should be able to:** (1) distinguish genotyping arrays, gene panels, exomes
and genomes by what each measures, and (2) match an assay to the question it is used to answer.
```

The {doc}`sequencing technologies <sequencing-technologies>` module compared the machines that read
DNA. In practice, the choice that matters more is how much of the genome to look at. Four assays
are in common use: genotyping arrays, gene panels, exomes and whole genomes. They are ordered here
from the smallest share of the genome to the largest, and the cost rises in the same order.

## Four ways to look at a genome

Only one of the four is not sequencing. A **genotyping array** measures the genotype at positions
chosen in advance, typically 0.5–2 million of them. A **gene panel** sequences the genes known to
cause one group of diseases, from tens to hundreds of genes. An **exome** sequences the
protein-coding exons of all genes, about 1–2% of the genome {cite}`ng2009targeted`. A **genome**
sequences nearly everything.

This python code calculates the share of the haploid genome that each assay reads, using round
numbers for the size of each target.

```{code-cell} ipython3
genome = 3.1e9                                    # haploid genome, nucleotides
targets = {"array (1 million sites)": 1e6,
           "panel (100 genes, ~3 kb of exon each)": 100 * 3e3,
           "exome (~40 Mb of exons)": 40e6,
           "genome (all but the hardest repeats)": 0.97 * genome}
for assay, n in targets.items():
    print(f"{assay:40s} {100 * n / genome:9.3f}% of the genome")
```

An array and a panel each read well under a tenth of a percent of the genome. The difference
between them lies in what they read: an array samples single positions spread across the whole
genome, while a panel reads every nucleotide of a few chosen genes.

## Four assays compared

| | Array | Panel | Exome | Genome |
|---|---|---|---|---|
| What is read | chosen sites | chosen genes | coding exons | everything |
| Variants found | known SNVs | SNVs, indels in target genes | coding SNVs, indels | all types, including structural |
| Typical depth | — | 500× or more | ~100× | 30× |
| Cost per sample (research) | ~$50–150 | ~$100–300 | ~$200–300 | ~$300–500 |
| Data per sample | ~10 MB | <1 GB | ~10 GB | ~100 GB |
| Typical use | ancestry, GWAS | one suspected disease | Mendelian diagnosis | biobanks, rare disease |

Costs are approximate 2026 research prices per sample, combining core-facility array prices with
sequencing and library preparation costs. Clinical tests cost several times more, because
interpretation, confirmation and reporting are the expensive part of a clinical test.

## Genotyping arrays: known positions only

An array is a glass slide carrying short DNA probes for a fixed list of variants. A person's DNA
hybridizes to the probes, and the signal reports which allele is present at each site. The list is
designed in advance: mostly common single-nucleotide variants spread across the genome, often with
added content for clinical and pharmacogenomic variants. An array therefore answers one question,
which alleles a person carries at the listed sites, at very low cost per person. It cannot find
anything that is not on the list, so rare and new variants are missed.

Low cost per person is why arrays power the largest studies. UK Biobank genotyped about 500,000
participants on arrays {cite}`bycroft2018ukbiobank`, and direct-to-consumer ancestry companies use
arrays for the same reason. `rs7903146`, the type 2 diabetes variant in *TCF7L2* introduced in
{doc}`../human-genome/one-variant`, is typed directly on standard genome-wide arrays. Arrays are the
data behind genetic ancestry inference and genome-wide association studies, both described later in
this book.

## Gene panels: one disease at a time

A gene panel sequences only the genes known to cause one suspected disease. Panels exist for almost
every group of hereditary disease: hereditary cancer (*BRCA1*, *BRCA2* and the Lynch syndrome
genes), cardiomyopathy (*MYH7*, *MYBPC3*), hearing loss (*GJB2* and others) and epilepsy (*SCN1A*
and others). The design is the same in each case. The clinical question names a disease, the panel
targets the genes known to cause it, and the small target allows very deep coverage, so variants
present in only some cells can still be called {cite}`rehm2013disease`.

The limit is the flip side of the design. A panel cannot find a cause in a gene that is not on it,
and it says nothing about the rest of the genome. Gene lists also change as new disease genes are
discovered, so a negative panel result from several years ago may not be negative today.

## Exome or genome?

The exome is the protein-coding part of the genome. It is about 1–2% of the sequence, but most
known variants that cause Mendelian disease lie within it. In 2009 exome sequencing found the cause
of a rare disease in a patient for the first time {cite}`choi2009genetic`. Exome
sequencing uses probes to capture coding regions before sequencing. Capture adds cost and makes
coverage uneven: some exons, especially GC-rich ones, are captured poorly.

A genome skips the capture step. Its coverage is more even, and it detects noncoding variants,
structural variants and copy-number changes that an exome misses or calls poorly. Genome sequencing
detects even coding variants more completely than exome sequencing does
{cite}`belkadi2015whole`.

As sequencing costs have fallen, practice has moved toward genomes. UK Biobank shows the progression
on the same people: arrays for about 500,000 participants {cite}`bycroft2018ukbiobank`, then
exomes for 454,787 {cite}`backman2021exome`, then genomes for 490,640 {cite}`ukb2025wgs`. The All of
Us Research Program generated both arrays and short-read genomes for its participants from the start
{cite}`allofus2024genomic`.

```{admonition} The question decides the assay
:class: note
A study of genetic ancestry in 10,000 people needs common variants measured cheaply in many people:
an array. A patient with suspected cardiomyopathy needs every nucleotide of the known cardiomyopathy
genes read deeply: a panel. A child with an undiagnosed disorder may need an exome or a genome,
because the cause could be in any gene.
```

Arrays measure what is already known in many people, and genomes measure nearly everything in fewer
people.

## Self-check

Pick an answer to see whether it is right and why. You can change your answer as often as you like.

```{code-cell} ipython3
:tags: [remove-input]
import sys; sys.path.insert(0, "..")
from gab_quiz import quiz
quiz("quizzes/assays-in-practice.json")
```
