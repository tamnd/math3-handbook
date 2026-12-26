---
title: The conjecture of 1941 and its proof
---

In @ex:dmet-counterexample the sum with the factor $\varphi(q)/q$ converges. Duffin and Schaeffer conjectured that this is the only obstacle. Their conjecture, the **Duffin-Schaeffer conjecture**, was open for almost eighty years. It is a theorem now.

::: theorem thm:dmet-koukoulopoulos-maynard (Koukoulopoulos and Maynard, stated) {lean="none: the proof is not in Mathlib"}
Let $\psi \geq 0$ be any function. Then $\operatorname{leb}(W(\psi)) = 1$ if $\sum_q\psi(q)\frac{\varphi(q)}q = \infty$, and $\operatorname{leb}(W(\psi)) = 0$ if this sum is finite.
:::

The convergent half is @prop:dmet-convergence. The divergent half is the **Koukoulopoulos-Maynard theorem** of 2020 [@koukoulopoulosmaynard2020]. We do not prove it, and no proof of this volume uses it. Here is its plan.

1. As in the last section, one may take $\psi \leq \frac12$, and by @thm:dmet-gallagher a positive measure is enough. Look at a range $X \leq q \leq Y$ in which the sum of $\operatorname{leb}(A_q)$ is between $1$ and $2$. It is enough to bound $\sum\sum\operatorname{leb}(A_q \cap A_r)$ over this range by a constant.
2. A finer count than in @lem:dmet-overlap gives the factors $\varphi(q)/q$ and $\varphi(r)/r$ for most pairs. A bad pair has two properties. The number $\gcd(q, r)$ is large: the larger of $q\psi(r)$ and $r\psi(q)$ is not much larger than it. And $qr/\gcd(q, r)^2$ has many small prime divisors.
3. Join $q$ and $r$ by an edge if the pair is bad. One has to show that this graph has few edges. Suppose that it has many. Then many pairs of numbers have a large common divisor. The question is if there must be a reason for it: one fixed large number that divides many of the $q$.
4. For one prime $p$ after the other, go to a smaller graph. In it the exponent of $p$ is the same for all $q$ on one side, and the same for all $r$ on the other. The step is made so that a quantity does not decrease: it weighs the density of the edges, the measures of the two sides and the gain from the prime $p$. When all primes are done, the common divisor is fixed, and the graph is so dense that the sizes of the numbers contradict the many small primes in $qr/\gcd(q, r)^2$.

@fig:dmet-gcd-graph shows such a graph for a small range.

::: figure fig:dmet-gcd-graph {fig=t8-dmet-gcd-graph width=0.72}
A graph of large overlaps for the numbers from $2$ to $60$ and $\psi = \frac18$. An edge joins $q$ and $r$ if $\operatorname{leb}(A_q \cap A_r)$ is at least twice the product of the measures. There are $34$ edges. The six dashed edges join coprime numbers. Numbers without an edge are left out.
:::

In $28$ of the $34$ pairs the two numbers have a common divisor greater than $1$, and no edge joins two primes.

## Several numbers

Let $n \geq 2$. For a point $\xi \in [0, 1)^n$ ask for infinitely many $q$ with integers $a_1, \dots, a_n$, all prime to $q$, such that $\lvert\xi_i - \frac{a_i}q\rvert < \frac{\psi(q)}q$ for all $i$. The sets for $q$ are now products of $n$ copies of $A_q$. The factor $\varphi(q)/q$ occurs $n$ times in the measure, and this helps against large overlaps.

::: theorem thm:dmet-pollington-vaughan (Pollington and Vaughan, stated) {lean="none: the proof is not in Mathlib"}
Let $n \geq 2$ and $\psi \geq 0$. The set of these points has the measure $1$ if $\sum_q\bigl(\psi(q)\frac{\varphi(q)}q\bigr)^n = \infty$, and the measure $0$ if this sum is finite.
:::

This is from 1990 [@pollingtonvaughan1990], thirty years before the case $n = 1$.

There is a version with a shift. Let $\gamma$ be a fixed real number, and ask for $\lVert q\xi - \gamma\rVert < \psi(q)$, where the integer next to $q\xi - \gamma$ need not be prime to $q$. The weak inhomogeneous conjecture says that almost every $\xi$ has infinitely many solutions if $\sum_q\psi(q)\varphi(q)/q$ diverges. For $\gamma = 0$ this follows from @thm:dmet-koukoulopoulos-maynard. For $\gamma \neq 0$ it is open on 2026-12-25 in the refereed literature that we know. Beresnevich, Hauke and Velani have a proof for rational $\gamma$ in a preprint of 2024 [@beresnevichhaukevelani2024]. A preprint of September 25, 2026 claims a proof for every $\gamma$ [@openai2026duffin]; it is not refereed, and nothing here rests on it.

The word "weak" has a reason. If the integer must be prime to $q$, the statement is stronger. A preprint of December 23, 2026 claims a function $\psi$ for each $\gamma \neq 0$ for which the stronger statement is false [@hauketreuer2026]. It is not refereed.

::: check chk:dmet-koukoulopoulos-maynard
1. Which half of @thm:dmet-koukoulopoulos-maynard has a proof in this chapter?
2. Let $\psi(q) = \frac12$ if $q$ is a product of the first $j$ primes for some $j$, and $\psi(q) = 0$ otherwise. Does @thm:dmet-duffin-schaeffer apply?
3. Let $\psi(q) = \frac12$ for infinitely many $q$. Show that $\operatorname{leb}(W(\psi)) = 1$ if $\varphi(q)/q \geq \frac1{10}$ for infinitely many of them.
:::
