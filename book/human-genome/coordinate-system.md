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

# The reference as a coordinate system

```{admonition} Module at a glance
**Lecture:** Human reference genome &nbsp;·&nbsp; **Prerequisite:** {doc}`scale-and-organization`

**After this module you should be able to:** (1) define the reference genome and how it is used for
variant calling, and (2) describe the reference genome coordinate system.
```

## The reference genome defined

A reference genome is a representative sequence assembly for a species that is used as a baseline for
the characterization of genetic variation. Genetic variants are called by comparison of sequence reads
with the reference genome.

**It is a mosaic.** The reference is a mosaic made up of contributions from multiple individuals. The
version of the human reference genome currently in use (`GRCh38`) contains sequences from more than 60
donors, with a single donor (RP11) contributing ~70%
{cite}`schneider2017evaluation,smart2024untold`.

**It is haploid.** Humans are diploid, with two copies of every nuclear chromosome, but the reference
genome consists of a single haploid sequence for each chromosome.

**It is a coordinate system.** The use of a single haploid sequence as a reference means that each
position in the genome has a specific coordinate expressed as chromosome and position, e.g.
`chr10:112998590`.

The reference genome is often referred to as a consensus sequence and considered to be a 'typical'
sequence for any species. Both of these formulations, while reasonable in the colloquial sense, are
misleading in important ways.

The human reference genome was assembled from multiple donors, but any given stretch of DNA in the
reference contains sequence from a single donor. It is not a population-wide consensus chosen by
comparing sequences between individuals and choosing the most common allele – A, T, C, or G – at
every position. Since the reference genome includes actual donor haplotypes, positions in the
reference may include rare alleles. Thus, the reference genome, while intended to be representative,
is not accurately considered as a typical or average genome sequence of the species. It should be
noted, however, that some rare, or clinically pathogenic, alleles present in early reference
assemblies were corrected in subsequent versions (see {doc}`building-the-reference`).

```{admonition} A note of caution about the term variant
:class: warning
"Variant" simply means different from the reference genome. Since the reference is not a consensus
sequence or a typical genome, variant does not mean abnormal, rare, or deleterious.
```

## One strand, one allele

{doc}`DNA structure and representation <dna-structure-and-representation>` established how the base
pairing rules – A:T and G:C – make a single strand sufficient for representing a DNA sequence with no
loss of information. Considering those rules together with the fact that the reference is haploid,
the human genome reference sequence can be written and stored as a single DNA strand, oriented in the
5′ to 3′ direction, with one allele per position.

```{figure} images/one_strand.png
:alt: A short double-stranded sequence with the plus strand coloured and labelled as stored, and the minus strand greyed out and labelled as implied and never written down.
:width: 660px

The plus strand is stored, written 5′ → 3′. The minus strand is implied by it.
```

## Variant calling with the reference genome

```{figure} images/reads_vs_reference.png
:alt: Short reads stacked against a reference sequence. Every read covering one column carries a T where the reference carries a G, with a legend marking G as the reference allele and T as the alternate allele.
:width: 780px

Resequencing: map reads to the reference, then report positions and alleles that differ.
```

The reference genome allows for the unambiguous characterization and annotation of inter-individual
genetic variation. Variants are called by sequencing DNA from individual donors, mapping the resulting
sequence reads to the reference genome, and identifying positions where mapped reads differ from the
reference. The process of sequencing followed by reference genome-enabled variant calling is referred
to as "resequencing".

With respect to the reference genome sequence, variants are positions in the genome that show
differences among individuals, and alleles are the specific nucleotide differences observed at those
positions. Accordingly, any given genetic variant has: (1) a **position** in the reference genome,
(2) a **reference allele**, which is the base at that position in the reference, and (3) one or more
**alternate alleles**, which are all the different bases at that position.

## The genome is a coordinate system

```{figure} images/address_zoom.png
:alt: Three linked panels: a chromosome 10 ideogram with band q25.2 marked, a two-megabase window along the chromosome, and a short stretch of sequence with one base highlighted, labelled chr10:112,998,590.
:width: 820px

Every base has an address: a chromosome and a position along it.
```

The figure above shows an ideogram for chromosome 10, indicating the two chromosome arms and
alternating cytogenetic bands. These cytogenetic bands – distinct light- or dark-staining regions in
condensed chromosomes that are visible under a microscope – were used in the pre-sequencing era to
annotate the locations of genes and variants. The location `10q25.2` corresponds to chromosome 10,
long arm (q), region 2, band 5, sub-band 2.

Genetic variants can be located and annotated along the reference genome with far greater specificity,
but clinical genetics reports still use cytogenetic bands to indicate the locations of disease-causing
variants, particularly for large deletions and duplications.

`chromosome : position` — given the reference genome sequence coordinate system, variants can now be
annotated even more precisely. For example, the reference allele at position 112998590 of chromosome
10 is C, and the alternate allele is T. This variant can be unambiguously annotated as:
`10-112998590-C-T` (`GRCh38`), where `GRCh38` refers to the specific reference genome build. The next
module on {doc}`building the reference <building-the-reference>` goes into detail on different reference genome builds.

## Refining the reference genome sequence

The Genome Reference Consortium (GRC) is an international team of researchers who are charged with
maintaining, updating, and improving reference genome assemblies for the human genome and for the
genomes of key model organisms {cite}`church2011modernizing,church2015extending`. The GRC releases
updates to reference assemblies as builds (major changes) and patches (minor changes). Builds are
full-scale releases of new assemblies, and patches are relatively minor additions that improve
specific regions of the assembly. Patches are used to correct sequence errors, misassemblies, and
gaps in the primary build. An important distinction with practical implications: each new build
entails a distinct coordinate system, whereas patches refine builds without changing genome
coordinates.

The GRC also refines assemblies by providing alternate haplotype sequences (alt contigs) for highly
variable regions that cannot be accurately represented by a single reference sequence. Hypervariable
regions that have alt contigs in the human reference assembly include the major histocompatibility
complex (MHC) along with loci that contain drug-metabolizing genes {cite}`schneider2017evaluation`.

| | Build (assembly release) | Patch (update release) |
|---|---|---|
| Naming | `GRCh37` → `GRCh38` | `GRCh38` → `GRCh38.p14` |
| Chromosome coordinates | Change between builds | No change between patches |
| Updates | Integrated into the primary assembly | Added as separate sequences (contigs) |
| Compatibility | Requires liftover to harmonize coordinates between builds | Fully coordinate-compatible with parent build |

The differences in genome coordinates between builds are a major source of error in bioinformatic
analysis of the human genome. Because the same variant will have different coordinates across
different builds, knowing which build you are working with and harmonizing coordinates between builds
as needed are essential bioinformatics skills.
The {doc}`One variant, four representations <one-variant>` module will cover this issue in greater
detail.

## Self-check

Pick an answer to see whether it is right and why. You can change your answer as often as you like.

```{code-cell} ipython3
:tags: [remove-input]
import sys; sys.path.insert(0, "..")
from gab_quiz import quiz
quiz("quizzes/coordinate-system.json")
```
