# Genomic data & quality control

The two sections in this chapter describe where genome sequence data come from and how they are
checked before they are trusted. The first section, *Genomic data*, compares the technologies used
to sequence genomes, the assays built on them, and the reads they produce. The second section,
*Data access & quality control*, describes where sequence data are stored and who may use them, how
read quality is encoded, and how quality problems are found and fixed.

As with every chapter, students should work through the modules in order, each of which ends with a
short self-check quiz.

| Lecture | Module | After this module you should be able to… |
|---|---|---|
| Genomic data | {doc}`Sequencing technologies <sequencing-technologies>` | Compare the four main sequencing technologies by read length, accuracy, throughput and cost, and choose the technology that fits a given question.|
| Book only | {doc}`Sequencing chemistry <sequencing-chemistry>` | Describe in outline how each of the four technologies reads DNA, and explain how its chemistry sets its read length and error profile.|
| Genomic data | {doc}`Assays in practice <assays-in-practice>` | Distinguish genotyping arrays, gene panels, exomes and genomes by what each measures, and match an assay to the question it is used to answer.|
| Genomic data | {doc}`Reads and coverage <reads-and-coverage>` | Explain what a sequencing read is and how paired ends help to place it, and calculate sequencing coverage and explain why it is never even.|
| Data access & quality control | {doc}`Data access <data-access>` | Locate genomic data by resource and accession and state the access tier that applies, and verify that a downloaded file arrived intact.|
| Data access & quality control | {doc}`FASTQ and Phred scores <fastq-and-phred>` | Read a FASTQ record, and convert between quality characters, Phred scores and error probabilities.|
| Data access & quality control | {doc}`Quality metrics <quality-metrics>` | Interpret the main read-quality metrics, and connect each one to the failure that produces it.|
| Data access & quality control | {doc}`Trimming and filtering <trimming-and-filtering>` | Choose between trimming, filtering and leaving reads alone, and explain why paired reads must be filtered together and what trimming cannot fix.|

```{admonition} Friday lab
:class: note
The lab for this chapter, *Quality control*, is still being written. It will work with Illumina reads
for chromosome 20 of the Genome in a Bottle sample HG002: verifying downloads, reading FastQC reports,
finding the problems planted in a degraded copy of the reads, and fixing them with fastp.
```
