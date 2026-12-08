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

# Life as computation

```{admonition} Module at a glance
**Lecture:** Computing the human genome &nbsp;·&nbsp; **Prerequisite:** none

**After this module you should be able to:** (1) defend the claim that life can be defined as computation,
and (2) clarify what distinguishes that claim from a mere metaphor.
```

Genomes are typically introduced in terms of their molecular structure and function. This book begins
with a different premise — for bioinformatics, a genome is an information storage system, and reading
the genome is a matter of computation {cite}`aguerayarcas2025intelligence`. This conceptualization of a genome as information is intended
to be more than a metaphor; it is a central claim about how DNA makes us who we are, and how we can
use computation to comprehend ourselves. The rest of this book, and the major aim of the class that it
supports, is to understand how the human genome stores information and how computation can be used to
convert that information into actionable knowledge.

## Life runs on information

Information is what converts matter into life. For human life to exist, our cells must collaborate
to build tissue and bodies, and our bodies then generate more of the same cells, for as long as the
lineage lasts. The material with which our bodies are built — the atoms and molecules that make up
our cells — is continuously replaced throughout our life and across the generations. Information is
what persists, not material. That information contains a specification — a molecular description of
how to build the organism and how to execute its functions. Crucially, that specification provides
for its own copying, from cell to cell and from generation to generation.

To persist over time and across generations, the specification must have three properties:

- It must be **readable**, so that cells can faithfully execute its instructions.
- It must be **copyable** without degradation to avoid the accumulation of noise within a few
  generations.
- It must be **stable** enough to survive being copied thousands-to-millions of times.

Those requirements necessitate a digital code. Discrete symbols can be copied repeatedly without
drift, whereas analog features cannot.

## What computation means for life

Computation at the cellular level, and in the way that it is used throughout this book, does not
refer to mathematical calculations on paper or electrical signals run through transistors on a
silicon chip. Here, computation is defined more generally as the manipulation of discrete symbols
according to a set of rules. Any process can be described in terms of computation if it entails:
reading symbols, applying rules, and writing symbols. This is true irrespective of what those
symbols are made of.

The key point is that computation is generalizable; it is not tied to any particular material {cite}`aguerayarcas2024computational`. The
computation performed by cells happens to be carried out on DNA symbols, but the same computation
could, in principle, be run on paper or transistors. This general property is what allows us to
compute the human genome using the tools and techniques of bioinformatics. It is what allows the
sequence of the human genome, and all of its variations, to be converted into a digital form that can
be manipulated by computers.

```{admonition} The claim to keep in view
:class: tip
Life **is** computation. Not *like* computation. The core argument is that life — cellular function,
replication, and inheritance — is a rule-bound, symbol-manipulating process, with DNA as the digital
code that holds the symbols.
```

## How this idea informs bioinformatics

The concept of life as computation has direct practical consequences for the bioinformatics work that
we will do to comprehend the human genome.

**The genome can be written as text.** Given that DNA is discrete, it can be transcribed as text
without any loss of information. Each chromosome in the human genome becomes a string of letters, and
bioinformatics applications treat the genome as text. {doc}`one-variant` stresses the importance of
which text conventions are used for this purpose.

**Genetic variants can be characterized as differences between text strings.** Characterizing what
makes one person's genome different from another's becomes a problem of comparing strings of text. The
chapter on read to genome mapping details how this principle is put into
practice.

**The rules are mechanical, so they can be automated.** All of the bioinformatics applications
described in this book — read mappers, variant callers, and the tools for variant analysis and
interpretation — work based on symbol manipulations that can be automatically executed by machines.

## The origins of this idea

The idea that life can be defined as computation does not come from genomics (or even genetics). It
emerged in the mid-20th century from scientists who were not, for the most part, biologists; they were
a physicist asking what life is and a pair of mathematicians pondering how machines could compute and
build copies of themselves. All three of these great thinkers described the essence of a digital code
very much like DNA before anyone knew of its structure. This description is the subject of
{doc}`logic-of-the-tape`.

## Self-check

Pick an answer to see whether it is right and why. You can change your answer as often as you like.

```{code-cell} ipython3
:tags: [remove-input]
import sys; sys.path.insert(0, "..")
from gab_quiz import quiz
quiz("quizzes/life-as-computation.json")
```
