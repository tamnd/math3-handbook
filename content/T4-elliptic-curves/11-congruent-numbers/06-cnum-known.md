---
title: What is known
---

The chapter has two kinds of results. Some decide single numbers, by a point or by a count. Others are about whole families of $n$. This section collects the second kind, and it marks which are theorems and which depend on a conjecture.

## The prediction for 5, 6 and 7

Let $n \equiv 5, 6$ or $7 \pmod 8$. If $n = mk^2$ with $m$ squarefree, then $k$ is odd, since $n \not\equiv 0, 4 \pmod 8$. So $k^2 \equiv 1 \pmod 8$ and $m \equiv n \pmod 8$. By @thm:cnum-parity the root number of $E_m$ is $-1$. The functional equation of the L-function then forces $L(E_m, s)$ to vanish at $s = 1$ to odd order. The conjecture of Birch and Swinnerton-Dyer says that the rank equals this order, so it predicts rank at least 1.

::: remark rem:cnum-five-six-seven (The conjecture for 5, 6 and 7)
Conjecture: every integer $n \geq 1$ with $n \equiv 5, 6$ or $7 \pmod 8$ is a congruent number.
:::

This is a consequence of the conjecture of Birch and Swinnerton-Dyer, by the argument above. It does not need the full conjecture: the parity statement, that the rank and the order of vanishing have the same parity, is enough. Part 3 of @thm:cnum-parity proves the parity of the rank when Ш is finite. So the conjecture also follows from the finiteness of Ш$(E_n)$ for these $n$. Two preprints of OpenAI, both dated December 19, 2026, make claims about these statements. One claims that rank and analytic rank are equal for every elliptic curve over $\mathbb{Q}$ [@openai2026dc]. The other claims that Ш is finite for every elliptic curve over a number field [@openai2026dd]. Neither is refereed at the time of writing, and this chapter does not use them.

@fig:cnum-table shows the data up to 100. Every number in the rows 5, 6 and 7 is congruent, 36 numbers in all. In the rows 1, 2 and 3 only 41, 65 and 34 are. The rows 0 and 4 hold the numbers $4m$ and $8m$, which are congruent exactly when $m$ or $2m$ is, by the reduction of @sec:cnum-problem.

::: figure fig:cnum-table {fig=t4-cnum-table width=0.95}
The numbers 1 to 100 in eight rows by their residue modulo 8, with the 50 congruent numbers filled. The rows 5, 6 and 7 are full, with 12 numbers each. The row 1 has 41 and 65, the row 2 has 34, and the row 3 has none. The rows 0 and 4 have 5 and 6 numbers.
:::

## Heegner's primes

For the smallest $n$ in these classes the conjecture is a theorem.

::: proposition prop:cnum-heegner (Heegner and Monsky, stated)
Let $p$ be an odd prime.

1. If $p \equiv 5$ or $7 \pmod 8$, then $p$ is a congruent number.
2. If $p \equiv 3 \pmod 4$, then $2p$ is a congruent number.
:::

These are the $n$ with one odd prime factor in the classes 5, 6 and 7, since $2p \equiv 6 \pmod 8$ exactly when $p \equiv 3 \pmod 4$. Heegner proved some of these cases in 1952 [@heegner1952], and Birch and Stephens extended them. Monsky completed the proof [@tian2014, Remark 1.2].

We do not prove it, but here is the idea. The curve $E_n$ is the image of a modular curve under a map defined over $\mathbb{Q}$. Special points of the modular curve, with complex multiplication by an imaginary quadratic order, map to points of $E_n$ over a larger number field. A trace of such a point down to $\mathbb{Q}$ gives a rational point, a Heegner point. The hard part is to show that it is not one of $O$, $(0, 0)$, $(\pm n, 0)$. By @thm:cnum-torsion it is then a point of infinite order, and $n$ is congruent.

The method gives a point, but not a small one. For $n = 157$ the triangle of @sec:cnum-torsion has a hypotenuse with 48 digits in the numerator. For the primes $53 \equiv 5$ and $79 \equiv 7 \pmod 8$, @alg:cnum-search with $H = 200$ finds no point. Both are congruent by @prop:cnum-heegner, and the triangles exist but are larger. So the proposition says more than a search up to a fixed height can see.

For primes $p \equiv 1 \pmod 8$ both cases occur: 17 is not congruent and 41 is. The three congruent numbers below 100 in the classes 1, 2 and 3 have small points, which @alg:cnum-search finds at once:

| $n$ | $n \bmod 8$ | Point of $E_n$ | Triangle |
| --- | --- | --- | --- |
| 34 | 2 | $(-2, 48)$ | $24$, $17/6$, $145/6$ |
| 41 | 1 | $(-9, 120)$ | $40/3$, $123/20$, $881/60$ |
| 65 | 1 | $(-260/9, 8450/27)$ | $65/6$, $12$, $97/6$ |

For these $n$ the root number is $+1$, so the rank is even if Ш is finite, and then it is at least 2. Each curve then has a second independent point, which the table does not show.

## Tian's theorem

In 2014 Tian proved the conjecture for infinitely many $n$ with any number of prime factors.

::: proposition prop:cnum-tian (Tian, stated)
For every integer $k \geq 0$ and each residue class 5, 6 and 7 modulo 8, there are infinitely many squarefree congruent numbers in that class with exactly $k + 1$ odd prime factors.
:::

This is [@tian2014, Theorem 1.1]. The case $k = 0$ is @prop:cnum-heegner, and the case $k = 1$ is due to Monsky and to Gross. Tian's proof also uses Heegner points. It builds them for products of primes and shows by an induction on $k$ that they have infinite order. It does not prove the conjecture for all $n$: the theorem gives infinitely many $n$ in each class, not all of them.

## Numbers that are not congruent

For $n \equiv 1, 2, 3 \pmod 8$ the root number is $+1$, and the rank is even if Ш is finite. Then $n$ is congruent exactly when the rank is at least 2. Goldfeld's conjecture predicts that $L(E_n, 1) \neq 0$ for a set of density 1 among the squarefree $n \equiv 1, 2, 3 \pmod 8$. By the theorem of Coates and Wiles the rank is then 0, so these $n$ are not congruent. Smith proved the statement on congruent numbers directly. For a set of density 1, the Selmer groups for the powers of 2 force the rank to be 0 [@smith2026, Theorem 1.2; @burungaletian2026, Theorem 3.3]. His proof is completed in a second paper [@smith2026b]. From Smith's theorem, Burungale and Tian proved in 2026 that $L(E_n, 1) \neq 0$ for a set of density 1 [@burungaletian2026, Theorem 1.2]. A set of density 1 can leave out infinitely many $n$, so these theorems do not decide a given $n$.

A preprint of OpenAI, dated October 7, 2026, claims that for every elliptic curve over $\mathbb{Q}$ the analytic ranks 0 and 1 each have density $\frac12$ among its quadratic twists [@openai2026p]. The preprint is not refereed at the time of writing, and this chapter does not use it.

An older and weaker result has a short proof from an average. Heath-Brown studied the Selmer rank $s$ of Chapter 5 on average over squarefree $n$ [@heathbrown1993; @heathbrown1994]. He proved that the average of $2^s$ over the squarefree $n \leq X$ with $n \equiv 1 \pmod 8$ tends to 3 as $X$ grows, and the same for $n \equiv 3 \pmod 8$. We cite this.

::: proposition prop:cnum-third (A third are not congruent)
Let $\varepsilon > 0$. For all large $X$, at least a proportion $1/3 - \varepsilon$ of the odd squarefree $n \leq X$ with $n \equiv 1 \pmod 8$ are not congruent. The same holds for $n \equiv 3 \pmod 8$.
:::

::: proof
Fix the class, 1 or 3, and let $f$ be the proportion of the $n \leq X$ in it with $s = 0$. By part 2 of @thm:cnum-parity, $s$ is even. So $2^s = 1$ when $s = 0$, and $2^s \geq 4$ otherwise. The average of $2^s$ is then at least $f + 4(1 - f) = 4 - 3f$. By Heath-Brown's theorem it is at most $3 + 3\varepsilon$ for large $X$, so $f \geq 1/3 - \varepsilon$. For $s = 0$ the rank is 0 by the bound $r \leq s$ of @sec:tdsc-selmer, so $n$ is not congruent by @thm:cnum-congruent-rank.
:::

The data below 1000 go further. Of the 199 odd squarefree $n < 1000$ with $n \equiv 1$ or $3 \pmod 8$, only 34 pass Tunnell's test, and the other 165 are not congruent by @thm:cnum-tunnell. The table sums up the status of a squarefree $n$ by its class.

| $n \bmod 8$ | Root number | Proved | Predicted |
| --- | --- | --- | --- |
| 1, 2, 3 | $+1$ | not congruent for a set of $n$ of density 1; not congruent when Tunnell's criterion fails (@thm:cnum-tunnell); congruent when a point is found | congruent exactly when the criterion holds |
| 5, 6, 7 | $-1$ | congruent for $p$ and $2p$ (@prop:cnum-heegner) and for Tian's families (@prop:cnum-tian); congruent when a point is found | always congruent |

@fig:cnum-history puts the results of this chapter in order.

::: figure fig:cnum-history {fig=t4-cnum-history width=0.95}
A time line of the congruent number problem, with the events evenly spaced. It runs from Fibonacci's progression of squares for 5 (1225) and Fermat's proof for 1 (printed 1670) to Heegner's primes (1952). Then come Tunnell's criterion (1983), Monsky's completion of the prime cases (1990), Heath-Brown's averages (1993 and 1994), and Tian's theorem (2014).
:::

::: check chk:cnum-known
1. Is 101 a congruent number? Is 38?
2. Which part of the argument for @rem:cnum-five-six-seven is not proved?
3. The number 41 is congruent and $41 \equiv 1 \pmod 8$. What does that say about the rank of $E_{41}$, if Ш$(E_{41})$ is finite?
:::
