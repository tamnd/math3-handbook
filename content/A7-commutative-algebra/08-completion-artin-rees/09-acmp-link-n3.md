---
title: "Link: completion of metric spaces"
---

N3 completes a metric space by adding the limits of its Cauchy sequences. A reader who knows N3 can see that this chapter does the same, for a distance that comes from an ideal. The other sections do not depend on this one.

## The distance of an ideal {#sec:acmp-link-n3-distance link=N3}

Let $M$ be an $A$-module with $\bigcap_n I^nM = 0$. For $x \neq y$ there is a largest $n \ge 0$ with $x - y \in I^nM$. Put
$$ d(x, y) = 2^{-n} \quad \text{for } x - y \in I^nM , \; x - y \notin I^{n+1}M , \qquad d(x, x) = 0 . $$ {#eq:acmp-distance}
When $x - y \notin IM$ we have $n = 0$ and $d(x, y) = 1$, since $I^0M = M$. If $x - y \in I^mM$ and $y - z \in I^nM$, then $x - z \in I^{\min(m, n)}M$. So $d(x, z) \le \max(d(x, y), d(y, z))$, and $d$ is an ultrametric (@def:ms-ultrametric). If the intersection is not $0$, put $d(x, y) = 0$ when $x - y$ lies in it. Then different points can have the distance $0$, and $d$ is only a pseudometric.

The closed ball of radius $2^{-n}$ about $x$ is the coset $x + I^nM$, so $d$ gives the $I$-adic topology. For $\mathbb{Z}$ and $I = (5)$ the balls form the tree of @fig:acmp-metric. The distance is $2^{-n}$, where the 5-adic distance of N3 (@def:ms-p-adic) is $5^{-n}$. Both have the same balls and the same Cauchy sequences. Any base greater than $1$ in place of $2$ gives the same balls.

::: figure fig:acmp-metric {fig=a7-acmp-metric width=0.85}
The distance on $\mathbb{Z}$ from $I = (5)$ as a tree, with some integers as leaves. The distance of two leaves depends on the floor where their paths meet. Two integers in the same class modulo $25$ have the distance at most $1/4$.
:::

A sequence $(m_n)$ in $M$ is a Cauchy sequence (@def:cmpl-cauchy) when for each $n$ all late terms agree modulo $I^nM$. So it has a class $x_n \in M/I^nM$ for each $n$, and $(x_n)$ is an element of $\hat{M}$. Conversely, for an element $(x_n)$ of $\hat{M}$, any $m_n \in M$ in the classes $x_n$ form a Cauchy sequence. Two Cauchy sequences have the same limit in the completion of N3 (@def:cmpl-completion) exactly when they give the same $(x_n)$. So the completion of the metric space $M$ is the module $\hat{M}$. Its distance is @eq:acmp-distance with the kernel of $\hat{M} \to M/I^nM$ in place of $I^nM$. Under this distance $\hat{M}$ is always a complete metric space. It is the $I$-adic distance of $\hat{M}$ when $I$ is finitely generated, by @prop:acmp-complete.

For $\mathbb{Z}$ and $(p)$ we get the ring $\mathbb{Z}_p$ of N3 (@def:cmpl-p-adic-numbers). There @prop:cmpl-hensel-five found the root of $x^2 + 1$ in $\mathbb{Z}_5$ by the steps of @sec:acmp-opening. The lifting modulo $p^n$, one digit in each step, is @thm:zn-hensel in T1.
