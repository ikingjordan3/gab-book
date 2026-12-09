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

# Sequencing chemistry

```{admonition} Module at a glance
**Lecture:** Book only &nbsp;·&nbsp; **Prerequisite:** {doc}`sequencing-technologies`

**After this module you should be able to:** (1) describe in outline how each of the four
technologies reads DNA, and (2) explain how its chemistry sets its read length and error profile.
```

The {doc}`sequencing technologies <sequencing-technologies>` module compared platforms by what they
produce. This module describes, briefly, how each one reads DNA. The detail of each chemistry
matters less for analysis than one consequence of it: each method's chemistry explains its read
length and the kind of errors it makes.

## Sanger: chain termination

```{figure} images/chem_sanger.png
:alt: Left, a template strand with a primer and eight copied fragments of increasing length, each ending in one colored terminator nucleotide. Right, the fragments sorted by length in a capillary and the resulting four-color trace, whose peaks read GATTCGAC.
:width: 100%

Copies stop at random positions, each at a dye-labeled terminator. Sorting the copies by length
reads the sequence one nucleotide at a time.
```

A DNA polymerase copies the template from a primer. The reaction contains a small amount of
**dideoxynucleotides**, which lack the 3′ hydroxyl group needed to add the next nucleotide, so each
copy stops wherever one is incorporated {cite}`sanger1977dna-ch2`. The result is a set of fragments of
every length, each ending in a known nucleotide. In modern instruments each of the four terminators
carries a different fluorescent dye, and the fragments are separated by length in a thin capillary
{cite}`smith1986fluorescence`. Reading the colors in order of arrival gives the sequence.

Separation by length stops resolving single-nucleotide differences at about 800–1,000 nucleotides,
which sets the read length. Each read comes from many identical template molecules, which makes it
very accurate.

## Illumina: sequencing by synthesis

```{figure} images/chem_illumina.png
:alt: Left, a cluster of about a thousand identical DNA copies attached to the flow cell surface. Right, four dark images, one per cycle, in which each cluster shows one of four colors; below, the colors of three clusters read as GATC, TTAG and CAGT.
:width: 100%

Each fragment is copied into a cluster. Every cycle adds one dye-labeled nucleotide to every
cluster, and one image records them all.
```

DNA fragments are attached to a glass flow cell and amplified in place into **clusters**, each
holding about a thousand copies of one fragment. Sequencing then proceeds in cycles. In each cycle,
the polymerase adds one fluorescently labeled nucleotide carrying a **reversible terminator** to
every copy, so each strand grows by exactly one nucleotide. A camera images the whole flow cell,
then the dye and the terminator are removed for the next cycle {cite}`bentley2008accurate`. Each
cluster's sequence of colors is its read, and hundreds of millions of clusters are read at once.

Within a cluster, a few copies fail to extend in each cycle, or extend twice, and gradually fall
out of step with the rest. The signal blurs, quality falls along the read, and reads stop at 100–300
nucleotides. Most errors are substitutions. Both ends of each fragment can be read, which gives
the paired-end reads described later in this chapter.

## PacBio HiFi: circular consensus

```{figure} images/chem_hifi.png
:alt: Left, a DNA insert closed into a loop by hairpin adapters at both ends, with a polymerase reading around it inside a well. Right, six noisy passes over the insert with random errors in different places, and below them a single accurate consensus read labeled HiFi 99.9%.
:width: 100%

A single polymerase reads the same looped molecule many times. Its random errors fall in different
places on each pass, so the consensus is accurate.
```

Hairpin adapters close both ends of a 15–20 kb DNA insert into a loop called a SMRTbell. One
polymerase molecule sits at the bottom of a well tens of nanometers wide and copies the loop. As
each fluorescently labeled nucleotide is incorporated, its color is recorded in real time
{cite}`eid2009realtime`. A single pass has many random errors. Because the template is a loop, the
polymerase reads the same insert, on both strands, again and again. The consensus of these passes
is a **HiFi read**: tens of kilobases long and more than 99% accurate
{cite}`wenger2019accurate`. The timing of each incorporation also reveals chemical modifications
of the DNA, such as methylation, without extra preparation {cite}`pacbio2026sprqnx`.

Read length is set by the insert and the life of the polymerase. HiFi errors are random, so they
average out.

## Oxford Nanopore: current through a pore

```{figure} images/chem_nanopore.png
:alt: Left, a single DNA strand fed by a motor protein through a protein pore in a membrane, with ions flowing through the pore. Right, an electrical current trace that steps between levels as nucleotides pass, with the run TTTT highlighted as one long flat stretch.
:width: 100%

The nucleotides in the pore set the current flowing through it. In a run of identical nucleotides,
the signal barely changes.
```

A voltage drives ions through a protein **nanopore** set in a membrane. A motor protein feeds one
DNA strand through the pore, a nucleotide at a time, and the nucleotides inside the pore partly block
it. The current through the pore depends on which short stretch of nucleotides is inside it
{cite}`deamer2016three`. A neural network translates the changing current into nucleotides. The
method reads native DNA, with no copying, so the strand's length sets the read length; reads of
hundreds of kilobases are routine with careful DNA preparation {cite}`jain2018nanopore`.

Nanopore errors come from the signal itself. In a run of one repeated nucleotide, such as TTTT, the
current hardly changes as the run passes through the pore, so its length is hard to count. Most
nanopore errors are therefore small insertions and deletions {cite}`wang2021nanopore`.

All four methods read the same DNA. Only Sanger and Illumina read it from many copies at once, and
only nanopore reads the original molecule without copying it.

## Self-check

Pick an answer to see whether it is right and why. You can change your answer as often as you like.

```{code-cell} ipython3
:tags: [remove-input]
import sys; sys.path.insert(0, "..")
from gab_quiz import quiz
quiz("quizzes/sequencing-chemistry.json")
```
