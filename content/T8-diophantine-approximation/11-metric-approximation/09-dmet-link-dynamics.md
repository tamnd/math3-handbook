---
title: "Link: digits and orbits"
---

This section is for the readers of N16 Ergodic Theory. Nothing else in this volume depends on it.

## Digits and orbits {#sec:dmet-link-digits link=N16}

Write $\xi = [0; a_1, a_2, \dots]$ as a continued fraction. A large partial quotient $a_{k+1}$ means a good approximation by the convergent $\frac{p_k}{q_k}$, because the error is between $\frac1{(a_{k+1}+2)q_k^2}$ and $\frac1{a_{k+1}q_k^2}$ (T1, @thm:cfr-error). The Gauss map takes away the first partial quotient. So the metric theory of approximation is the theory of the visits of an orbit of this map to the points near $0$.

N16 goes this way. The Gauss map has an invariant measure and is ergodic (N16, @thm:gkm-ergodic). For numbers $b_k \geq 1$ almost every $\xi$ has $a_k \geq b_k$ infinitely often exactly if $\sum\frac1{b_k} = \infty$ (N16, @thm:gkm-borel-bernstein). This gives a second proof of @cor:dmet-khinchin if $q\psi(q)$ does not increase (N16, @thm:gkm-khinchin-approx). It also shows that almost no number has bounded partial quotients (N16, @prop:gkm-badly-approximable).

The digits need a regular $\psi$: they do not say if a denominator $q_k$ lies in a given set. The sets $A_q$ of this chapter allow every $\psi$.

For systems of forms the orbits lie in the space of lattices. Chapter 1 shows that $A$ is badly approximable exactly if the orbit of its lattice is bounded (@thm:dgeo-dani). In this language @thm:dmet-groshev says how far almost every orbit goes to infinity. For one number, @thm:dmet-bad-winning and @thm:dmet-winning-dimension say that the points with a bounded orbit form a set of dimension $1$. Littlewood's conjecture says that certain orbits of the group of diagonal matrices are not bounded. The volume X8 Homogeneous Dynamics will treat these flows.

::: check chk:dmet-link-dynamics
1. Let $\psi(q) = \frac1{q\log q}$. Which size of $a_{k+1}$ gives $\lvert\xi - \frac{p_k}{q_k}\rvert < \frac{\psi(q_k)}{q_k}$ for sure?
2. Why can the digits not see the function $\psi$ with $\psi(q) = \frac1{100q}$ at the primes and $0$ elsewhere, in the simple way of the first answer?
:::
