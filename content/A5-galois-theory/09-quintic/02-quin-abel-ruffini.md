---
title: The Abel-Ruffini theorem
---

The group of the general polynomial is $S_n$, and A3 proved that $S_n$ is solvable exactly when $n \leq 4$. Galois's criterion joins the two facts.

::: theorem thm:quin-abel-ruffini (The Abel-Ruffini theorem) {lean="none: Mathlib does not compute the Galois group of the general polynomial over the field of symmetric functions, and the computation is left to a later pass"}
Let $K$ be a field of characteristic 0 and let $n \geq 5$. Then the general polynomial of degree $n$ over $K$ is not solvable by radicals over $K(s_1, \dots, s_n)$.
:::

::: proof
The field $K(s_1, \dots, s_n)$ has characteristic 0, since it contains $K$. By @thm:quin-general-group and the discussion after @def:quin-general-polynomial, the Galois group of the general polynomial over it is $S_n$. For $n \geq 5$ the group $S_n$ is not solvable (@thm:solv-sn). By Galois's criterion (@thm:kumm-criterion), the polynomial is not solvable by radicals.
:::

The statement is the **Abel-Ruffini theorem**. For $n \leq 4$ the same argument runs the other way: $S_n$ is solvable, so the general polynomial is solvable by radicals, and Chapter 8 found the formulas.

@fig:quin-tower-fails shows where a radical tower gets stuck. A tower gives a chain of subgroups in which each step has an abelian quotient. Its first step can reach $A_n$, the fixed group of $\sqrt{\Delta}$, where $\Delta = \delta^2$ with $\delta = \prod_{i<j} (t_i - t_j)$ (@exr:quin-general-discriminant). Below $A_n$ no step is possible. For $n \geq 5$ the group $A_n$ is simple, so its only normal subgroups are $1$ and $A_n$, and $A_n$ is not abelian.

::: figure fig:quin-tower-fails {fig=a5-quin-tower-fails width=0.9}
The general quintic. Left: the derived series of $S_5$ stops at $A_5$, since $A_5' = A_5$; the edges carry the indices. Right: the matching fields. The step $E \subset E(\sqrt\Delta)$ is a square root. The step from $E(\sqrt\Delta)$ to $F$ has the simple group $A_5$ of order 60, and no radical step leads into it.
:::

## What the theorem says

A formula by radicals for the quintic would be an expression in the coefficients $s_1, \dots, s_5$ built with field operations and roots. It would give a root of the general quintic in a radical extension of $K(s_1, \dots, s_5)$. The Abel-Ruffini theorem says that no such expression exists.

The theorem says nothing directly about one quintic with rational coefficients. The polynomial $x^5 - 2$ is solvable by radicals, and so is $x^5 - 5x + 12$, whose group @sec:quin-solvable discusses. The general polynomial has the largest possible group, and replacing the letters by numbers can only shrink it (@pit:quin-specialize). To show that one quintic is not solvable, we must compute its group, as @sec:quin-example does.

The theorem also says nothing against other methods. The roots of every polynomial with rational coefficients can be computed to any precision, for example by bisection or by Newton's method. They can even be written in closed form with functions other than roots, as @sec:quin-beyond explains. The theorem is about one kind of formula.

::: pitfall pit:quin-one-polynomial (General is not the same as every)
"There is no formula for the quintic" does not mean that each quintic is unsolvable. It means that no single expression by radicals in the coefficients works for all quintics. Many quintics, such as $x^5 - 2$, are solvable by radicals.
:::

## Ruffini and Abel

Ruffini gave the first proof in 1799 [@ruffini1799], in a book of over 500 pages. He showed that the functions of five letters take few values under the permutations, a counting argument in the spirit of Lagrange. His proof had a gap: he assumed that every radical in a formula is a rational function of the roots (@exr:quin-ruffini1799). Abel gave a proof in a pamphlet of 1824 and closed the gap in the full proof of 1826 [@abel1826b]. Galois's criterion explains both proofs, and it reaches the individual equations that they did not.

::: check chk:quin-abel-ruffini
1. Is the general polynomial of degree 4 over $\mathbb{Q}$ solvable by radicals? Which result of Chapter 8 says so?
2. Name a quintic over $\mathbb{Q}$ that is solvable by radicals, and its group.
3. In @fig:quin-tower-fails, which fixed field belongs to $A_5$, and why is it a radical extension of $E$?
:::
