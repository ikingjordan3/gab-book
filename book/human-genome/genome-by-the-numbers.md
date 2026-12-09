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

# Human genome by the numbers

```{admonition} Module at a glance
**Lecture:** Human reference genome &nbsp;·&nbsp; **Prerequisite:** {doc}`computing-the-human-genome`

**After this module you should be able to:** (1) describe the size and organization of the nuclear
and mitochondrial genomes, and (2) understand how and why this information has changed over time.
```

The first draft of the human genome was announced in 2000, and published in 2001, with numerous
refinements to the sequence over the last 25 years. While the assertions about the size and organization of the human genome
sequence made here are largely accurate, they should still be considered as approximate and subject
to change. In support of this idea, we point to specific sources for the numbers and percentages
cited here, indicating how they may have changed over time and could change again in the future.

## The human karyotype

```{figure} images/karyotype.png
:alt: Human karyotype: 22 numbered pairs of autosomes arranged in rows, with the sex chromosomes shown as X and Y or as X and X.
:width: 680px

The human karyotype: 22 pairs of autosomes, plus a pair of sex chromosomes.
```

Every nucleated human cell holds about **2 m** of DNA inside a nucleus that is ~5–10 µm in diameter.
This DNA is tightly packaged as chromatin into the **23 pairs** of chromosomes shown above, with 22
pairs of autosomes plus the sex chromosome pairs, XX or XY.

The figure of 2 m is for the diploid genome, and it can be checked using the python code below:

```{code-cell} ipython3
rise_per_bp_nm = 0.34          # the rise along the helix axis per base pair
diploid_bp = 6.4e9
print(f"{diploid_bp * rise_per_bp_nm * 1e-9:.2f} m of DNA per diploid cell")
print(f"{3.1e9 * rise_per_bp_nm * 1e-9:.2f} m for a single copy")
```

As shown by the code, the 2 m figure checks out for a diploid human genome, with a haploid genome
measuring just over 1 m.

```{admonition} Two things this picture gets wrong
:class: warning
The karyotype above is drawn with the sex chromosome pairs shown twice; in reality, any one cell
carries only one pair of sex chromosomes, XY or XX, along with 22 pairs of autosomes. Moreover, human
chromosomes look like this only during the metaphase stage of mitosis. For the rest of the cell
cycle, they are present in decondensed chromatin, which corresponds to the state that every assay in
this course actually samples.
```

## The nuclear genome

| Quantity | Value | Source |
|---|---|---|
| Chromosomes | 23 pairs (46) | — |
| Haploid length | ~3.1 billion bp | `GRCh38`; `T2T-CHM13` is 3.055 Gbp |
| Protein-coding genes | ~19,500 | GENCODE 50 |
| Repetitive sequence | ≥50% | A lower bound estimate (see below) |

The number of protein-coding genes is the estimate that changed the most with the sequencing of
the human genome. Estimates of
the human gene number before the genome was sequenced were as high as 100,000. The 2001 draft
sequence cut that number by more than half to an estimated 30,000–40,000 genes
{cite}`ihgsc2001initial`, and the current best
estimate is just under 20,000 protein-coding genes. Each of these revisions in the number of human
protein-coding genes has been a result of better evidence, and the direction of change has been
consistently downward {cite}`harrow2012gencode,frankish2019gencode,mudge2025gencode`. There are also an estimated ~43,500 non-protein-coding genes, including small
non-coding RNA genes such as miRNAs, snRNAs, rRNAs, and tRNAs, along with numerous long non-coding
RNAs {cite}`mudge2025gencode`. The number of non-protein-coding genes, which are even more difficult
to unambiguously characterize, is likely to be far more uncertain than the number of protein-coding
genes.

```{figure} images/genome_composition.png
:alt: Composition of the human genome by category, showing exons as about one per cent, introns around a third, and intergenic sequence the majority.
:width: 560px

What the genome is made of. Protein-coding exons are about 1%.
```

The often-cited figure of 50% repeats shown above should be treated with caution, as it is likely a
lower bound for the amount of repetitive DNA in the human genome. This estimate comes from the kinds
of annotations produced by the program RepeatMasker, which compares human genome sequence to a
library of known repeat consensus sequences {cite}`repeatmasker`. Moreover, earlier genome sequencing
efforts based on short sequence reads were hampered by difficult to characterize repetitive
sequences. More recent analysis of the gapless T2T assembly, which includes the satellite arrays and
other repeats that earlier assemblies did not capture, puts this figure closer to two-thirds repeats.

## The mitochondrial genome

```{figure} images/mito_map.png
:alt: Circular map of the human mitochondrial genome showing protein-coding genes, ribosomal RNAs and transfer RNAs around the circle.
:width: 440px

The mitochondrial genome: 16,569 bp, circular, densely packed.
```

| Quantity | Value |
|---|---|
| Length | 16,569 bp, circular |
| Protein-coding genes | 13 |
| rRNA genes | 2 |
| tRNA genes | 22 |
| Copies per cell | hundreds to thousands |

There are three features that distinguish the mitochondrial genome from the nuclear genome, all of
which will become relevant for the analyses described later in this book. It is **maternally
inherited**, so it does not recombine and traces a single maternal lineage over time. It is present
in **many copies per cell**, so a mutation can be present in some copies and not others; this is
known as *heteroplasmy*, and it has no nuclear equivalent. Finally, the mitochondrial genome is
**densely packed**; almost every base is gene coding, with essentially no introns.

Its small size is also worth noting. At 16.6 kb it is about the size of a single average human gene.
The presence of a small circular genome in the mitochondria was a major piece of evidence that led
Lynn Margulis to propose the endosymbiotic theory for the origin of eukaryotes
{cite}`sagan1967origin`.

## Genomic consortia

For years, biological research was conducted by small research groups working on narrowly defined
problems. Watson and Crick elucidated the structure of DNA working as a two-person team, albeit with
a major assist from Franklin, Gosling, and Wilkins; Sanger sequencing was developed by Frederick
Sanger and a select group of colleagues {cite}`sanger1977dna`, and Kary Mullis conceived of PCR
working with a small oligonucleotide synthesis team {cite}`mullis1987specific`. All of that changed with the Human Genome Project, which ushered in
the age of global research consortia. The Human Genome Project was so ambitious in its scope that it
required the collaboration of thousands of researchers from around the world. The project
industrialized data production, which in turn led to an increasing demand for computational
knowledge and skills needed to analyze the massive data sets that were being produced daily. This
led to the formation of genomic consortia dedicated to the sequencing and analysis of the human
genome along with the genomes of key model organisms. These genomic consortia have been, and remain,
a critical part of the biological research ecosystem.

The table below lists the consortia whose work the rest of this book relies on, along with two data
resources, NCBI and the UCSC Genome Browser, that are not consortia themselves but host and serve
the data that the consortia produce.

| Consortium or resource | Formed | Role in the material covered in this chapter |
|---|---|---|
| National Center for Biotechnology Information (NCBI) | 1988 | Hosts and distributes the reference assembly, and issues the `GRCh` build names and the dbSNP identifiers used to report variants |
| International Human Genome Sequencing Consortium (IHGSC) | 1990 | The public Human Genome Project effort; produced the 2001 draft assembly and the 2004 finished euchromatic sequence |
| UCSC Genome Browser | 2000 | Assembled the IHGSC data into the first public draft, and issues the `hg` build names; its browser displays the gene models and annotation tracks described here |
| Encyclopedia of DNA Elements (ENCODE) | 2003 | Catalogues functional elements, including the promoters, enhancers and pervasive transcription that make transcribed sequence far exceed coding sequence |
| GENCODE | 2003 | Produces the reference gene annotation; the source of the protein-coding and non-coding gene counts in this module |
| Genome Reference Consortium (GRC) | 2007 | Maintains the human reference assembly, issuing the builds and patches that define genome coordinates |
| Telomere-to-Telomere (T2T) Consortium | 2019 | Produced `T2T-CHM13`, the first gapless assembly, adding the centromeric and repetitive sequence missing from earlier builds |
| Human Pangenome Reference Consortium (HPRC) | 2019 | Builds a graph-based pangenome reference from many ancestrally diverse assemblies, in place of a single linear reference |

## Self-check

Pick an answer to see whether it is right and why. You can change your answer as often as you like.

```{code-cell} ipython3
:tags: [remove-input]
import sys; sys.path.insert(0, "..")
from gab_quiz import quiz
quiz("quizzes/genome-by-the-numbers.json")
```
