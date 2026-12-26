---
title: The Bombieri-Vinogradov theorem
---

There are 78498 primes up to $x = 10^6$. For a modulus $q$ they share $\varphi(q)$ classes, and each class should get about $\frac{\operatorname{li}(x)}{\varphi(q)}$ of them. One class is the worst. @fig:anbv-opening shows its error for each $q \le 300$.

::: figure fig:anbv-opening {fig=t3-anbv-opening width=0.98}
Dots: the largest error $|\pi(x; q, a) - \frac{\operatorname{li}(x)}{\varphi(q)}|$ over the classes $a$ prime to $q$, for $x = 10^6$ and each $q \le 300$. Small dashes: the marks $\frac{\sqrt x}{\varphi(q)}$ below 180.
:::

All these errors are small, and the generalized Riemann hypothesis says that they always are. The hypothesis has no refereed proof as of December 2026, not even for a single modulus. A preprint of OpenAI, dated December 11, 2026, claims it for all moduli [@openai2026da]. It is not refereed at the time of writing, and this chapter does not use it. This chapter proves that the errors are small on average over the moduli. The sum of the largest errors for all $q$ up to nearly $\sqrt x$ is smaller than $x$ by a factor of any fixed power of $\log x$. In many applications this does the work of the hypothesis.

## Goals

After this chapter you can:

- move the error in a class to primitive characters, and say what each step costs;
- prove the mean value theorem for $\psi(y, \chi)$ from Vaughan's identity and the large sieve;
- prove the Bombieri-Vinogradov theorem, and name the one step whose proof gives no way to compute the constant;
- find the mean square of the errors for moduli up to $x$, and the mean number of divisors of $p - 1$;
- say what a level of distribution is, and compute the errors for all moduli up to $Q$.

## Prerequisites

The chapter joins three tools: Vaughan's identity (@thm:anex-vaughan), the bilinear large sieve with a maximum (@thm:anls-bilinear) and the theorem of Siegel and Walfisz (@thm:ansg-siegel-walfisz). We also use primitive characters (@thm:anch-primitive), the inequality of Pólya and Vinogradov (@thm:anch-polya-vinogradov) and the inequality of Brun and Titchmarsh (@thm:anls-brun-titchmarsh).

As in Chapter 8, $\operatorname{li}(x) = \int_2^x \frac{dt}{\log t}$. The sum $\sum^*_{\chi \bmod q}$ runs over the primitive characters modulo $q$. In this chapter $C$ without an index is the number $\frac{\zeta(2)\zeta(3)}{\zeta(6)} = 1.9436\ldots$ of @lem:anbv-phi-sum.
