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

# Amount of information in the genome

```{admonition} Module at a glance
**Lecture:** Computing the human genome &nbsp;·&nbsp; **Prerequisite:**
{doc}`dna-structure-and-representation`

**After this module you should be able to:** (1) compute the information content of a human genome in
bits and bytes, and (2) explain why the files you actually work with are larger than the DNA
information they store.
```

Given that the genome is a digital code, the amount of information stored in any DNA sequence can be
calculated with precision. The fundamental unit of information was supplied by Claude Shannon in 1948 {cite}`shannon1948mathematical`:
a single **bit** captures the amount of information in a choice between two equally likely
alternatives.

## The arithmetic

Since the four nucleotides of DNA are each equally likely a priori, the information contained in a
single nucleotide is a choice among four alternatives:

$$
\log_2 4 = 2 \text{ bits per nucleotide}
$$

The haploid human genome sequence contains about 3.1 billion nucleotides. This python code
calculates the amount of information (in bits) represented in a haploid genome sequence and the
amount of storage needed to accommodate it:

```{code-cell} ipython3
bases_haploid = 3.1e9
bits = bases_haploid * 2
print(f"{bits:.3g} bits")
print(f"{bits / 8 / 1e6:.0f} MB (haploid)")
print(f"{2 * bits / 8 / 1e6:.0f} MB (diploid, both copies)")
```

A single haploid human genome contains approximately 775 MB of information, or about 1.5 GB for a
diploid genome. In other words, the complete genetic specification for a human being could be stored
easily on a compact disk, with plenty of room to spare. A standard 128 GB USB flash drive could hold
the raw diploid genomes of approximately 85 individuals.

## Why 2 bits per nucleotide is an upper bound

The calculation used above assumes that every nucleotide is an independent, equally likely choice. In
reality, the human genome is far from random:

- The four nucleotides are not equally frequent. Human DNA is about 59% A+T.
- Nucleotides are not independent of their neighbors. CpG dinucleotides, for instance, are far rarer than
  chance would predict.
- Roughly half the genome is repetitive, and repeats are inherently compressible: a single repeat can
  be stored and counted.

So the **entropy** of the genome — Shannon's measure of the uncertainty per nucleotide — is actually less than
2 bits per position. This allows for the human genome to be substantially compressed. General-purpose
compressors realize ~1.9 bits per nucleotide for the human genome, and there are more specialized genomic
compressors that provide for even greater compression by leveraging repeats and the human genome
reference sequence.

Thus, 775 MB per haploid human genome actually represents an upper bound; the genome sequence
contains at most that much information but in reality far less.

## Genome sequence files are much bigger

Despite the aforementioned information upper bound of 775 MB for a haploid human genome, real-world
genome sequence and variant files are far larger.

```{figure} images/info_vs_file.png
:alt: Log-scale bar chart comparing the information content of one human genome, 775 MB packed two bits per nucleotide, with the file sizes along a sequencing pipeline: plain-text FASTA 3.1 GB, 30x FASTQ 150 GB, 30x BAM 75 GB, gVCF 12 GB and VCF 150 MB.
:width: 720px

The sequence is small. The evidence for the sequence is not.
```

The reason for these size discrepancies is the fact that genome sequencing and analysis do not store
the actual genome sequence, rather they store the **evidence** from which the genome can be inferred, and
that evidence is redundant by design.

- **Coverage.** 30× whole-genome sequencing reads every position in the genome about thirty times
  over.
- **Quality scores.** Each nucleotide in a sequence read carries a confidence value, which takes up
  roughly as much information as the nucleotide itself.
- **Read names and metadata.** Depending on the file format, there may also be sequence identifiers,
  flags, mapping positions, and alignment strings.
- **Read errors.** Sequencing noise does not compress, since it is largely random.

The table below shows the file formats used in a typical next-generation DNA sequence analysis. These
file formats will be described in greater detail when they are presented in subsequent chapters. Since
the pipeline reduces the amount of information that is stored in each step, the files get
progressively smaller.

| File | What it holds | Rough size, one human sample |
|---|---|---|
| FASTQ | Raw reads and their quality scores | 100–200 GB |
| BAM | The same reads, aligned to a reference | 50–100 GB |
| gVCF | Genotypes at every position, with confidence | 5–20 GB |
| VCF | Only the positions where this sample differs from the reference | 100–200 MB |

The VCF file is worth noting here. Given a reference genome sequence, with a single reference allele
specified at each position in the genome, describing a single sample only requires storing the
difference from the reference, i.e., the alternate alleles. This reduces to ~4–5 million variants
and a file size of a couple hundred megabytes. That level of compression is what makes it practical
to store and share individual genomes. This works well for clinical genetic studies that are focused
on a single proband. However, individual VCF files omit an important piece of information. Since
VCFs only show positions that contain alternate alleles, it is not possible to know if missing
positions are homozygous reference (i.e., two copies of the reference allele) or if they were not
assayed. This becomes a problem when genome sequences from multiple individuals are analyzed. This
is why **gVCF** files are used for population-scale studies; this format contains genotypes for every
position that is assayed, irrespective of whether or not the positions contain an alternate allele.
The best practice for population-scale studies is to generate per-sample gVCFs and then joint
genotype them, rather than trying to merge single-sample VCFs.

The python code below yields the typical number of variants in a human genome sequence along with
the percent of the genome this figure represents.

```{code-cell} ipython3
variants = 4.5e6          # typical number of variants per human genome vs the reference
print(f"{variants/1e6:.1f} million differences, out of {bases_haploid/1e9:.1f} billion positions")
print(f"≈ {100 * variants / bases_haploid:.2f}% of the genome")
```

Two human genomes picked at random will differ at less than one percent of positions, at least for
single nucleotide variants.

Here it must be stressed that most of our DNA, the part that remains unchanged, specifies what it
means to be human, rather than encoding differences between individuals {cite}`crow2002unequal`. Thus, it is not surprising
that any two individual humans are so similar at the DNA level. That conserved genetic program is
essential; it specifies a wide variety of universal human traits: neurological and cognitive
architecture, upper limb and fine motor anatomy, life history and physiology, and deep cellular
machinery, just to name a few. It cannot be overstated how crucial DNA is for specifying who and
what we are.

Nonetheless, this book is not focused on how DNA specifies a human, but rather on how DNA influences
what makes one person different from another. Accordingly, the focus is placed primarily on that
small fraction of DNA that varies among individuals along with the outsized phenotypic implications
of those genetic variants.

## Self-check

Pick an answer to see whether it is right and why. You can change your answer as often as you like.

```{code-cell} ipython3
:tags: [remove-input]
import sys; sys.path.insert(0, "..")
from gab_quiz import quiz
quiz("quizzes/amount-of-information.json")
```
