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

# The logic of the tape

```{admonition} Module at a glance
**Lecture:** Computing the human genome &nbsp;·&nbsp; **Prerequisite:** {doc}`life-as-computation`

**After this module you should be able to:** (1) relate Turing's tape, Schrödinger's aperiodic crystal,
and von Neumann's self-description to the structure and function of DNA, and (2) appreciate where each
comparison holds and where it breaks down.
```

Between 1936 and 1949, three of the 20th century's greatest thinkers converged on the essential
features of a genetic code {cite}`alhashimi2023turing`. None of these scientists was working explicitly on genetics. They were
focused instead on mathematics and physics, and the inferences that they drew were about computation,
automata, and self-replicating machines. Nevertheless, the convergence of their thinking on the
nature of the digital code that underlies all of life is the reason why the book opens with their
discoveries.

## Turing, 1936: the universal machine

Alan Turing was an English mathematician and logician who pondered what it meant for something to be
computable. His answer to this question was an imaginary device that consisted of an infinite **tape**
made up of individual cells, each of which contained a symbol, paired with a head that could read or
write a symbol, moving one cell at a time to the left or right. The machine's proximate action depends
solely on the symbol under the head and the machine's corresponding state. This extraordinarily simple
device is the universal Turing machine (UTM) {cite}`turing1937computable`.

```{figure} images/turing_tape.png
:alt: A Turing machine tape of discrete cells beside a strand of DNA, with symbols on the tape aligned to bases on the strand.
:width: 640px

The tape is a linear sequence of discrete symbols that a head reads and acts on. So is a chromosome.
```

Turing's design of the [UTM](https://www.gabormelli.com/RKB/Universal_Turing_Machine_(UTM))
establishes computational universality in two ways. First, one machine can simulate any other by
reading a functional description of that machine from its own tape and performing its operations.
Second, it can, in principle, compute anything that any mechanical procedure could ever compute.

The universal nature of the UTM is what makes it such a compelling metaphor for DNA as information
and for life as computation. This is because a universal machine is defined by what it is able to
compute rather than the substance that it is made of. Any given computation executed by a UTM could
be run on paper, on transistors, or on macromolecular polymers.

```{admonition} A caution about dates
:class: note
Turing's UTM paper was presented to the London Mathematical Society in November 1936 and printed in
the 1937 volume of their proceedings. It is often cited using either year.
```

## Schrödinger, 1944: the aperiodic crystal

Erwin Schrödinger was an Austrian theoretical physicist who sought to understand the properties
required for a physical object to carry hereditary information. Schrödinger reasoned his way to an
understanding via the process of elimination. He deduced that liquid would be too disordered to carry
a specification, whereas a regular crystal, like salt, would be more stable, but its repeating
structural pattern would carry little to no information (all units bearing the same configuration).

Following this logic, he concluded that what was needed was the stability of a crystal without its
repetition. The hereditary object he landed on was an **aperiodic crystal**, consisting of a regular
backbone supporting an irregular sequence of units. He even went as far as referring to the
information carried by such an object as a **code-script** {cite}`schrodinger1944what`.

It is worth reiterating that Schrödinger made his prediction nine years before the structure of DNA
was elucidated. Nevertheless, the properties of the aperiodic crystal that he hypothesized — a
stable, ordered, non-repeating molecule carrying a coded message — are remarkably similar to those
of DNA. Indeed, the DNA double helix is characterized by a regular sugar-phosphate backbone that
carries nitrogenous bases that can assume any order at all.

## Von Neumann, 1948–49: the self-reproducing automaton

John von Neumann was a Hungarian American polymath who made seminal contributions in math, physics,
computer science, and engineering. Von Neumann asked a different question. He wanted to know what a
machine would need in order to make a copy of itself. Answering this question presented a paradox,
as it seemed to require an infinite regress. A self-replicating machine must contain a complete
description of itself and that description must also describe the description, without end.

His solution to this paradox was to divide the machine's description into two roles
{cite}`vonneumann1951automata,vonneumann1966selfreproducing`:

- it is **interpreted** as a set of instructions followed to build the new machine; and
- it is **copied** as uninterpreted data and faithfully transferred to the next generation of
  machines.

```{figure} images/dual_role.png
:alt: A description used in two ways: interpreted as instructions to build a machine, and copied verbatim into the offspring.
:width: 600px

The dual role of the description. Interpreted, it builds. Copied, it is inherited.
```

In this way, the regress is eliminated because the copying step does not treat the description as a
set of instructions to execute. This distinction between instructions to be executed and information
to be copied mirrors the role of DNA in the cell. Genes are transcribed by one set of enzymes when
they are to be interpreted as a set of instructions, and they are replicated by a completely
different set of enzymes when they are to be copied as information.

## Where the connections fail

| Turing machine | Cell |
|---|---|
| Tape | Chromosome |
| Symbols on the tape | Nucleotide bases |
| Transition rules | Genetic regulation and coding |
| Head reading the tape | Polymerases and the rest of the machinery |
| Description of another machine | Genetic code contained within DNA |

The nexus between the predictions of Turing, Schrödinger, and von Neumann and the concept of DNA as a
digital genetic code holds up well in ways that are directly relevant to this book: the information
encoded by DNA is discrete, linear, position-specific, and separated from the machinery that reads it.

However, these connections break down in important ways that bear mention.

- **The DNA tape is not read in a single pass.** A Turing machine contains a single head that moves
  bidirectionally along the tape. A nucleus contains thousands of polymerases working simultaneously
  on the same chromosome, even though most of the genome is not being read at any given moment.
- **The encoding rules are not external to the tape.** A Turing machine contains a transition table
  telling it what to do that is separate from the tape. In a cell, the rules governing what gets read
  are themselves encoded on the chromosome by promoters and enhancers. In other words, the cellular
  machinery's program and data are encoded in the same molecule.
- **The tape is chemically modified.** All symbols present in the Turing machine are readable at any
  given moment. Epigenetic modifications of the genome, methylation and chromatin states, can change
  what is readable without altering the underlying DNA sequence.
- **DNA is not infinite.** The Turing machine tape is infinite, whereas the human genome tape has a
  large but finite number of units.

Having said that, none of these caveats negate the fact that the human genome is a discrete, readable,
and copyable store of information. Still, the cell is an even stranger machine, and DNA a more
marvelous code object, than the ones imagined by Turing, Schrödinger, and von Neumann. The dissonance
between their imaginary machines and the reality of the cell underscores important areas of research on gene
regulation, epigenetics, and the three-dimensional structure of the genome.

## Self-check

Pick an answer to see whether it is right and why. You can change your answer as often as you like.

```{code-cell} ipython3
:tags: [remove-input]
import sys; sys.path.insert(0, "..")
from gab_quiz import quiz
quiz("quizzes/logic-of-the-tape.json")
```
