---
title: Zero-free regions
---

The function $\zeta(s)$ has no zero on the line $\sigma = 1$, and the prime number theorem follows (Chapter 3). But the theorem says nothing about the size of its error. A zero $\rho = \beta + i\gamma$ makes a wave in $\psi(x)$ of size about $\frac{x^\beta}{|\rho|}$. So the error depends on how near the zeros come to the line. How near can we prove that they do not come?

::: figure fig:anzr-opening {fig=t3-anzr-opening width=0.95}
The first $100$ zeros in the upper half of the strip, up to the height $236.5$. The horizontal axis shows $1 - \sigma$ on a logarithmic scale, so the line $\sigma = 1$ is infinitely far to the right. No zero lies on the shaded side of the solid curve (Kadiri). The proof in this chapter reaches only the dashed curve.
:::

The computed zeros are all on the line $\sigma = \frac12$. The proofs reach only a thin strip at the other end of @fig:anzr-opening, and this strip gets thinner as the height grows. This chapter finds such a strip for $\zeta(s)$ and for all $L(s, \chi)$. One real zero of one real character can escape from the proof. Chapters 7 and 8 must live with it.

## Goals

After this chapter you can:

- bound a holomorphic function and its derivative by its real part (Borel and Carathéodory);
- write $\frac{f'}{f}$ near a point as a sum over the near zeros, with an explicit error;
- prove that $\zeta(s)$ has no zero with $\sigma \ge 1 - \frac{c}{\log(|t| + 2)}$, with a number for $c$;
- say why a real zero of a real character can come nearer to $1$, and why this happens at most once;
- turn a bound for $\zeta(s)$ to the left of $\sigma = 1$ into a region without zeros;
- check with a computer that a rectangle contains no zero, and that $L(\sigma, \chi)$ has no real zero.

## Prerequisites

From N5 you need the maximum modulus principle, the argument principle and logarithms of holomorphic functions. From this book you need the [[euler-product|Euler product]] and the series of $\frac{\zeta'}{\zeta}$ (Chapter 1), the Euler-Maclaurin formula (Section 2.3) and the lowest zeros of $\zeta(s)$ (Section 2.8). From Chapter 4 you need [[real-dirichlet-character|real]] and [[primitive-dirichlet-character|primitive characters]] and the first bounds for $L(s, \chi)$. Section 6.7 uses the lower bound for $L(1, \chi)$ of Section 5.4.

As before, $s = \sigma + it$, and $\log$ is the natural logarithm. We write a zero as $\rho = \beta + i\gamma$, and a sum or a product over zeros repeats each zero as often as its multiplicity says. The letter $q \ge 1$ is the modulus of a character, and $\mathcal{L} = \log(q (|t| + 2))$. All constants are absolute if the text names no parameter. They are also effective: one could compute each of them from the proof.
