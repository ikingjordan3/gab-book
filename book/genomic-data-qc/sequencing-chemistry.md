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

**After this module you should be able to:** (1) describe the chemistry used by each of the four
sequencing methods, and (2) explain how the underlying chemistry of each method relates to its read
length and error profile.
```

The {doc}`sequencing technologies <sequencing-technologies>` module compared the four different
sequencing methods with respect to the characteristics of the sequence data that they produce – read
length, accuracy, and throughput. This module provides a high-level overview of the chemistry that
underlies each of the four sequencing technologies, with an emphasis on how the method's chemistry
relates to its limitations and the kinds of errors that it produces.

## Sanger: chain termination

```{figure} images/chem_sanger_steps.png
:alt: Four steps of Sanger sequencing. 1, a primer on a template strand with a polymerase, and a pool of many normal nucleotides and a few dye-labeled terminators that lack the 3′-OH. 2, copied fragments of increasing length, each ending in one colored terminator. 3, the fragments moving down a capillary to a detector, shortest first. 4, a four-color trace whose peaks read GATTCG; longer copies no longer separate beyond about 800 to 1,000 nucleotides.
:width: 100%

DNA fragments stop at random positions, with the incorporation of a dye-labeled terminator. Sorting
the fragments by length, and reading the terminator colors, yields the sequence one nucleotide at a
time.
```

Sanger chain termination sequencing uses DNA polymerase to make copies of a single-stranded DNA
template to be sequenced. The sequencing reaction contains a mix of regular deoxynucleotides and
dye-labeled **dideoxynucleotides**, which lack the 3′ hydroxyl group needed to incorporate the next
nucleotide in a DNA fragment. The DNA fragments terminate whenever a **dideoxynucleotide** is
incorporated, and the termination process is random {cite}`sanger1977dna-ch2`. This results in a
collection of DNA fragments of every possible length, each of which ends with a nucleotide-specific
fluorescent dye: shown here as A-green, C-blue, G-black, T-red. The labeled DNA fragments are
separated by length in a capillary gel and pass through a laser detector; reading the colors in
order of their arrival gives the sequence of the DNA fragment.

Separation of DNA fragments by length stops resolving single-nucleotide differences at about
800–1,000 nucleotides, which sets the limit on Sanger sequencing read length. Each read is sequenced
from many identical template molecules, which makes the method highly accurate.

## Illumina: sequencing by synthesis

```{figure} images/chem_illumina_sbs.png
:alt: Four steps of one Illumina sequencing cycle on a single strand. 1, a polymerase adds a C carrying a dye and a 3′ block, so no second base can be added. 2, a laser excites the dye and the camera records blue for C. 3, one chemical step cuts off the dye and the block, leaving a free 3′-OH. 4, the next cycle adds an A with its own dye and block; 100 to 300 cycles make a read.
:width: 100%

Each fragment is copied into a cluster. Every cycle adds one dye-labeled nucleotide to every
cluster, and one image records them all.
```

With Illumina sequencing by synthesis, DNA fragments are attached to a glass flow cell and amplified
to form **clusters**, each of which holds ~1,000 copies of the same fragment. Depending on which
sequencing machine is used, the flow cell will contain 1 million to >26 billion clusters, each of
which is sequenced in cycles, facilitating massively parallel sequencing and yielding extremely high
throughput. In each cycle, and for each cluster, a DNA polymerase incorporates a single fluorescently
labeled nucleotide carrying a **reversible terminator** to every DNA fragment in the cluster. The
reversible terminator pauses DNA synthesis, excess unincorporated nucleotides are washed away, a
laser excites the fluorescent dye on the incorporated nucleotide, and a camera records which base
was incorporated at which cluster. The fluorescent dye and terminator are then removed from the
incorporated nucleotide allowing the next cycle to proceed {cite}`bentley2008accurate`.

Within each cluster, a few DNA fragments will either fail to incorporate a nucleotide or incorporate
more than one nucleotide, leading them to get out of sync with the other fragments. This results in
a blurring of the signal, since different fluorescent labels will be imaged at the same time within
the same cluster. This blurring sets the read length limit of ~100–300 nucleotides for Illumina
sequencing. Most errors in Illumina sequencing are substitutions, rather than indels, and they are
largely random. Error rates increase toward the 3′ end of reads.

Both ends of DNA fragments can be read with Illumina sequencing, which allows for the paired-end
sequencing described later in this chapter.

## PacBio HiFi: circular consensus

```{figure} images/chem_hifi_steps.png
:alt: Four steps of PacBio HiFi sequencing. 1, hairpin adapters close both ends of a 15 to 20 kb insert into a loop, a SMRTbell. 2, one polymerase sits at the bottom of a well tens of nanometers wide, and each added base flashes its color. 3, five passes around the loop, each with errors in different random places. 4, the majority base at every position gives the HiFi read, tens of kilobases long and more than 99% accurate.
:width: 100%

A single polymerase reads the same looped molecule many times. Its random errors fall in different
places on each pass, so the consensus sequence is highly accurate.
```

The PacBio HiFi method sequences single DNA molecules ~15–20 kb in length, using hairpin adapters
that close both ends of the DNA to form a loop called a SMRTbell. The loop passes through a tiny
well, tens of nanometers wide, which contains an immobilized polymerase that incorporates
fluorescently labeled nucleotides, recording the colors of each base in real time
{cite}`eid2009realtime`. Double stranded DNA is denatured for synthesis as it goes through the well,
and each pass around the loop sequences both forward and reverse complement DNA strands. A single
pass through the loop has many random errors, but the loop passes through the well ~10 times, and a
highly accurate consensus sequence – the HiFi read (99.9% accurate) – is generated by taking the
majority base at each position {cite}`wenger2019accurate`. The read length limit is set by the insert
size and the life of the polymerase.

PacBio sequencing can also be used to characterize chemical modifications of DNA, such as
methylation, with no extra preparation {cite}`pacbio2026sprqnx`.

## Oxford Nanopore: current through a pore

```{figure} images/chem_nanopore_steps.png
:alt: Four steps of Oxford Nanopore sequencing. 1, a motor protein feeds a DNA strand through a protein pore in a membrane while ions flow through the pore. 2, about five bases sit in the narrowest part of the pore and together set how much current flows. 3, the current steps up and down as the strand moves, and a neural network turns the steps into bases. 4, a run of TTTT gives one long flat step, so its length is hard to count, which causes small insertions and deletions.
:width: 100%

The nucleotides in the pore disrupt the current in a base-specific way. In a run of identical
nucleotides, the signal barely changes.
```

The Oxford Nanopore method sequences long single-stranded DNA molecules. A motor protein feeds each
DNA molecule through a protein nanopore embedded in a membrane. A voltage drives ions through the
pore, and the DNA disrupts the current in a sequence-specific way based on the shape and size of the
nucleotides passing through {cite}`deamer2016three`. A neural network is used to translate the
sequential changes in current into a nucleotide sequence.

As with PacBio, the read length is set by the length of the DNA strand. However, Oxford Nanopore
sequences native DNA, with no copying or modifications, so careful library preparation can yield
ultra-long reads that are hundreds of kilobases long {cite}`jain2018nanopore`.

Oxford Nanopore errors result from the pattern of changes in the current signal, or lack thereof.
Homopolymer DNA – runs of identical single nucleotides – are particularly problematic because the
current barely changes from nucleotide to nucleotide. Accordingly, lengths of the homopolymers are
very difficult to determine at single nucleotide resolution. Most Oxford Nanopore errors are
therefore small insertions and deletions {cite}`wang2021nanopore`.

## Self-check

Pick an answer to see whether it is right and why. You can change your answer as often as you like.

```{code-cell} ipython3
:tags: [remove-input]
import sys; sys.path.insert(0, "..")
from gab_quiz import quiz
quiz("quizzes/sequencing-chemistry.json")
```
