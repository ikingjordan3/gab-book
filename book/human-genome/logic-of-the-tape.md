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
**Lecture:** Computing the human genome &nbsp;·&nbsp; **Prerequisite:** {doc}`beginning-computation`

**After this module you should be able to:** map Turing's tape, Schrödinger's aperiodic crystal and
von Neumann's self-description onto DNA, and say where each mapping holds and where it fails.
```

Between 1936 and 1949, three people described the essential features of the genetic material. None of
them was working on genes. Their arguments were about computation, about physics, and about machines
that build machines, and the convergence is the reason this book opens where it does.

## Turing, 1936: the universal machine

Alan Turing asked what it means for something to be computable, and answered with an imaginary device:
an infinite **tape** divided into cells, each holding a symbol, and a head that can read a symbol,
write a symbol, and move one cell left or right. What the machine does next depends only on the symbol
under the head and the machine's current state. That is the entire apparatus.

Two results matter here. First, this stripped-down device can compute anything that any mechanical
procedure can compute. Second — the **universal** machine — one such machine can read a description of
*any other* machine from its own tape and then behave like it.

```{figure} images/turing_tape.png
:alt: A Turing machine tape of discrete cells beside a strand of DNA, with symbols on the tape aligned to bases on the strand.
:width: 640px

The tape is a linear sequence of discrete symbols that a head reads and acts on. So is a chromosome.
```

The universal machine is why the analogy is not loose. A universal machine is **defined by what it
computes**, not by what it is made of. The same computation can run on paper, on transistors, or on
polymers.

```{admonition} A caution about dates
:class: note
The paper was read to the London Mathematical Society in November 1936 and printed in the 1937 volume.
It is cited both ways.
```

## Schrödinger, 1944: the aperiodic crystal

Erwin Schrödinger, a physicist, asked what physical object could carry heredity. His reasoning was one
of elimination. A liquid is too disordered to hold a specification. A regular crystal — salt, say — is
stable, but its structure repeats, and a repeating pattern carries almost no information: once you have
seen one unit you have seen them all.

What is needed is something with a crystal's stability and no repetition: an **aperiodic crystal**, a
regular backbone carrying an irregular sequence. Schrödinger went further and called what it carried a
**code-script**.

This is a prediction, made nine years before the structure of DNA was known, and it is remarkably
specific: a stable, ordered, non-repeating molecule holding a coded message. The double helix is a
sugar-phosphate backbone — the regular part — carrying bases in any order at all.

## Von Neumann, 1948–49: the self-reproducing automaton

John von Neumann asked a different question: what would a machine need in order to build a copy of
itself? The problem is a logical one. If the machine contains a complete description of itself, that
description must also describe the description, and the regress has no end.

His solution splits the description's role in two. The machine carries a description, and the
description is used **twice**:

- it is **interpreted** — read as instructions, and followed, to build the new machine; and
- it is **copied** — treated as uninterpreted data, and transferred unchanged into the offspring.

```{figure} images/dual_role.png
:alt: A description used in two ways: interpreted as instructions to build a machine, and copied verbatim into the offspring.
:width: 600px

The dual role of the description. Interpreted, it builds. Copied, it is inherited.
```

The regress disappears because the copying step never looks inside the description. This is the
sharpest of the three predictions, and it is a statement about DNA: a gene is **transcribed** when it
is interpreted and **replicated** when it is copied, and these are different machineries acting on the
same molecule.

## The mapping, and where it fails

| Turing machine | Cell |
|---|---|
| Tape | Chromosome |
| Symbols on the tape | Bases |
| Transition rules | Gene regulation: what is read, when |
| Head reading the tape | Polymerases and the rest of the machinery |
| Description of another machine | A gene's coding sequence |

The mapping holds in the ways that matter for this book: the information is discrete, linear,
addressable by position, and separable from the machinery that reads it.

It fails in ways worth saying out loud, because students will notice them and a sharp one will ask.

- **The tape is not read in one pass.** A Turing machine has a single head moving along the tape. A
  nucleus has thousands of polymerases working simultaneously on the same chromosome, and most of the
  genome is not being read at all at any moment.
- **The rules are not external to the tape.** In a Turing machine the transition table is separate from
  the tape. In a cell, the rules governing what gets read are themselves encoded on the chromosome, in
  promoters and enhancers. The machine's program and its data are the same molecule.
- **The tape is chemically modified.** Methylation and chromatin state change what is readable without
  changing the sequence. Nothing in the Turing picture corresponds to a symbol that is present but
  currently unreadable.
- **Nothing is infinite.** The tape has 3.1 billion cells and that is all.

None of these breaks the claim that the genome is a discrete, readable, copyable store. They tell you
that the cell is a stranger machine than the one Turing imagined — and, usefully, each failure points
at a real area of genomics: regulation, epigenetics, and the question of what is being read when.

## Self-check

Pick an answer to see whether it is right and why. You can change your answer as often as you like.

```{code-cell} ipython3
:tags: [remove-input]
import sys; sys.path.insert(0, "..")
from gab_quiz import quiz
quiz("quizzes/logic-of-the-tape.json")
```
