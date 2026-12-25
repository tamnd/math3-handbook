---
title: "Link: number fields"
---

This section is for the readers of T2. The later chapters do not depend on it.

## Ideals in place of integers {#sec:ands-t2-link link=T2}

T2 studies number fields such as $K = \mathbb{Q}(i)$. There the ideals take the place of the positive integers, and each ideal $\mathfrak a$ has a norm $N\mathfrak a$, which is a positive integer. If $a_n$ is the number of ideals with the norm $n$, then the Dedekind zeta function $\zeta_K(s) = \sum a_n n^{-s}$ (@def:dzet-zeta) is a Dirichlet series in the sense of this chapter. Ideals have one factorization into prime ideals, so $\zeta_K$ has an Euler product (@prop:dzet-euler).

For $\mathbb{Q}(i)$ each ideal has one generator, up to the four units. So $a_n = \frac14 r_2(n)$, and @ex:ands-two-squares counts ideals: up to the norm $x$ there are $\frac\pi4 x + O(\sqrt x)$. For $x = 10^6$ we get $\frac14 (3\,141\,549 - 1) = 785\,387$, and $\frac\pi4 x = 785\,398.2$. For $\mathbb{Q}(\sqrt{-5})$ not every ideal has one generator. Here $a_n = \sum_{d \mid n} \chi(d)$ with a function $\chi$ of period 20. It is $1$ at $1, 3, 7, 9$, it is $-1$ at $11, 13, 17, 19$, and it is 0 otherwise. The hyperbola method finds 1 404 984 ideals up to $10^6$.

T2 has the general theorem: the number is $h_K \kappa_K x + O(x^{1 - 1/n})$ for a field of degree $n$ (@thm:dzet-ideal-count). For $\mathbb{Q}(\sqrt{-5})$ the class number is $h_K = 2$, and $\kappa_K = \frac{\pi}{\sqrt{20}}$. So the main term at $10^6$ is 1 404 963. The coefficients $a_n$ are $\ge 0$, so by @thm:ands-landau the series has its abscissa at the pole $s = 1$ of $\zeta_K$.
