# Genomic data & quality control

The two sections in this chapter describe genome sequencing technologies, data access, and quality
control. The first section, *Genomic data*, compares the most widely used genome sequencing methods,
with an emphasis on their complementary utility and the ideal use-cases for each technology. The
second section, *Data access & quality control*, explains where and how genome sequence data can be
accessed and details the process of sequence quality control, pointing out how issues with quality
can be discovered and corrected.

As with every chapter, students should work through the modules in order, each of which ends with a
short self-check quiz.

| Lecture | Module | After this module you should be able to… |
|---|---|---|
| Genomic data | {doc}`Sequencing technologies <sequencing-technologies>` | (1) compare and contrast the four main genome sequencing technologies and (2) choose the sequencing technology that best fits a given study design.|
| Book only | {doc}`Sequencing chemistry <sequencing-chemistry>` | (1) describe the chemistry used by each of the four sequencing methods, and (2) explain how the underlying chemistry of each method relates to its read length and error profile.|
| Genomic data | Assays in practice *(coming soon)* | Distinguish genotyping arrays, gene panels, exomes and genomes by what each measures, and match an assay to the question it is used to answer.|
| Genomic data | Reads and coverage *(coming soon)* | Explain what a sequencing read is and how paired ends help to place it, and calculate sequencing coverage and explain why it is never even.|
| Data access & quality control | Data access *(coming soon)* | Locate genomic data by resource and accession and state the access tier that applies, and verify that a downloaded file arrived intact.|
| Data access & quality control | FASTQ and Phred scores *(coming soon)* | Read a FASTQ record, and convert between quality characters, Phred scores and error probabilities.|
| Data access & quality control | Quality metrics *(coming soon)* | Interpret the main read-quality metrics, and connect each one to the failure that produces it.|
| Data access & quality control | Trimming and filtering *(coming soon)* | Choose between trimming, filtering and leaving reads alone, and explain why paired reads must be filtered together and what trimming cannot fix.|

```{admonition} Friday lab
:class: note
The lab for this chapter, *Quality control*, is still being written. It will work with Illumina reads
for chromosome 20 of the Genome in a Bottle sample HG002: verifying downloads, reading FastQC reports,
finding the problems planted in a degraded copy of the reads, and fixing them with fastp.
```
