---
title: The PFR project
---

The Liquid Tensor Experiment took a year and a half. Three years later, a new proof of a famous conjecture was checked in three weeks, before the paper went to a journal.

## The conjecture

Let $A$ be a finite set of vectors in $\mathbb{F}_2^n$, the vectors of length $n$ over the field with two elements. The sumset $A + A$ is the set of all sums $a + b$ with $a, b \in A$. If $A$ is a subspace, then $A + A = A$. Freiman and Ruzsa asked about the converse: if $A + A$ is small, is $A$ close to a subspace? Katalin Marton conjectured a strong form, now called the polynomial Freiman-Ruzsa conjecture, or PFR. If $\lvert A + A \rvert \le K \lvert A \rvert$, then $A$ is covered by at most $2K^{12}$ translates of a subspace with at most $\lvert A \rvert$ elements. The exponent 12 is not the point: the point is that the bound is a power of $K$.

On 9 November 2023 Tim Gowers, Ben Green, Freddie Manners and Terence Tao posted a proof [@gowers2025]. It was short, 33 pages, and it used the entropy of random variables in place of the sizes of sets.

## Three weeks

On 12 November Tao started a Lean project with a blueprint of the proof [@pfr2023]. Yaël Dillies helped him to set it up. Tao wrote the blueprint in the style of the paper, but with each step as a lemma with a label and `\uses`. He described the project on his blog on 18 November [@tao2023]. More than 20 people took nodes, and they talked on the Zulip chat of Lean. On 5 December the dependency graph was green: each node was proved, and the main theorem had a proof without `sorry`.

@fig:blue-pfr-nodes shows the work by day. Two things stand out. First, the blueprint was not finished before the work began: it grew by 41 nodes during the first two weeks, as steps of the paper were split into more lemmas. Second, the work was fast at first and slow at the end. Half of the final 94 nodes were proved after nine days, but the last five took a week.

::: figure fig:blue-pfr-nodes {fig=f4-blue-pfr-nodes width=1.0}
The nodes of the PFR blueprint by day, from 15 November to 5 December 2023: all nodes (dashed) and proved nodes (solid). The blueprint grew from 53 to 94 nodes while the work went on. The data come from the `\leanok` marks in the history of the repository, at the end of each day in UTC.
:::

## How the work was cut

The PFR proof needed a theory that Mathlib did not have: the entropy of random variables with finitely many values. The blueprint started with this theory. Its first nodes defined entropy, conditional entropy and mutual information, and proved their basic laws. The second layer defined the Ruzsa distance between two random variables and proved its laws. The proof of the paper came on top. Each layer could start as soon as the statements of the layer below were in Lean, since the proofs could wait behind `sorry`.

The program of Section 10.2 can read the final graph, with its 94 nodes and 191 arcs. Its longest path has 17 nodes. With one node a day for each worker, 8 workers need 17 days, 4 workers need 24 and 2 workers need 47. The real project had more people, but its nodes differed much in size, and its graph changed while they worked.

The formal proof also found an error. A statement in the first version of the paper had a wrong sign, and the second version of the paper thanks the formalization for it. The error was small, and the proof was right. But it is the kind of slip that a referee can miss and a proof checker cannot.

::: check chk:blue-pfr
1. What is the content of PFR when $A$ is a subspace?
2. Why could the work on the Ruzsa distance start before all laws of entropy were proved?
3. Why is 17 days a lower bound for the plan of the project, with any number of workers?
:::
