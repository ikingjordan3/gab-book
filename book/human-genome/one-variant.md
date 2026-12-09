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

# One variant, four representations

```{admonition} Module at a glance
**Lecture:** Human reference genome &nbsp;·&nbsp; **Prerequisite:** {doc}`building-the-reference`

**After this module you should be able to:** (1) understand different genome coordinate conventions,
and (2) convert variant coordinates between reference genome builds.
```

By now it should be clear that the human reference genome is a coordinate system. It is critically
important to be aware that coordinates for the same variant, or the same sequence range, can change
according to (1) the bioinformatics file format specification or (2) the version of the reference
genome. These differences are one of the most common sources of error in bioinformatics analysis of
the human genome. Fortunately, errors of this kind can be easily avoided or corrected if you are
aware of why and how they occur.

## Two conventions: 0-based and 1-based

```{figure} images/coordinates_0_1.png
:alt: A short sequence with two rulers: a 1-based ruler numbering the bases themselves, and a 0-based ruler numbering the gaps between bases.
:width: 720px

Two ways to number a sequence. One counts bases; the other counts the gaps between them.
```

**1-based, fully closed.** The first nucleotide corresponds to position 1 in this coordinate system. A
sequence range `[start, end]` includes the positions at both end points. This coordinate system is
used by genome browsers, like the [UCSC Genome Browser](https://genome.ucsc.edu/), along with the
GFF3, SAM, and VCF file formats {cite}`danecek2011variant,vcfspec,gff3spec`.

**0-based, half-open.** The positions in this coordinate system start at 0 and correspond to gaps
between nucleotides. A sequence range `[start, end)` includes the start and excludes the end. This
coordinate system is used by the BED format {cite}`bedspec`, inside binary BAM files, and with most
programming languages.

Converting between 1-based and 0-based coordinate systems is straightforward:

$$
\text{1-based start} = \text{0-based start} + 1, \qquad \text{end is unchanged}
$$

This python code performs a 0-based BED to 1-based GFF3 conversion for a single reference genome
position:

```{code-cell} ipython3
def bed_to_gff(start0, end0):
    """BED (0-based, half-open) -> GFF3/VCF (1-based, closed)."""
    return start0 + 1, end0

def interval_length(start0, end0):
    return end0 - start0          # trivial in 0-based; end - start + 1 in 1-based

print("BED  chr1 999 1000 ->", "chr1", *bed_to_gff(999, 1000), "in GFF3")
print("length:", interval_length(999, 1000), "bp")
```

A single nucleotide position 1000 is written as `999 1000` in BED. This may seem unwieldy, but the
half-open convention makes calculating the length of a segment a simple subtraction – `end - start`
– and it helps ensure that annotations for adjacent segments do not overlap or leave a gap.

```{admonition} Warning about 1 bp shifts
:class: warning
A single nucleotide shift caused by changing between conventions can have drastic consequences for
your analysis; it can change the reading frame of a protein-coding sequence or move a splice-site
variant out of the splice site. Bioinformatics tools handle this correctly, whereas bespoke
scripts frequently do not.
```

## The same interval, two file formats

```{figure} images/bed_gff_records.png
:alt: Three mitochondrial genes written twice - as BED records with 0-based starts and no header line, and as GFF3 records with 1-based starts under a gff-version 3 line.
:width: 820px

The same three genes in BED and in GFF3. The starts differ by one; the ends do not.
```

BED and GFF3 are both tab-delimited text formats used to store genome annotations – they provide the
coordinates for and describe genomic features, like exons, introns, and regulatory regions, along the
genome reference sequence. BED files have no header {cite}`niu2022assessing`, whereas GFF3 requires
the version to be specified on its first line {cite}`eilbeck2005sequence,saha2022recommendations`.
BED files require the first 3 fields, specifying the feature genomic location, with up to nine more
optional columns to hold annotations. GFF3 files must contain 9 tab-delimited columns, with the
feature location (1, 4, 5) and type (3) fields required. Missing information can be represented with
a `.` in the other fields.

## One variant, different coordinates

`rs7903146` is the rsID from [dbSNP](https://www.ncbi.nlm.nih.gov/snp/rs7903146) for the variant at
position 112998590 in chromosome 10. The alternate T allele at this position is one of the strongest
known common genetic risk factors for type 2 diabetes. This variant will be covered again in the
complex traits and GWAS chapter. It is used here to demonstrate how its coordinate changes across
builds and how it is represented differently in 1-based and 0-based file formats.

```{figure} images/liftover_tcf7l2.png
:alt: The same variant shown on two genome builds, with the GRCh37 and GRCh38 coordinates and the 1.76 megabase difference between them marked.
:width: 720px

One variant, two builds. Same base, different address.
```

| Representation | Written as |
|---|---|
| rsID | `rs7903146` |
| `GRCh37` | `chr10:114,758,349` |
| `GRCh38` | `chr10:112,998,590` |
| VCF (`GRCh38`, 1-based) | `chr10  112998590  rs7903146  C  T` |
| BED (`GRCh38`, 0-based) | `chr10  112998589  112998590` |

This python code calculates the magnitude of the difference in positions for this variant between the
`GRCh37` and `GRCh38` reference genome builds.

```{code-cell} ipython3
grch37, grch38 = 114_758_349, 112_998_590
print(f"difference between builds: {grch37 - grch38:,} bp")
```

The coordinates differ by 1.76 Mb between builds. The same variant in the same gene has two very
different coordinates for the two reference genome builds. This example underscores the importance
of knowing which genome build you are working with – a coordinate without a build is meaningless.

## How this causes problems

A vexing property of a coordinate-to-build mismatch is that it can still be a valid coordinate. It
may well point to a position in a (mismatched) reference genome build, and therefore no error will
occur if the wrong build is used as part of an analysis pipeline. `chr10:114,758,349` exists in
`GRCh38`; it simply points at an unrelated base 1.76 Mb away from the actual variant you are
interested in. A pipeline that mixes coordinates from different builds will produce erroneous
results with no error warning.

Fortunately, there is a simple set of steps that can eliminate this far too common problem:

1. **Record the build number** every time a coordinate is used or reported. Do this for code
   documentation, file headers, methods descriptions, table columns, and figure legends.
2. **Lift over carefully.** The **liftover** utility is used to convert coordinates between builds.
   This must be run carefully, since some regions from the starting build have no equivalent in the
   target build, and variants in these regions will be dropped.
3. **Never mix builds in one analysis.** This is, by far, the most common problem that occurs. Check
   the builds carefully for any summary statistics, reference panels, and your own variant files that
   will be combined in a single analysis.

The rsIDs used by dbSNP, and commonly reported in the scientific literature, have advantages and
disadvantages when it comes to changes in genomic coordinates between builds. On the one hand,
`rs7903146` identifies the variant itself rather than its genomic position in a given build, so it
points to the same information across builds. For this reason, rsIDs are useful when reporting variants in scientific
publications. On the other hand, rsIDs do not work well for computation for several reasons:

- **Instability.** The information contained in rsIDs can change as reference assemblies and variant
  calling improves.
- **Lack of allele specificity.** rsIDs are variant identifiers and are thus linked to a variable
  genomic position rather than a specific allele change at that position. This will be problematic
  for tri-allelic variants or for cases when datasets have flipped strands.
- **Missingness.** rsIDs only exist for variants that have previously been reported. Novel variants
  cannot be represented in this way.
- **No positional sorting.** Many bioinformatics applications rely on sorting by chromosomal position,
  and rsIDs contain no positional information.

For bioinformatics analysis, it is best to use variant identifiers that specify both the chromosomal
position and the alleles at that position – using the format `chr:pos:ref:alt` or `chr-pos-ref-alt`.
For example, the conventions `10:112998590:C:T` or `10-112998590-C-T` could both be used to
unambiguously annotate the position, reference allele, and one alternate allele for `rs7903146`.
This convention also allows for unambiguous representation of multi-allelic variants as well as
insertions and deletions (indels).

## Self-check

Pick an answer to see whether it is right and why. You can change your answer as often as you like.

```{code-cell} ipython3
:tags: [remove-input]
import sys; sys.path.insert(0, "..")
from gab_quiz import quiz
quiz("quizzes/one-variant.json")
```
