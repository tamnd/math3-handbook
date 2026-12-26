---
title: "The Riemann hypothesis: what is known"
---

@fig:anrh-opening shows the first 30 zeros of the zeta function in the critical strip. All of them lie on the middle line. Riemann wrote in 1859 that this is probably true for all zeros [@riemann1859]. It has no refereed proof as of December 2026, and nobody has found a zero that is not on the line.

::: figure fig:anrh-opening {fig=t3-anrh-opening width=0.95}
The strip $0 < \sigma < 1$, drawn with $t$ to the right. Dots: the zeros $\frac12 \pm i\gamma$ for the first 30 heights $\gamma$, up to $\gamma_{30} = 101.3179$. Squares: four symmetric points as an example. A zero off the line would come with three others in this way.
:::

Infinitely many zeros lie on the line, and few can be far from it. This chapter proves both statements and shows what they say about primes. It also explains how a computer proves that no zero up to a height was missed.

## Goals

After this chapter you can:

- translate the Riemann hypothesis into statements about $\mu(n)$, primes and least common multiples;
- prove that $\zeta(s)$ has infinitely many zeros with the real part $\frac12$;
- count zeros off the line with Littlewood's lemma, and use the count for primes in short intervals;
- derive the Lindelöf hypothesis from the Riemann hypothesis;
- prove with a computer that a list of zeros is complete;
- say for each main result whether it is proved, conjectured or conditional.

## Prerequisites

You need the zeta function in the critical strip (Chapter 2), @thm:anxf-riemann-von-mangoldt, the explicit formula (@thm:anxf-explicit), Littlewood's zero-free region (@thm:anex-littlewood) and the mean value theorem (@thm:anls-mean-value). From complex analysis we use the maximum principle (@cor:cif-maximum-boundary) and Jensen's formula (@thm:ent-jensen).

As before, $\operatorname{li}(x) = \int_2^x \frac{dt}{\log t}$, and $\rho = \beta_\rho + i\gamma_\rho$ is a nontrivial zero, counted with its order. The letter $\varepsilon$ is any positive number, and constants may depend on it.
