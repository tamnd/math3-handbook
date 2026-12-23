---
title: Riemann's inequality
---

Section 4.7 found functions by counting differentials. We repeat the count and keep track of what is lost.

## Differentials with zero residues

Let $D = \sum_{i} n_i \, p_i$ be an effective divisor on $X$, with different points $p_i$ and $n_i \geq 1$. Let $W(D)$ be the set of the meromorphic differentials $\sigma$ on $X$ that are holomorphic outside the $p_i$ and satisfy two conditions at each $p_i$. The residue is $0$, and $\sigma$ has no pole or a pole of order at most $n_i + 1$. The differential $0$ belongs to $W(D)$. For $D = 0$ this is $\Omega(X)$. If $f \in L(D)$, then $df \in W(D)$, since the derivative of $z^{-n}$ is $-n z^{-n - 1}$ and an exact differential has no residue.

Each $\sigma \in W(D)$ has a class in $H^1(X; \mathbb{C})$. As in @eq:hodg-smooth-representative, let $G_i$ be a primitive of $\sigma$ near $p_i$ and $\chi_i$ a cutoff function that is $1$ near $p_i$. Then $\tilde\sigma = \sigma - \sum_i d(\chi_i G_i)$ is smooth and closed on $X$, and the class $[\tilde\sigma]$ depends only on $\sigma$. Its periods are the integrals of $\sigma$ along cycles that avoid the $p_i$.

::: lemma lem:rroc-second-kind (Counting differentials) {lean="none: the proof needs differentials with given singularities and the count of harmonic differentials, which Mathlib does not have"}
Let $D \geq 0$.

1. $\dim W(D) = \deg D + g$.
2. The map $d \colon L(D) \to W(D)$ is linear with kernel $\mathbb{C}$, and its image is the kernel of the map $W(D) \to H^1(X; \mathbb{C})$, $\sigma \mapsto [\tilde\sigma]$.
:::

::: proof
1. For $1 \leq m \leq n_i$ let $\sigma_{i, m}$ be a differential whose only pole is $p_i$, with the principal part $dz_i/z_i^{m + 1}$ in a chart $z_i$ centred at $p_i$ (@thm:hodg-singularities). Let $\sigma \in W(D)$. Its principal part at $p_i$ is a combination of the $dz_i/z_i^{m + 1}$ with $1 \leq m \leq n_i$, since the residue is $0$. So $\sigma - \sum c_{i, m} \sigma_{i, m}$ is holomorphic on $X$ for exactly one choice of the numbers $c_{i, m}$. Hence the $\deg D$ differentials $\sigma_{i, m}$ and a basis of $\Omega(X)$ form a basis of $W(D)$. Now $\dim \Omega(X) = g$ by @thm:hodg-dimension.
2. The kernel of $d$ consists of the constants. If $\sigma = df$ with $f \in L(D)$, we may take $G_i = f$ near $p_i$. Then $\tilde\sigma = d(f - \sum_i \chi_i G_i)$, and the function in brackets is smooth on $X$, since it is $0$ near each $p_i$. So $[\tilde\sigma] = 0$. Conversely, if $[\tilde\sigma] = 0$, then $\sigma = df$ with $f \in L(D)$, by the last step in the proof of @thm:hodg-functions-exist.
:::

::: theorem thm:rroc-riemann-inequality (Riemann's inequality) {lean="none: the proof needs the meromorphic functions that the Hodge decomposition gives, and the genus, and Mathlib has neither"}
Let $D$ be an effective divisor on a compact Riemann surface $X$ of genus $g$. Then **Riemann's inequality**
$$ l(D) \geq \deg D + 1 - g $$ {#eq:rroc-riemann-inequality}
holds. More exactly, if $r(D)$ is the rank of the map $W(D) \to H^1(X; \mathbb{C})$, then
$$ l(D) = \deg D + 1 - g + (2g - r(D)) . $$ {#eq:rroc-inequality-rank}
:::

::: proof
By part 2 of @lem:rroc-second-kind, $l(D) - 1$ is the dimension of the kernel of a linear map from $W(D)$. By part 1 it is $\deg D + g - r(D)$. This is @eq:rroc-inequality-rank. By @thm:hodg-dimension, $\dim H^1(X; \mathbb{C}) = 2g$, so $r(D) \leq 2g$.
:::

The proof needs $D \geq 0$, because $W(D)$ was defined only then. The inequality holds for every divisor, and Section 6.3 proves this. Until then we use it only for effective divisors.

::: example ex:rroc-torus-rank (The rank on a torus)
Let $X = \mathbb{C}/\Lambda$ and $D = n [0]$. The space $W(0)$ is spanned by $dz$, whose periods are the elements of $\Lambda$, not all $0$. So $r(0) = 1$, and @eq:rroc-inequality-rank gives $l(0) = 0 + 1 - 1 + (2 - 1) = 1$. For $n \geq 1$ the space $W(n [0])$ has the basis $dz, \wp \, dz, \wp' \, dz, \dots, \wp^{(n - 1)} \, dz$. The differentials $\wp^{(k)} \, dz = d \wp^{(k - 1)}$ with $k \geq 1$ have the class $0$. No combination $a \, dz + b \wp \, dz$ with $(a, b) \neq (0, 0)$ is exact, because its primitive would be a function with exactly one simple pole, or a nonconstant function without poles. So $r(n [0]) = 2$ for $n \geq 1$, and $l(n [0]) = n$.
:::

## The excess never grows

If $D \leq E$ are effective, then $W(D) \subseteq W(E)$, so $r(D) \leq r(E)$. So the excess $2g - r(D)$ of @eq:rroc-excess never grows when points are added. For a point $p$ the numbers
$$ l(n p) - (n + 1 - g) , \qquad n = 0, 1, 2, \dots $$
form a sequence of integers that never increases and is never negative. It begins with $l(0) - (1 - g) = g$, so it is constant for large $n$. In the tables of Section 6.1 the final value is $0$, that is, $l(np) = n + 1 - g$ for large $n$. Equivalently, for large $n$ the differentials in $W(n p)$ have all possible periods. We do not know yet that this holds on every surface. It follows from the Riemann-Roch theorem, as @prop:rroc-large-degree shows, and $n \geq 2g - 1$ is enough.

::: check chk:rroc-inequality
1. On $y^2 = x^5 - 1$ use the table of Section 6.1 to find $r(n \infty)$ for $n = 0, 1, 2, 3, 4$.
2. Let $g \geq 1$ and $p \in X$. Show that $r(p) = r(0) + 1$. Use that $l(p) = 1$ by @cor:brc-simple-pole.
3. On $\mathbb{P}^1$ find $W(D)$ for $D = 2 [0]$, and check part 1 of @lem:rroc-second-kind.
:::
