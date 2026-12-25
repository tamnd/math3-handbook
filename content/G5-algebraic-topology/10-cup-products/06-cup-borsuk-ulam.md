---
title: The Borsuk-Ulam theorem
---

At each moment there are two opposite points on the earth with the same temperature and the same pressure. This is the case $n = 2$ of a theorem of Borsuk on maps from $S^n$ to $\mathbb{R}^n$. Its proof uses the fact from Section 10.5 that $\alpha^n \ne 0$ in $H^n(\mathbb{R}P^n; \mathbb{Z}/2)$.

A map $g \colon S^n \to S^m$ is odd if $g(-x) = -g(x)$ for all $x$, so if it commutes with the antipodal maps.

::: theorem thm:cup-borsuk-ulam (The Borsuk-Ulam theorem) {lean="none: Mathlib has no Borsuk-Ulam theorem"}
Let $n \ge 1$.

1. There is no odd map $S^n \to S^{n-1}$.
2. For each map $f \colon S^n \to \mathbb{R}^n$ there is a point $x$ with $f(x) = f(-x)$.
:::

The name **Borsuk-Ulam theorem** refers to part 2, which follows from part 1. In @fig:cup-borsuk-ulam the map is the pair of temperature and pressure on the sphere.

::: figure fig:cup-borsuk-ulam {fig=g5-cup-borsuk-ulam width=0.9}
A map $f \colon S^2 \to \mathbb{R}^2$ and a pair of antipodal points $x$ and $-x$ with $f(x) = f(-x)$. The two curves on the sphere are the sets where the first and the second coordinate of $f(x) - f(-x)$ vanish. Both are symmetric under $x \mapsto -x$, and they meet in such a pair.
:::

## The induced map of projective spaces

For $k \ge 1$ let $\pi \colon S^k \to \mathbb{R}P^k$ be the quotient map, a covering of degree $2$. Let $\alpha_k$ generate $H^1(\mathbb{R}P^k; \mathbb{Z}/2) \cong \mathbb{Z}/2$. By @prop:coh-h1-hom it is a nonzero homomorphism $\pi_1(\mathbb{R}P^k) \to \mathbb{Z}/2$. By @prop:covr-injective and @prop:covr-sheets, the loops whose lifts to $S^k$ are closed form a subgroup of index $2$. The function that is $0$ on this subgroup and $1$ off it is a nonzero homomorphism, and it is the only one. So
$$ \alpha_k (\ell) = \begin{cases} 0 & \text{if the lift of } \ell \text{ to } S^k \text{ is a closed loop,} \\ 1 & \text{if it runs from a point to its antipode.} \end{cases} $$ {#eq:cup-alpha-loop}

::: lemma lem:cup-odd-map (Odd maps preserve the class of degree one) {lean="none: the statement uses singular cohomology, which Mathlib does not have"}
Let $g \colon S^n \to S^m$ be odd, with $n, m \ge 1$. Then $g$ induces a map $\bar{g} \colon \mathbb{R}P^n \to \mathbb{R}P^m$ with $\bar{g} \pi = \pi g$, and $\bar{g}^* \alpha_m = \alpha_n$.
:::

::: proof
The map $\pi g$ takes the same value at $x$ and $-x$, so it factors through the quotient $\mathbb{R}P^n$. Let $\omega$ be a path in $S^n$ from $x$ to $-x$. Its image $\pi \omega$ is a loop with $\alpha_n(\pi \omega) = 1$. The loop $\bar{g} \pi \omega = \pi g \omega$ has the lift $g \omega$, which runs from $g(x)$ to $g(-x) = -g(x)$. So $\bar{g}^* \alpha_m$ is $1$ on $\pi \omega$, and by @eq:cup-alpha-loop it is $\alpha_n$.
:::

::: proof (Proof of @thm:cup-borsuk-ulam)
*Part 1.* For $n = 1$, an odd map $S^1 \to S^0 = \{ \pm 1 \}$ takes both values, but $S^1$ is connected. Let $n \ge 2$, and let $g \colon S^n \to S^{n-1}$ be odd. By @lem:cup-odd-map, $\bar{g}^* \alpha_{n-1} = \alpha_n$. Then
$$ \alpha_n^{\, n} = \bar{g}^* (\alpha_{n-1}^{\, n}) = 0 , $$
since $\alpha_{n-1}^{\, n}$ lies in $H^n(\mathbb{R}P^{n-1}; \mathbb{Z}/2) = 0$. This contradicts @thm:cup-projective.

*Part 2.* Suppose $f(x) \ne f(-x)$ for all $x$. Then
$$ g(x) = \frac{f(x) - f(-x)}{| f(x) - f(-x) |} $$
is a map $S^n \to S^{n-1}$, and $g(-x) = -g(x)$. This contradicts part 1.
:::

For $n = 1$ part 2 follows from the intermediate value theorem applied to $f(x) - f(-x)$, and for $n = 2$ it is @thm:fgrp-borsuk-ulam-two. By part 2, no subset of $\mathbb{R}^n$ is homeomorphic to $S^n$.

## The ham sandwich theorem

Let $A \subseteq \mathbb{R}^n$ be a bounded Lebesgue measurable set. An affine hyperplane $L$ cuts $A$ in halves if the two closed half-spaces with the boundary $L$ meet $A$ in sets of the same volume.

::: corollary cor:cup-ham-sandwich (The ham sandwich theorem) {lean="none: the proof needs the Borsuk-Ulam theorem, which Mathlib does not have"}
Let $A_1, \ldots, A_n$ be bounded measurable sets in $\mathbb{R}^n$. Then one affine hyperplane cuts each $A_i$ in halves.
:::

::: proof
For $u = (u_0, u') \in S^n \subseteq \mathbb{R} \times \mathbb{R}^n$ let $S_u = \{ x \in \mathbb{R}^n : u' \cdot x \le u_0 \}$, and let
$$ f(u) = \big( \operatorname{vol}(A_1 \cap S_u), \ldots, \operatorname{vol}(A_n \cap S_u) \big) \in \mathbb{R}^n . $$
The map $f$ is continuous (@exr:cup-ham-sandwich). By @thm:cup-borsuk-ulam there is a $u$ with $f(u) = f(-u)$. If $u' \ne 0$, then $S_u$ and $S_{-u} = \{ u' \cdot x \ge u_0 \}$ are the two closed half-spaces of the hyperplane $u' \cdot x = u_0$. A hyperplane has volume $0$, so each $A_i$ meets each half-space in half of its volume. If $u' = 0$, then $u = (\pm 1, 0)$, and one of $S_u$, $S_{-u}$ is $\mathbb{R}^n$ and the other is empty. Then $f(u) = f(-u)$ forces each $\operatorname{vol}(A_i) = 0$, and each hyperplane cuts all the $A_i$ in halves.
:::

For $n = 3$ the sets are two slices of bread and a slice of ham, and one cut of a knife halves all three (@fig:cup-ham-sandwich). For $n = 2$ two regions of the plane are halved by one line.

::: figure fig:cup-ham-sandwich {fig=g5-cup-ham-sandwich width=0.85}
Three solids in space and one plane that cuts each of them into two parts of the same volume. The plane comes from a point $u \in S^3$ with $f(u) = f(-u)$.
:::

::: check chk:cup-borsuk-ulam
1. Find all points $x \in S^1$ with $f(x) = f(-x)$ for $f(x, y) = x^2 + y$.
2. Give an odd map $S^{n-1} \to S^n$. Why does it not contradict @thm:cup-borsuk-ulam?
3. Is there a map $f \colon S^2 \to \mathbb{R}^3$ with $f(x) \ne f(-x)$ for all $x$?
:::
