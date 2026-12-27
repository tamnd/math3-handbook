---
title: The PCP theorem by gap amplification
---

You have to referee a proof with a million lines, and you may read ten of them. If one line is wrong, you will not find it. Now the author must write the proof again in a new form, chosen by you. In this form a false claim gives errors at a constant part of all places, whatever the author writes. Then ten lines are enough to become suspicious, and a few hundred are enough to be sure. @fig:pcpg-spread shows the two proofs.

::: figure fig:pcpg-spread {fig=d14-pcpg-spread width=1}
Two proofs of a false claim, drawn as $400$ cells. A dark cell is an error, and a ring marks a place that the reader looks at.
:::

The PCP theorem says that every certificate for a set in $\mathrm{NP}$ can be written in such a form, and that a polynomial-time machine finds the places to read. "PCP" stands for *probabilistically checkable proof*. We prove the theorem by the method of I. Dinur [@dinur2007]. One round of it doubles the part of the errors and makes the proof longer by a constant factor. A logarithmic number of rounds leads from one error to errors everywhere.

## Goals

After this chapter you can:

- define a verifier that reads a constant number of letters of a proof, and translate it into a gap for constraint satisfaction problems;
- turn a problem into a constraint graph, and make this graph regular and expanding with a bounded loss;
- amplify the gap by walks on the graph, and prove the bound with a second moment;
- test with three questions if a function is linear, and compute the probability of rejection from the Fourier coefficients;
- check a system of quadratic equations by eight bits of an exponentially long proof;
- bring a large alphabet back to a fixed one, prove the PCP theorem, and derive a gap for $3$-CNF formulas.

## Prerequisites

You need $\mathrm{NP}$ and its reductions from D12 Algorithms: @def:npc-class-np, @def:npc-complete, @thm:ckl-three-sat and @thm:ckl-colouring. From this book you need expander graphs (@sec:bppr-walks, @sec:bppr-expanders and @sec:bppr-gabber-galil) and Boolean circuits (@sec:ckts-classes). From linear algebra you need orthonormal bases (@prop:orth-parseval), and from probability the union bound and the inequality of Chebyshev (@thm:union-bound, @thm:chebyshev-inequality).
