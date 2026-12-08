# The human genome

The two sections in this chapter provide an overview of the human genome and describe how sequence
data are represented in bioinformatics data and analysis. The first section, *Computing the human
genome*, uses computation as a metaphor to describe the structure and function of the human genome
in terms of the storage, copying, and execution of information. The second section, *Human reference
genome*, provides an overview of the scale and organization of the genome, detailing the development
of the reference sequence over the last 25 years and describing how it is used to ground human
genome analyses.

As with every chapter, students should work through the modules in order, each of which ends with a
short self-check quiz.

| Lecture | Module | After this module you should be able to… |
|---|---|---|
| Computing the human genome | {doc}`Life as computation <life-as-computation>` | Defend the claim that life can be defined as computation, and clarify what distinguishes that claim from a mere metaphor.|
| Computing the human genome | {doc}`The logic of the tape <logic-of-the-tape>` | Relate Turing's tape, Schrödinger's aperiodic crystal, and von Neumann's self-description to the structure and function of DNA, and appreciate where each comparison holds and where it breaks down.|
| Computing the human genome | {doc}`DNA structure and representation <dna-structure-and-representation>` | Explain how base pairing rules make DNA a copyable store of information, and explain why a genome can therefore be faithfully represented as a text file.|
| Computing the human genome | {doc}`Amount of information in the genome <amount-of-information>` | Compute the information content of a human genome in bits and bytes, and explain why the files you actually work with are larger than the DNA information they store.|
| Computing the human genome | {doc}`Computing the human genome <computing-the-human-genome>` | Describe the path from genome sequence to variant interpretation that the rest of this book follows, and indicate what each stage adds to the analysis.|
| Human reference genome | {doc}`Human genome by the numbers <genome-by-the-numbers>` | Describe the size and organization of the nuclear and mitochondrial genomes, and understand how and why this information has changed over time.|
| Human reference genome | {doc}`Scale and organization <scale-and-organization>` | Relate gene structure and regulatory elements to the size of the genome, and explain why most functional sequence is non-coding.|
| Human reference genome | {doc}`The reference as a coordinate system <coordinate-system>` | Define the reference genome and how it is used for variant calling, and describe the reference genome coordinate system.|
| Human reference genome | {doc}`Building the reference <building-the-reference>` | Trace changes in the human genome reference from 2001 to the pangenome, and understand how and why to navigate between different builds.|
| Human reference genome | {doc}`One variant, four representations <one-variant>` | Understand different genome coordinate conventions, and convert variant coordinates between reference genome builds.|

```{admonition} Friday lab
:class: note
The lab for this chapter, *Human genome*, is still being written. It will work with chromosome 20 of
`GRCh38`: measuring what is actually in a FASTA file, converting between coordinate conventions, and
lifting a variant between builds.
```
