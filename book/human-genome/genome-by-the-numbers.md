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

**After this module you should be able to:** state the size and organization of the nuclear and
mitochondrial genomes, and say where each number comes from and when it was measured.
```

Every number in this module has a source and a date. That sounds pedantic until the first time a
student quotes a gene count from a textbook written in 2005 and is wrong by thousands.

## The karyotype

```{figure} images/karyotype.png
:alt: Human karyotype: 22 numbered pairs of autosomes arranged in rows, with the sex chromosomes shown as X and Y or as X and X.
:width: 680px

The human karyotype: 22 pairs of autosomes, plus a pair of sex chromosomes.
```

Every nucleated cell holds about **2 m** of DNA inside a nucleus roughly **6 µm** across — packaged as
chromatin into **23 pairs** of chromosomes: 22 pairs of autosomes plus the sex chromosomes, XX or XY.

The 2 m figure is for the diploid cell, and it is worth checking rather than believing:

```{code-cell} ipython3
rise_per_bp_nm = 0.34          # the rise along the helix axis per base pair
diploid_bp = 6.4e9
print(f"{diploid_bp * rise_per_bp_nm * 1e-9:.2f} m of DNA per diploid cell")
print(f"{3.1e9 * rise_per_bp_nm * 1e-9:.2f} m for a single copy")
```

So "about 2 m" is the diploid figure; one copy of the genome is a little over a metre. The nucleus is
5–10 µm across, a ratio of around 10⁵.

```{admonition} Two things the picture gets wrong
:class: warning
A karyotype is drawn with the sex chromosomes twice because any one cell carries **one** pair, XY or
XX — 22 pairs of autosomes plus one pair of sex chromosomes is the 23. And chromosomes look like this
only during mitosis. For the rest of the cell cycle they are decondensed chromatin, which is the state
every assay in this course actually samples.
```

## The nuclear genome

| Quantity | Value | Source |
|---|---|---|
| Chromosomes | 23 pairs (46) | — |
| Haploid length | ~3.1 billion bp | GRCh38; T2T-CHM13 is 3.055 Gbp with no gaps |
| Protein-coding genes | ~20,000 | GENCODE, and still slowly falling |
| Repetitive sequence | ≥50% | A floor, not a fact — see below |

The gene count is the number that has moved most. Estimates before the genome was sequenced ran to
100,000; the 2001 draft cut that to 30,000–40,000; the current figure is just under 20,000. Each
revision came from better evidence, and the direction has been consistently downward.

```{figure} images/genome_composition.png
:alt: Composition of the human genome by category, showing exons as about one per cent, introns around a third, and intergenic sequence the majority.
:width: 560px

What the genome is made of. Protein-coding exons are about 1%.
```

The repeat figure deserves its caveat. The familiar "about half" comes from annotation of the kind
RepeatMasker produces. Analyses of the gapless T2T assembly, which finally includes the satellite
arrays that earlier assemblies could not represent, put the figure closer to two-thirds. If a student
has read the T2T paper and challenges the 50%, they are right to.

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

Three features make it behave unlike the nuclear genome, and all three matter later in the course. It
is **maternally inherited**, so it does not recombine and traces a single lineage. It is present in
**many copies per cell**, so a mutation can be present in some copies and not others —
*heteroplasmy*, which has no nuclear equivalent. And it is **densely packed**: almost every base is
coding, with essentially no introns.

Its size is also a useful calibration. At 16.6 kb it is about the size of a single average human gene,
and it sits between a gene and a chromosome on any scale you draw.

## Self-check

Pick an answer to see whether it is right and why. You can change your answer as often as you like.

```{code-cell} ipython3
:tags: [remove-input]
import sys; sys.path.insert(0, "..")
from gab_quiz import quiz
quiz("quizzes/genome-by-the-numbers.json")
```
