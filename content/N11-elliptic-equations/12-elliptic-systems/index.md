---
title: "Elliptic systems and De Giorgi's counterexample"
---

Pull at a rubber strip. It gets longer, and it also gets thinner. The pull is in one direction, but the points of the strip move in two or three. So the displacement is a function with several components, and an equation for one component contains the others.

Each component is a solution of something like the equations of this book. Do our theorems still hold?

::: figure fig:esy-opening {fig=n11-esy-opening width=0.95}
A plate, $3$ long and $1$ high, that is held at its left side and pulled down at its right side. (a) Before the load. (b) The shape after the load, computed with linear elements for $\lambda = \mu$ and drawn with enlarged displacements. The horizontal lines become curved, and the plate moves to the left and to the right as well as down.
:::

The energy methods survive. Weak solutions, Caccioppoli's inequality and Schauder's estimates carry over to systems, with one new question: what does "elliptic" mean for a matrix of matrices? The maximum principle does not survive. With it goes the theorem of De Giorgi, Nash and Moser. In 1968 De Giorgi himself found a linear system with bounded coefficients and an unbounded solution.

That is not the end of the theory. For a large class of nonlinear systems a solution is smooth outside a small closed set. This chapter proves both sides: the example, and the theorem about the small set.

## Goals

After this chapter you can:

- write a system in weak form and decide if it is elliptic, in the strong or in the weak sense;
- prove that the energy of a system is coercive, by Fourier analysis for constant coefficients and with small balls for continuous ones;
- solve the equations of a clamped elastic body with Korn's inequality;
- say which regularity theorems hold for systems, and why;
- check De Giorgi's example by hand and by computer;
- prove that a solution is Hölder continuous near each point where its scaled energy is small, and estimate the size of the rest.

## Prerequisites

From Chapter 3: weak solutions and the functionals $f - \operatorname{div} F$ (@prop:ewk-dual), with the theorem of Lax and Milgram (@thm:hilb-lax-milgram). From Chapter 4: difference quotients (@prop:edq-quotients) and the proof of Caccioppoli's inequality (@prop:edq-caccioppoli). From Chapter 6: oscillation integrals (@thm:esc-campanato), the iteration lemma (@lem:esc-iteration) and the proof of @thm:esc-divergence. From Chapter 7: Gehring's lemma (@lem:ecz-gehring). From Chapter 2: the embeddings (@thm:esm-embedding) and @cor:esm-sobolev-poincare. We compare with the scalar theorem @thm:edg-holder, but we do not use its proof. From N8: Plancherel's theorem (@thm:plch-plancherel). From N6: Vitali's covering lemma (@thm:ldiff-vitali-lemma) and the Hausdorff measure (@def:haus-measure).

In this chapter $n \ge 2$, and $N \ge 1$ is the number of the unknown functions. A Greek upper index is never a power: $u^\alpha$ is the component $\alpha$ of $u$. For two matrices of the same size $\xi : \eta$ is the sum of the products of their entries, and $|\xi|^2 = \xi : \xi$. For $p \in \mathbb{R}^N$ and $q \in \mathbb{R}^n$ the matrix $p \otimes q$ has the entries $p^\alpha q_i$. Constants $C$ may depend on $n$ and $N$ without a word.
