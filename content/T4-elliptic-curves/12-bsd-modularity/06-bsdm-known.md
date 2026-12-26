---
title: What is proved
---

The conjecture is not proved in general, but parts of it are theorems. They need the modularity theorem, or for curves with complex multiplication the older theory of Hecke characters. This section lists them without proofs. A preprint of OpenAI, dated October 7, 2026, claims the strong form for each curve whose $q$-power Selmer group has corank $0$ or $1$ for some prime $q$ [@openai2026o]. If Ш$(E)$ is finite, this corank is the rank of $E(\mathbb{Q})$. The preprint claims nothing for a corank of 2 or more. Two later preprints of OpenAI are both dated December 19, 2026. One claims the weak form for every elliptic curve over $\mathbb{Q}$ [@openai2026dc]. The other claims that Ш is finite for every elliptic curve over a number field [@openai2026dd]. None of the three is refereed at the time of writing, and this chapter does not use them.

## Analytic rank 0 and 1

The first result came for the curves with complex multiplication of Chapter 10. Coates and Wiles proved in 1977 that if $E$ has complex multiplication and $L(E, 1) \ne 0$, then $E(\mathbb{Q})$ is finite [@coates1977]. For $y^2 = x^3 - x$, which has complex multiplication by $\mathbb{Z}[i]$, the program gives $L(E, 1) = 0.6555143886$. This is far from 0, and an error bound as in @prop:bsdm-37-check makes it rigorous. So the rank is 0, which Fermat knew by descent: 1 is not a congruent number (@thm:cnum-congruent-rank). Analytic rank at most 1 in general came ten years later.

::: theorem thm:bsdm-gross-zagier-kolyvagin (Gross-Zagier and Kolyvagin)
Let $E$ be an elliptic curve over $\mathbb{Q}$ with $r_{\mathrm{an}} \le 1$. Then the rank of $E(\mathbb{Q})$ equals $r_{\mathrm{an}}$, and Ш$(E)$ is finite.
:::

We state this without proof. Let $K$ be an imaginary quadratic field. Gross and Zagier proved that $L'(E/K, 1)$ is a multiple of the canonical height of a Heegner point $P_K$ [@gross1986]. So $L'(E/K, 1) \ne 0$ forces $P_K$ to have infinite order. Kolyvagin used the Heegner points over a tower of fields to bound the Selmer groups, and so the rank and Ш [@kolyvagin1988]. The modularity theorem supplies the Heegner points through the map $X_0(N) \to E$. Bump, Friedberg and Hoffstein, and Murty and Murty, found a suitable $K$ for each curve.

So the weak form holds when $r_{\mathrm{an}} \le 1$, as for 11a3 and 37a. Later Kato, and Skinner and Urban, proved parts of the strong form for many curves of analytic rank 0.

## Analytic rank 2 and higher

Here little is known in general. For 389a, descent gives rank 2, and $r_{\mathrm{an}} = 2$ by Section 12.3. For 5077a, descent gives rank 3, and $r_{\mathrm{an}} = 3$ by Buhler, Gross and Zagier. So the weak form holds for these two curves. But there is no refereed proof that Ш$(E)$ is finite for even one curve with $r_{\mathrm{an}} \ge 2$. The strong form is then only a numerical statement, predicting $m = 1$ for 389a and 5077a.

Nor is there a refereed proof that in general $r_{\mathrm{an}} \ge 2$ implies rank at least 2. Heegner points have height 0 when $L'(E/K, 1) = 0$, and no other general construction of points has a refereed proof. @fig:bsdm-known sums up what is proved.

::: figure fig:bsdm-known {fig=t4-bsdm-known width=0.95}
What is proved about the conjecture, by analytic rank. For $r_{\mathrm{an}} = 0$: rank 0 (Coates-Wiles 1977 for curves with complex multiplication) and, in general, rank 0 and Ш finite (Gross-Zagier and Kolyvagin). For $r_{\mathrm{an}} = 1$: rank 1 and Ш finite (Gross-Zagier and Kolyvagin). For $r_{\mathrm{an}} \ge 2$: the weak form checked for single curves such as 389a and 5077a; finiteness of Ш unknown for every curve.
:::

In 2000 the Clay Mathematics Institute named the conjecture one of its seven Millennium Problems.

## Ranks on average

How often does each case occur? Order the curves $y^2 = x^3 + Ax + B$ by the size of $\max(4|A|^3, 27B^2)$. Bhargava and Shankar proved that the average size of the 2-Selmer group is 3 [@bhargava2015]. This group, as in Chapter 5, has at least $2^r$ elements. Since $2r \le 2^r$ for every $r \ge 0$, the average of $2r$ is at most 3, and the average rank is at most $1.5$. It is conjectured that half of all curves have rank 0 and half rank 1.

@fig:bsdm-ranks shows a small census made with the function `Survey` of `examples/T4/lseries`. The search misses many classes. Those of rank 2 have the conductors 389, 433, 563, 571, 643, 655, 707, 709, 817, 997 and 997. The smallest conductor of rank 3 is 5077 [@cremona1997]. The sample is biased, so its excess of rank 1 says nothing about the averages above.

::: figure fig:bsdm-ranks {fig=t4-bsdm-ranks width=0.8}
The analytic ranks of 192 isogeny classes of conductor below 1000, found by a search over the equations with $a_1, a_3 \in \{0, 1\}$, $a_2 \in \{-1, 0, 1\}$, $|a_4|, |a_6| \le 100$ and discriminant prime to 6. There are 75 classes of rank 0, 106 of rank 1 and 11 of rank 2. The ranks are numerical: a leading value below $10^{-6}$ counts as 0.
:::

## Where the subject goes

T16 builds Selmer groups and Ш over number fields, with Tate's algorithm. T7 treats modular forms of every weight and Hecke operators. T12 studies the Galois action on $E[p]$ and on the Tate module (@def:isog-tate-module), the language of Ribet and Wiles. T10 carries the conjecture to abelian varieties.

::: check chk:bsdm-known
1. Which theorem proves that 37a has rank exactly 1?
2. A curve has $w(E) = 1$ and $L(E, 1) = 0$. What does @thm:bsdm-gross-zagier-kolyvagin say about it?
3. Why is the strong form only a numerical statement for 389a?
:::
