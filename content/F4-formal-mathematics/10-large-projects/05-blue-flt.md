---
title: The FLT project
---

Fermat's Last Theorem says that $a^n + b^n = c^n$ has no solution in positive integers when $n \ge 3$. Andrew Wiles proved it in 1995, with a step that he and Richard Taylor completed together [@wiles1995; @taylorwiles1995]. The proof uses much of the number theory of the twentieth century. Its formal proof is the largest project of this chapter.

## The plan

Kevin Buzzard announced the project in April 2024 [@buzzard2024]. The research council EPSRC of the United Kingdom funds it for five years, from October 2024 to September 2029 [@flt2024]. Its first goal is not a full proof. It is to reduce the theorem to results that were known by the end of the 1980s. The blueprint states these results and takes them as given, and the project proves everything that came later [@buzzard2026]. The route is not the one of Wiles. It is a newer route, due to Khare and changed by Taylor.

@fig:blue-flt-plan shows the top of the plan. Fermat proved the case $n = 4$ and Euler the case $n = 3$, so a counterexample gives one with a prime exponent $p \ge 5$. A counterexample of this kind gives a Frey package, and from it the Frey curve $Y^2 = X(X - a^p)(X + b^p)$. The points of order $p$ on this curve give a representation $\rho$ of the Galois group of the algebraic numbers. Mazur's theorem shows that $\rho$ is irreducible. The rest of the proof shows that $\rho$ is reducible. This contradiction proves the theorem.

::: figure fig:blue-flt-plan {fig=f4-blue-flt-plan width=1.0}
The top levels of the blueprint of the FLT project, from its Chapters 2 and 3. An arc goes from each node to the node that uses it. Grey nodes are results that were known before 1990. Blue nodes need the mathematics of the 1990s and later, and they hold the main work of the project. White nodes are definitions and short steps. The numbers are those of the blueprint, and "h. r." means hardly ramified.
:::

The second half is where the new mathematics is. A representation like $\rho$ is *hardly ramified*: it is unramified at each prime other than 2 and $p$, and it behaves in a special way at these two primes. Theorem 3.4 of the blueprint says that each hardly ramified representation modulo a prime $\ell \ge 3$ is reducible. Its proof uses Theorems 3.6, 3.7 and 3.9, the blue nodes at the bottom of the figure. Theorems 3.6 and 3.7 need modern forms of the method of Wiles and of Taylor and Wiles, and the later chapters of the blueprint prepare them. Most of the work of the project is here.

## The state in December 2026

The project has built much of the theory that its plan needs: adeles, quaternion algebras, Hecke operators, and more. Many parts went into Mathlib. In the blueprint, these appear as small projects of their own.

In September 2026 a different formal proof appeared. An AI model of the company Anthropic had produced a complete proof of Fermat's Last Theorem in Lean in eleven days [@buzzard2026b]. It follows the older route of Wiles and of Taylor and Wiles, as Darmon, Diamond and Taylor explained it in 1995. It has more than 13 million lines, and it takes almost twenty times as long to compile as Mathlib. Buzzard compiled it and checked it.

This proof does not end the FLT project. The project still has two aims that a proof does not reach. One is to add the main objects of modern number theory to Mathlib, in a form that others can use. The other is a document in which people can explore the modern proof, node by node. A proof of 13 million lines that nobody has read is checked, but it does not explain. The blueprint of the project is written for people.

::: check chk:blue-flt
1. Why does the plan need only prime exponents $p \ge 5$?
2. What does it mean to reduce a theorem to results of the 1980s? Which nodes of @fig:blue-flt-plan are given?
3. Name a goal of the FLT project that a complete formal proof does not reach.
:::
