---
title: Exercises
---

::: exercise exr:crd-compute {level=1}
Compute each cardinal.

1. $5 + 7$, $5 \cdot 7$, $2^5$ and $5^2$
2. $\aleph_0 + 5$, $\aleph_0 \cdot 5$, $5^{\aleph_0}$ and $\aleph_0^5$
3. $\aleph_1 + \aleph_3$, $\aleph_1 \cdot \aleph_3$ and $\aleph_\omega + \aleph_2$
4. $0^0$, $0^{\aleph_0}$ and $1^{\aleph_1}$
:::

::: exercise exr:crd-familiar-sizes {level=1}
Find the cardinal of each set: $\mathbb{Z}$; $\mathbb{Q} \times \mathbb{Q}$; the set of the finite subsets of $\omega$; $\mathbb{R} \setminus \mathbb{Q}$; the interval $[0, 1]$; the set ${}^{\omega}\omega$ of the sequences of natural numbers; $\mathcal{P}(\mathbb{Q})$.
:::

::: exercise exr:crd-which-cardinals {level=1}
Which of these ordinals are cardinals? For each one that is not, give its cardinal.

$0$, $1$, $100$, $\omega$, $\omega + 1$, $\omega \cdot \omega$, $\omega^\omega$, $\varepsilon_0$, $\omega_1$, $\omega_1 + \omega$, $\omega_1 \cdot 2$, $\omega_2$, $\omega_\omega$.
:::

::: exercise exr:crd-ordinal-or-cardinal {level=1}
For each pair, compute the ordinal of Chapter 5 and the cardinal of this chapter.

1. $\omega + \omega$ and $\aleph_0 + \aleph_0$
2. $1 + \omega$, $\omega + 1$, and $1 + \aleph_0$, $\aleph_0 + 1$
3. $\omega \cdot 2$, $2 \cdot \omega$, and $\aleph_0 \cdot 2$, $2 \cdot \aleph_0$
4. $2^\omega$ and $2^{\aleph_0}$
:::

::: exercise exr:crd-double {level=2}
Let $\kappa$ be an infinite cardinal. Use $\kappa \cdot \kappa = \kappa$, and not @prop:crd-max, to prove that $\kappa + \kappa = \kappa$. Then show that each set of size $\kappa$ is the union of two disjoint sets of size $\kappa$.
:::

::: exercise exr:crd-aleph-zero-n {level=2}
Prove that $\aleph_0^n = \aleph_0$ for each natural number $n \ge 1$, by induction on $n$, with Cantor's pairing function and no use of @thm:crd-hessenberg. Give an explicit bijection from $\omega \times \omega \times \omega$ to $\omega$.
:::

::: exercise exr:crd-plane {level=2}
Prove that $|\mathbb{R} \times \mathbb{R}| = |\mathbb{R}|$ in two ways.

1. With @prop:crd-continuum and the laws of @prop:crd-power-laws.
2. With an explicit bijection from $\mathcal{P}(\omega) \times \mathcal{P}(\omega)$ to $\mathcal{P}(\omega)$.
:::

::: exercise exr:crd-power-laws {level=2}
1. Write out the bijection of part 3 of @prop:crd-power-laws, and prove that it is a bijection.
2. Show that part 4 fails for $\kappa = \lambda = \kappa' = 0$ and $\lambda' = 1$.
3. Show that $(\kappa^\lambda)^\mu$ and $\kappa^{(\lambda^\mu)}$ can differ, with finite cardinals.
:::

::: exercise exr:crd-pairings {level=2 compute=true}
Use the package `examples/F3/pairing`, or compute by hand.

1. Find the places of $(7, 3)$ and of $(3, 7)$ in Cantor's listing and in the canonical order.
2. Find the pairs at places $100$ and $1000$ in each order.
3. Which pairs $(x, y)$ with $x, y \le 4$ have the same place in both orders?
:::

::: exercise exr:crd-hartogs-bound {level=3}
Let $A$ be a set. Without the axiom of choice, give an injection from $h(A)$ into $\mathcal{P}(\mathcal{P}(A \times A))$. Hint: send $\alpha$ to the set of the well-orders $R \subseteq A \times A$ of type $\alpha$.
:::

::: exercise exr:crd-omega-one-square {level=3}
1. Show directly that the canonical order on $\omega_1 \times \omega_1$ has type $\omega_1$: each pair has countably many predecessors.
2. Show that the ordinal product $\omega_1 \cdot \omega_1$ of Chapter 5 is larger than $\omega_1$, and that its cardinal is $\aleph_1$.
:::

::: exercise exr:crd-monotone {level=3}
Prove that the set of the nondecreasing functions from $\mathbb{R}$ to $\mathbb{R}$ has size $\mathfrak{c}$. Use that such a function has at most countably many points of discontinuity, and that it is fixed by its values on $\mathbb{Q}$ and at those points.
:::

::: exercise exr:crd-countable-subsets {level=3}
1. Prove that $\mathbb{R}$ has exactly $\mathfrak{c}$ countable subsets.
2. Prove that $\omega_1$ has exactly $2^{\aleph_0}$ countable subsets.
:::

::: exercise exr:crd-aleph-omega-power {level=3}
Prove that $\aleph_\omega^{\aleph_0} > \aleph_\omega$ by a diagonal argument. Suppose that $(g_\xi)_{\xi < \omega_\omega}$ lists the functions from $\omega$ to $\omega_\omega$. Build a function $h$ from $\omega$ to $\omega_\omega$ such that $h(n)$ differs from $g_\xi(n)$ for each $\xi < \omega_n$.
:::

::: exercise exr:crd-aleph-fixed-point {level=3}
Let $\kappa_0 = \omega$, let $\kappa_{n + 1} = \omega_{\kappa_n}$, and let $\kappa = \sup_n \kappa_n$.

1. Prove that $\aleph_\kappa = \kappa$.
2. Prove that $\kappa$ is the least cardinal with $\aleph_\kappa = \kappa$.
3. Show that a set of size $\kappa$ is the union of countably many sets of smaller size.
:::

::: exercise exr:crd-hessenberg-paper {level=4 source=hessenberg1906}
Read the part of Hessenberg's *Grundbegriffe der Mengenlehre* [@hessenberg1906] that treats the product of an aleph with itself. How does Hessenberg prove that $\aleph_\alpha \cdot \aleph_\alpha = \aleph_\alpha$? Which order on the pairs does he use, and how does it compare with the canonical order of @def:crd-canonical-order and the proof of @thm:crd-hessenberg?
:::

::: exercise exr:crd-hartogs-paper {level=4 source=hartogs1915}
Read Hartogs' paper of 1915 [@hartogs1915]. Hartogs had neither the von Neumann ordinals nor the axiom of replacement. How does he build a well-ordered set that does not inject into a given set? Then prove his second result: if any two sets compare under $\preceq$, then each set has a well-order. Use @thm:crd-hartogs.
:::

::: exercise exr:crd-cantor-1878 {level=4 source=cantor1878}
Read Cantor's paper of 1878 [@cantor1878]. How does it show that a square and a segment have the same power? A proof that interleaves the digits of two reals must deal with the reals that have two expansions. How does the paper deal with this? Compare its result with @prop:crd-continuum and @exr:crd-plane.
:::
