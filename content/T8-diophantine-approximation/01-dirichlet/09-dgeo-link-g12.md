---
title: "Link: approximation and the space of lattices"
---

This section is for the readers of G12 Lie Groups. The later chapters do not depend on it. The approximation properties of $A$ are visible when a group of diagonal matrices moves the lattice $\Lambda_A$.

## Approximation and the space of lattices {#sec:dgeo-link-lattices link=G12}

Let $N = m + n$. The space $X_N$ of all lattices of covolume $1$ in $\mathbb{R}^N$ is the quotient $SL(N, \mathbb{R})/SL(N, \mathbb{Z})$ (G12, @def:mahl-space-of-lattices). For a real $n \times m$ matrix $A$ the lattice $\Lambda_A$ of @eq:dgeo-lattice-of-system is a point of $X_N$. For $t \geq 0$ let $g_t$ be the linear map $g_t(x, y) = (e^{-nt}x, e^{mt}y)$ of $\mathbb{R}^m \times \mathbb{R}^n$. Its determinant is $1$, so it moves the points of $X_N$.

::: theorem thm:dgeo-dani (Dani's correspondence) {lean="none: Mathlib has neither the space of lattices nor Mahler's criterion"}
A real $n \times m$ matrix $A$ is badly approximable if and only if the orbit $\{ g_t\Lambda_A : t \geq 0 \}$ has a compact closure in $X_N$.
:::

::: proof
Put $T = e^t$. A nonzero vector of $\Lambda_A$ is $(q, Aq - p)$ with $(q, p) \neq (0, 0)$, and its image under $g_t$ is $(T^{-n}q, T^m(Aq - p))$. So by @lem:dgeo-bad-box $A$ is badly approximable if and only if there is $\delta > 0$ with $|v|_\infty \geq \delta$ for all nonzero $v \in g_t\Lambda_A$ and all $t \geq 0$. As $|v|_\infty \leq |v|_2 \leq \sqrt N\,|v|_\infty$, we can use the length here. By Mahler's criterion (G12, @thm:mahl-mahler) this is the same as a compact closure.
:::

G12, @thm:mahl-dani treats $m = n = 1$ and gives the exact constant. Dani proved the general case [@dani1985].

::: check chk:dgeo-link-lattices
1. Let $m = n = 1$ and $A = 0$. Which vector of $g_t\Lambda_A$ tends to $0$?
2. Which result of this chapter says that the orbit of $\Lambda_A$ is bounded if and only if the orbit of $\Lambda_{A^{\mathsf T}}$ is bounded?
:::
