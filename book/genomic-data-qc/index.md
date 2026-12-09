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
| Genomic data | Assays in practice *(in preparation)* | |
| Genomic data | Reads and coverage *(in preparation)* | |
| Data access & quality control | Data access *(in preparation)* | |
| Data access & quality control | FASTQ and Phred *(in preparation)* | |
| Data access & quality control | Quality metrics *(in preparation)* | |
| Data access & quality control | Trimming and filtering *(in preparation)* | |

```{admonition} Friday lab
:class: note
The lab for this chapter, *Quality control*, is still being written. It will work with Illumina reads
for chromosome 20 of the Genome in a Bottle sample HG002: verifying downloads, reading FastQC reports,
finding the problems planted in a degraded copy of the reads, and fixing them with fastp.
```
