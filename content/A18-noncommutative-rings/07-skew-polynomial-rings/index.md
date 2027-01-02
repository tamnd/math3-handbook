---
title: Skew polynomial rings and quantum planes
---

In a skew polynomial ring the variable $x$ moves past a coefficient $r$ by the rule $x r = \sigma(r) x + \delta(r)$. The Weyl algebras, rings of difference operators and the quantum plane $y x = q x y$ have this form. @fig:skpl-family shows the examples.

::: figure fig:skpl-family {fig=a18-skpl-family width=0.9}
The examples of the chapter. $R[x; \sigma]$ has $\delta = 0$, and $R[x; \delta]$ has $\sigma = 1$.
:::

## Goals

After this chapter you can:

- build the ring $R[x; \sigma, \delta]$ and use its universal property;
- decide on which side division with remainder works;
- prove Hilbert's basis theorem for $R[x; \sigma, \delta]$ when $\sigma$ is an automorphism;
- find the center of the quantum plane, and decide when the quantum torus is simple;
- expand $(x + y)^n$ with Gaussian binomials when $y x = q x y$;
- decide when $R[x; \delta]$ is simple, and apply this to the Weyl algebras.

## Prerequisites

From A4 you need [[polynomial-ring|polynomial rings]] and division by a monic polynomial (A4, @thm:pring-division). You also need [[ring-homomorphism|ring homomorphisms]], [[division-ring|division rings]], and [[noetherian-ring|Noetherian rings]] with Hilbert's basis theorem (A4, @thm:noeth-equivalent, @thm:noeth-hilbert-basis). From A6 you need [[simple-ring|simple rings]] and [[free-algebra|free algebras]]. From Chapter 1 you need the [[weyl-algebra|Weyl algebra]] (@def:weya-weyl-algebra, @prop:weya-basis, @thm:weya-simple). From Chapter 2 you need the ring $K[t; \sigma]$ (@prop:oreq-one-sided) and @prop:oreq-noetherian-domain. From Chapter 3 you need [[prime-ring|prime rings]] and prime ideals (@def:prsr-prime, @prop:prsr-elements), and from Chapter 6 the quaternions as a cyclic algebra (@ex:divr-hamilton). We define the Gaussian binomials and the order of a root of unity where we use them.
