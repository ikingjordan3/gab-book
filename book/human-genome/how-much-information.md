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

# How much information?

```{admonition} Module at a glance
**Lecture:** Computing the human genome &nbsp;·&nbsp; **Prerequisite:** {doc}`dna-structure-and-representation`

**After this module you should be able to:** compute the information content of a human genome in bits
and bytes, and explain why the files you actually work with are very much larger.
```

If the genome is a digital code, the question "how much information is in it?" has an answer with a
unit. Claude Shannon supplied the unit in 1948: a **bit** is the information in a choice between two
equally likely alternatives.

## The arithmetic

Four bases, each equally likely a priori, is a choice among four:

$$
\log_2 4 = 2 \text{ bits per base}
$$

A haploid human genome is about 3.1 billion bases. So:

```{code-cell} ipython3
bases_haploid = 3.1e9
bits = bases_haploid * 2
print(f"{bits:.3g} bits")
print(f"{bits / 8 / 1e6:.0f} MB (haploid)")
print(f"{2 * bits / 8 / 1e6:.0f} MB (diploid, both copies)")
```

Roughly **775 MB** for one copy of the genome, or about 1.5 GB for the diploid pair you actually
carry. The number is worth holding on to because it is so unimpressive: the complete specification for
building a human being fits comfortably on a single compact disc, with room to spare.

```{admonition} For the students who have never seen one
:class: tip
A CD holds about 700 MB. It is worth asking the room whether anyone can say what one is — the
comparison is now thirty years old, and the blank looks are themselves informative.
```

## Why 2 bits per base is an upper bound

The calculation above assumes every base is an independent, equally likely choice. Real genomes are
nothing like that:

- The four bases are not equally frequent. Human DNA is about 59% A+T.
- Bases are not independent of their neighbours. CpG dinucleotides, for instance, are far rarer than
  chance would predict.
- Roughly half the genome is repetitive, and a repeat is by definition compressible: you can store one
  copy and a count.

So the *entropy* of the genome — Shannon's measure of the actual uncertainty per base — is below
2 bits. General-purpose compressors reach roughly 1.9 bits per base on human sequence, and specialized
genomic compressors do considerably better by exploiting repeats and a reference.

The useful lesson is not the exact figure. It is that 775 MB is a ceiling: the sequence contains *at
most* that much, and quite possibly a good deal less.

## Why your files are so much bigger

A student who has just computed 775 MB and then looks at a real whole-genome sequencing dataset finds
something between 50 and 200 GB, and reasonably wonders where the discrepancy comes from.

```{figure} images/info_vs_file.png
:alt: Bar chart comparing the information content of a genome with the sizes of FASTQ, BAM and VCF files for one sample.
:width: 620px

The sequence is small. The evidence for the sequence is not.
```

The answer is that a sequencing experiment does not store the genome. It stores the **evidence** from
which a genome is inferred, and the evidence is redundant by design:

- **Coverage.** A 30× whole-genome experiment reads every position about thirty times over. That alone
  multiplies the data by thirty before anything else is counted.
- **Quality scores.** Each base in a read carries a confidence value, which costs roughly as much
  space as the base itself.
- **Read names and metadata.** Identifiers, flags, mapping positions, alignment strings.
- **Read errors.** Noise does not compress.

Then the pipeline progressively throws information away, which is why the files get smaller at every
stage:

| File | What it holds | Rough size, one human sample |
|---|---|---|
| FASTQ | Raw reads and their quality scores | 100–200 GB |
| BAM | The same reads, aligned to a reference | 50–100 GB |
| gVCF | Genotypes at every position, with confidence | 5–20 GB |
| VCF | Only the positions where this sample differs from the reference | 100–200 MB |

The last line is the striking one. Once you agree on a reference genome, describing a person takes
only their **differences** from it — a few million variants, a couple of hundred megabytes. That
compression is the single idea that makes population-scale genomics affordable, and it is the reason
the next chapter is about reference genomes.

```{code-cell} ipython3
variants = 4.5e6          # typical number of variants per human genome vs the reference
print(f"{variants/1e6:.1f} million differences, out of {bases_haploid/1e9:.1f} billion positions")
print(f"≈ {100 * variants / bases_haploid:.2f}% of the genome")
```

Two genomes picked at random differ at well under one per cent of positions. Everything in this
course — disease variants, ancestry, drug response — lives inside that fraction.

## Self-check

Pick an answer to see whether it is right and why. You can change your answer as often as you like.

```{code-cell} ipython3
:tags: [remove-input]
import sys; sys.path.insert(0, "..")
from gab_quiz import quiz
quiz("quizzes/how-much-information.json")
```
