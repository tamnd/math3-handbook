---
title: Computing ranks by 2-descent
---

The number 6 is the area of the right triangle with sides 3, 4 and 5. On the curve $y^2 = x^3 - 36x$ this triangle becomes the point $(-3, 9)$. The curve also has three points of order 2, where it meets the $x$-axis (@fig:tdsc-opening). Is $(-3, 9)$ the only source of rational points, up to torsion? In other words, is the rank of this curve equal to 1?

::: figure fig:tdsc-opening {fig=t4-tdsc-opening width=0.95}
The curve $y^2 = x^3 - 36x$ of the congruent number 6. Its three points of order 2 are $(-6, 0)$, $(0, 0)$ and $(6, 0)$. The point $P = (-3, 9)$ comes from the triangle with sides 3, 4 and 5, and $2P = (25/4, -35/8)$ lies on the right branch.
:::

Chapter 4 proves that $E(\mathbb{Q})$ is finitely generated (@thm:mord-mordell), so $E(\mathbb{Q}) \cong E(\mathbb{Q})_{\mathrm{tors}} \times \mathbb{Z}^r$. Chapter 3 computes the torsion. This chapter computes the rank $r$, for curves whose three points of order 2 are rational.

The tool is a homomorphism $\delta$ from $E(\mathbb{Q})$ to pairs of square classes, with kernel $2E(\mathbb{Q})$. Its image has $2^{r+2}$ elements, and it lies in a finite list of pairs $(d_1, d_2)$ that we can write down. A pair is in the image exactly when a certain curve, a 2-covering, has a rational point.

So the rank comes from two searches. Tests over $\mathbb{R}$ and over the $p$-adic numbers rule pairs out, and found points rule pairs in. When the two meet, the rank is known. When they do not, the gap is measured by the Selmer group and the Tate-Shafarevich group. They lead to the conjecture of Birch and Swinnerton-Dyer in Chapter 12.

## Goals

After this chapter you can:

- define the descent map $\delta$, and prove that it is a homomorphism with kernel $2E(K)$;
- list the candidate pairs $(d_1, d_2)$ and write down the 2-covering of each;
- rule a covering out by its real points or by congruences modulo 8 or modulo an odd prime;
- compute the rank of $y^2 = x^3 - n^2x$ for small $n$, and decide whether $n$ is a congruent number;
- run the descent by a 2-isogeny of @sec:mord-weak as a computation;
- define the Selmer group and the Tate-Shafarevich group, and explain why descent can fail to find the rank.

## Prerequisites

From Chapter 4 you need Mordell's theorem (@thm:mord-mordell), the rank (@def:mord-rank), and the maps $\alpha$ and $\bar{\alpha}$ of the 2-isogeny with the index formula (@prop:mord-alpha-hom, @prop:mord-index-formula). From Chapter 3 you need the points of order 2 (@prop:tors-order-two). From Chapter 2 you need the group law (@def:glaw-group, @thm:glaw-group-law) and the real points (@prop:glaw-real-components). From A3 you need the structure of finitely generated abelian groups (@thm:fab-structure). From T1 you need [[hensel-lifting|Hensel lifting]] (@thm:zn-hensel), the [[legendre-symbol|Legendre symbol]] (@def:qres-legendre), the odd squares modulo $2^k$ (@prop:qres-mod-2k), Legendre's theorem on conics (@thm:dio-legendre) and [[congruent-number|congruent numbers]]. From N3 you need the [[p-adic-number|$p$-adic numbers]] (@def:cmpl-p-adic-numbers).
