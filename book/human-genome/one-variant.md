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

**After this module you should be able to:** write one variant's position across two builds and two
coordinate conventions, and convert between them.
```

Everything so far has treated a position as a simple thing. It is not. The same base can be written
four different ways, all of them correct, and the differences are large enough to change which gene
you think you are looking at.

## Two conventions: 0-based and 1-based

```{figure} images/coordinates_0_1.png
:alt: A short sequence with two rulers: a 1-based ruler numbering the bases themselves, and a 0-based ruler numbering the gaps between bases.
:width: 720px

Two ways to number a sequence. One counts bases; the other counts the gaps between them.
```

**1-based, fully closed.** The first base is position 1. An interval `[start, end]` includes both
endpoints. VCF, GFF3, SAM and the genome browsers use this.

**0-based, half-open.** Positions number the gaps between bases, starting at 0. An interval
`[start, end)` includes the start and excludes the end. BED, BAM internals and most programming
languages use this.

The conversion rule is short, and the asymmetry is the part people get wrong:

$$
\text{1-based start} = \text{0-based start} + 1, \qquad \text{end is unchanged}
$$

```{code-cell} ipython3
def bed_to_gff(start0, end0):
    """BED (0-based, half-open) -> GFF3/VCF (1-based, closed)."""
    return start0 + 1, end0

def interval_length(start0, end0):
    return end0 - start0          # trivial in 0-based; end - start + 1 in 1-based

print("BED  chr1 999 1000 ->", "chr1", *bed_to_gff(999, 1000), "in GFF3")
print("length:", interval_length(999, 1000), "bp")
```

A single base at 1-based position 1,000 is written `999 1000` in BED. The half-open convention is not
perversity: it makes lengths subtract cleanly, and adjacent intervals meet without overlapping or
leaving a gap.

```{admonition} The off-by-one that actually bites
:class: warning
A one-base shift usually does not move you out of a gene, but it does move you into a different codon,
and it moves a splice-site variant off the splice site. Tools handle this correctly; hand-written
scripts frequently do not.
```

## The same interval, two file formats

```{figure} images/bed_gff_records.png
:alt: Three mitochondrial genes written twice - as BED records with 0-based starts and no header line, and as GFF3 records with 1-based starts under a gff-version 3 line.
:width: 820px

The same three genes in BED and in GFF3. The starts differ by one; the ends do not.
```

The two formats differ in more than coordinates, in a way that matters for parsing:

- **GFF3 requires a version line** as its first line: `##gff-version 3`.
- **BED has no header at all** — only optional `track` and `browser` lines that a genome browser reads
  and a parser should ignore.

So a parser that skips comment lines is mandatory for GFF and harmless for BED, which is why the lab
writes one that handles both.

BED is the instructive case. It was used for two decades with no formal specification, only the UCSC
browser's description of it. When a formal specification was finally written and tools were tested
against it, they disagreed with each other. That is this module's problem in miniature: a format
everyone believes they understand, whose ambiguities are invisible until someone writes the rules
down.

## One variant: rs7903146

`rs7903146`, in an intron of *TCF7L2*, is the strongest common genetic risk factor for type 2 diabetes
known. It will reappear when we come to complex traits and GWAS. Here it serves as a worked example.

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

```{code-cell} ipython3
grch37, grch38 = 114_758_349, 112_998_590
print(f"difference between builds: {grch37 - grch38:,} bp")
```

A 1.76 Mb shift. The same base, the same molecule, two addresses — and both are correct, because a
coordinate is meaningless without the build it refers to.

## Why this causes problems

The dangerous property of a wrong-build coordinate is that **it is still a valid coordinate**. Nothing
errors. `chr10:114,758,349` exists in `GRCh38`; it simply points at an unrelated base 1.76 Mb away. A
pipeline that mixes builds produces plausible output that is silently wrong, and there is no warning.

Three rules follow, and they are worth more than any fact in this chapter:

1. **Record the build with every coordinate.** In file headers, in column names, in figure captions.
2. **Lift over deliberately.** Converting between builds is a real operation with real failure modes;
   some regions have no equivalent in the target build and are dropped. Check what was lost.
3. **Never mix builds in one analysis.** Summary statistics from one study, a reference panel from
   another, and your own calls from a third is the most common way this goes wrong.

The rsID is the exception that proves the rule. `rs7903146` identifies the variant itself rather than
its address, so it survives build changes — which is why rsIDs are the right currency for talking
about variants across papers, and the wrong currency for computing with them.

## Self-check

Pick an answer to see whether it is right and why. You can change your answer as often as you like.

```{code-cell} ipython3
:tags: [remove-input]
import sys; sys.path.insert(0, "..")
from gab_quiz import quiz
quiz("quizzes/one-variant.json")
```
