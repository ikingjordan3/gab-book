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

# In the beginning there was computation

```{admonition} Module at a glance
**Lecture:** Computing the human genome &nbsp;·&nbsp; **Prerequisite:** none

**After this module you should be able to:** state the claim that living things compute, and say what
distinguishes that claim from a metaphor.
```

A genome is usually introduced as a molecule. This book starts somewhere else: a genome is a store of
information, and reading it is a computational problem. That is not a figure of speech dressed up as
biology. It is a claim about what kind of object DNA is, and the rest of the book depends on it being
true.

## Life runs on information

Consider what has to be true for you to exist. A single cell has to build a body, and then that body
has to build more cells like it, for as long as the lineage lasts. The atoms doing the building are
replaced continuously — almost nothing in you is the matter you started with. What persists is not
material. It is a **specification**: a description of how to build and run the organism, copied from
cell to cell and from generation to generation.

That specification has to have three properties, and it is worth noticing how demanding they are
together:

- It must be **stable** enough to survive being copied billions of times.
- It must be **readable** — something in the cell has to act on it.
- It must be **copyable** without degrading, because an approximate copy of an approximate copy is
  noise within a few generations.

Those are the requirements of a digital code, not of a chemical blob. Analogue quantities — a
concentration, a temperature, a shade of colour — cannot be copied repeatedly without drift. Discrete
symbols can.

## What "computation" means here

Computation, in the sense used throughout this book, is not arithmetic and not something that happens
inside a silicon chip. It is the manipulation of **discrete symbols according to rules**. A process is
computational if you can describe it as reading symbols, applying a rule, and writing symbols —
regardless of what the symbols are made of.

This is the property that makes the claim interesting rather than decorative. If computation were tied
to a particular material, saying that cells compute would be a loose analogy. Because it is not —
because the same computation can run on paper, on transistors, or on molecules — the claim that a cell
computes is a claim about its logical organization, and it can be right or wrong.

```{admonition} The claim to keep in view
:class: tip
*Everything alive is a computer.* Not *like* a computer. The argument is that replication, inheritance
and development are symbol-manipulating processes, and that the molecule holding the symbols happens
to be DNA.
```

## Why this is the first thing in a bioinformatics course

Three practical consequences follow immediately, and every later chapter uses them.

**A genome can be written down.** If the specification is discrete, it can be transcribed into a file
without loss. A chromosome becomes a string. This is why the rest of the book can treat a genome as
text — and why {doc}`one-variant` cares so much about exactly which text conventions are in use.

**Differences between genomes are differences between strings.** Finding what makes one person's
genome unlike another's becomes a comparison problem, not a chemistry problem. That is the whole of
{doc}`../read-mapping-variant-calling/index`.

**The rules are mechanical, so they can be automated.** Every tool in this course — aligners, variant
callers, annotation pipelines — exists because the underlying operations are symbol manipulations that
a machine can carry out.

## Where this came from

The idea did not arrive with genomics. It was assembled between 1936 and 1953 by people who were not,
for the most part, biologists: a mathematician asking what a machine could compute, a physicist asking
what life is, and a mathematician asking how a machine could build a copy of itself. All three
described something very like DNA before anyone had seen it. That is the subject of
{doc}`logic-of-the-tape`.

## Self-check

Pick an answer to see whether it is right and why. You can change your answer as often as you like.

```{code-cell} ipython3
:tags: [remove-input]
import sys; sys.path.insert(0, "..")
from gab_quiz import quiz
quiz("quizzes/beginning-computation.json")
```
