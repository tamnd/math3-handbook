---
title: Entire functions and Weierstrass products
---

A polynomial is fixed by its zeros up to a constant factor: $p(z) = c \prod_k (z - a_k)$. Euler asked if the same holds for the sine. Its zeros are the integers, and he wrote
$$ \sin \pi z = \pi z \Big( 1 - \frac{z^2}{1^2} \Big) \Big( 1 - \frac{z^2}{2^2} \Big) \Big( 1 - \frac{z^2}{3^2} \Big) \cdots , $$
a polynomial of infinite degree. @fig:ent-opening shows the first partial products on the real line. Each one has the right zeros, and the products come closer to $\sin \pi x$ as more factors enter.

::: figure fig:ent-opening {fig=n5-ent-opening width=0.58}
The partial products $P_N(x) = \pi x \prod_{n=1}^{N} (1 - x^2/n^2)$ for $N = 1$, $3$ and $10$ (thin), and $\sin \pi x$ (thick), for $-3 \le x \le 3$. The product $P_N$ has the zeros $0, \pm 1, \dots, \pm N$. At $x = 1/2$ the values are $1.178$, $1.074$ and $1.024$, and the limit is $1$.
:::

This chapter makes Euler's idea exact for each [[entire-function]]. The first two sections say when an infinite product converges and prove Euler's formula, with the product of Wallis and $\sum 1/n^2 = \pi^2/6$ as consequences.

The factors $1 - z/a$ are not always enough: if the zeros $a_n$ grow slowly, the product $\prod (1 - z/a_n)$ diverges. Weierstrass added exponential factors, and built an entire function with any zeros that have no limit point. The theorem of Mittag-Leffler does the same for poles and principal parts.

The second half of the chapter joins the zeros of a function to its growth, through Jensen's formula, the order and Hadamard's theorem. The last section turns to the disc, where finite Blaschke products play the part of the polynomials.

## Goals

After this chapter you can:

- decide when an infinite product converges, and when a product of holomorphic functions is holomorphic;
- prove the product formula for the sine, and use it for sums and for Wallis's product;
- build an entire function with given zeros, and a meromorphic function with given poles and principal parts;
- use Jensen's formula to count zeros;
- find the order of an entire function, and use Hadamard's theorem to write it as a product;
- describe the holomorphic maps of the disc onto itself that are continuous up to the circle;
- compute the partial products of the sine with their error, and check Jensen's formula with the trapezoid rule.

## Prerequisites

From N1 you need [[absolute-convergence]] of series and Wallis's product (@thm:wallis-product). From Chapter 2 you need the principal logarithm (@def:cps-principal-log) and the M-test (@prop:cps-m-test). From Chapter 3 you need logarithms on simply connected regions (@cor:cint-log-simply-connected). From Chapter 4 you need the [[order-of-zero]] (@def:cif-order-of-zero), [[liouville-theorem]] and [[locally-uniform-convergence]] with @thm:cif-weierstrass. From Chapter 5 you need the [[principal-part]] of a pole and the [[meromorphic-function]]. From Chapter 6 you need the sums of @sec:res-sums. From Chapter 8 you need the [[mean-value-property]] and Schwarz's formula (@prop:harm-schwarz-formula). From Chapter 9 you need the [[disc-automorphism]] (@thm:conf-disc-automorphisms).
