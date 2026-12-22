---
title: Exercises
---

As in the text, $X$ is a compact Riemann surface of genus $g$ and $K$ a canonical divisor on $X$.

::: exercise exr:rroc-sphere-spaces {level=1}
Use @thm:rroc-riemann-roch to show that $l(D) = \max(0, \deg D + 1)$ for every divisor $D$ on $\mathbb{P}^1$.
:::

::: exercise exr:rroc-torus-terms {level=1}
Let $X = \mathbb{C}/\Lambda$. Find $l(K)$, $h^1(0)$, $h^1([0])$ and $h^1(-[0])$.
:::

::: exercise exr:rroc-sphere-gaps {level=1}
Let $a \in \mathbb{C}$. Find a basis of $L(n [a])$ on $\mathbb{P}^1$ for $n \geq 0$. Deduce from @def:rroc-gap that there is no gap at $[a]$.
:::

::: exercise exr:rroc-h1-sphere {level=1}
1. Find $h^1(n \infty)$ on $\mathbb{P}^1$ for every integer $n$.
2. Let $D = -3 [0]$ on $\mathbb{P}^1$. Find a basis of $\Omega(D)$ and families in $\mathcal{R}$ that represent the dual basis of $H^1(D)$.
:::

::: exercise exr:rroc-base-points {level=2}
1. Deduce $l(D) = \deg D + 1 - g$ for $\deg D > 2g - 2$ from @thm:rroc-riemann-roch.
2. Let $\deg D = 2g - 1$ and $p \in X$. Show that $p$ is a base point of $|D|$ if and only if $D \sim K + p$. Assume $g \geq 1$.
3. Deduce that the bound $2g$ in part 2 of @prop:rroc-large-degree cannot be lowered for $g \geq 1$.
:::

::: exercise exr:rroc-genus-one-degree-two {level=2}
Let $g = 1$ and $p, q \in X$.

1. Show that $X$ has a meromorphic function of degree $2$ whose poles are $p$ and $q$, or a double pole at $p$ if $p = q$.
2. How many ramification points has such a function?
:::

::: exercise exr:rroc-degree-one {level=2}
Let $f$ be a meromorphic function on $X$ with exactly one pole $p$, of order $1$. Show that $g = 0$ by comparing $l(np)$ with $\deg (np) + 1 - g$ for large $n$. Do not use @cor:brc-simple-pole.
:::

::: exercise exr:rroc-gaps-seven {level=2}
Let $X$ be the surface $y^2 = x^7 - 1$.

1. Find the gaps and the weight at $\infty$ from the pole orders of $x$ and $y$.
2. Find for each gap $n$ at $\infty$ a holomorphic differential of order $n - 1$ at $\infty$.
3. Find the gaps at $(1, 0)$, and the gaps at $(0, i)$.
:::

::: exercise exr:rroc-genus-two-pairs {level=2}
Let $g = 2$ and $p, q \in X$.

1. Show that $l(p + q) = 2$ if $p + q$ is a canonical divisor, and $l(p + q) = 1$ otherwise.
2. For $y^2 = x^5 - 1$ describe all pairs $p, q$ of the first kind.
:::

::: exercise exr:rroc-torus-principal-parts {level=2}
Let $a_1, \dots, a_k$ be different points of $\mathbb{C}/\Lambda$ and $c_1, \dots, c_k \in \mathbb{C}$.

1. Show that there is an elliptic function with the principal parts $c_i/(z - a_i)$ and no other poles if and only if $c_1 + \dots + c_k = 0$.
2. Let $a \in \mathbb{C}$ with $2a \notin \Lambda$. Find the poles and the principal parts of
$$ \frac{\wp'(z) + \wp'(a)}{\wp(z) - \wp(a)} . $$
:::

::: exercise exr:rroc-exact-sequence {level=3}
Let $D \leq E$ be divisors on $X$.

1. Show that the natural maps in the sequence
$$ 0 \to L(D) \to L(E) \to \mathcal{R}(E)/\mathcal{R}(D) \to H^1(D) \to H^1(E) \to 0 $$
are well defined, and that the sequence is exact: the image of each map is the kernel of the next.
2. Deduce @thm:rroc-first-form from this sequence and from $h^1(0) = g$.
:::

::: exercise exr:rroc-period-proof {level=3}
This is a second proof of @thm:rroc-riemann-roch for an effective divisor $D$. It does not use $H^1(D)$. Let $\tilde\sigma$ and $W(D)$ be as in Section 6.2.

1. Let $\beta = \theta_1 + \bar\theta_2$ with $\theta_1, \theta_2 \in \Omega(X)$, and suppose that $\int_X \tilde\sigma \wedge \beta = 0$ for all $\sigma \in W(D)$. Show that $\theta_2 = 0$.
2. For $\theta \in \Omega(X)$ and $\sigma \in W(D)$ with primitives $G_i$ near the points $p_i$ show that $\int_X \tilde\sigma \wedge \theta = 2 \pi i \sum_i \operatorname{Res}_{p_i} (G_i \theta)$.
3. Deduce that the image of $W(D)$ in $H^1(X; \mathbb{C})$ has the codimension $\dim \Omega(D)$, and prove the theorem.
:::

::: exercise exr:rroc-genus-two-equation {level=3}
Let $g = 2$, and let $p$ be a Weierstrass point of $X$.

1. Show that there are $x \in L(2p)$ and $y \in L(5p)$ with poles of order $2$ and $5$ and with $y^2 = h(x)$ for a polynomial $h$ of degree $5$. Count functions in $L(10p)$.
2. Show that $h$ has distinct roots.
3. Show that $X$ is biholomorphic to the compact surface $y^2 = h(x)$.
:::

::: exercise exr:rroc-clifford-cases {level=3}
Let $g \geq 2$.

1. Show that $l(D) \leq \frac{1}{2} \deg D + 1$ for each $D$ with $0 \leq \deg D \leq 2g - 2$, also if $l(K - D) = 0$.
2. Let $p$ be a ramification point of a holomorphic map $X \to \mathbb{P}^1$ of degree $2$. Show that $l(2kp) = k + 1$ for $0 \leq k \leq g - 1$.
3. Show that $X$ is hyperelliptic if and only if there is a divisor $D$ on $X$ with $\deg D = 2$ and $l(D) = 2$.
4. Show that a smooth plane quartic is not hyperelliptic. Compare the weights.
:::

::: exercise exr:rroc-weil {level=4 source=weil1938}
Weil proved the theorem without integrals and residues. In this exercise use @thm:rroc-first-form, but not Section 6.4 except @lem:rroc-functionals. Let $\mathcal{W}$ be the set of the linear maps $\varphi \colon \mathcal{R} \to \mathbb{C}$ that are $0$ on $\mathcal{M}(X)$ and on $\mathcal{R}(D)$ for some divisor $D$, which may depend on $\varphi$.

1. Show that $\mathcal{W}$ is a vector space of dimension $1$ over the field $\mathcal{M}(X)$, with $(f \varphi)(r) = \varphi(f r)$.
2. Let $\varphi \in \mathcal{W}$ be nonzero, and suppose that $\varphi = 0$ on $\mathcal{R}(D)$. Show that $l(D) \leq g$, and deduce that $\deg D \leq 2g - 1$.
3. Show that among these $D$ there is a largest one. Call it $\operatorname{div} \varphi$, and show that $\operatorname{div}(f \varphi) = \operatorname{div} f + \operatorname{div} \varphi$ for $f \neq 0$.
4. Let $W = \operatorname{div} \varphi$. Show that $h^1(D) = l(W - D)$ for each divisor $D$, and that $l(W) = g$ and $\deg W = 2g - 2$.
:::

::: exercise exr:rroc-brill-noether {level=4 source=brillnoether1874}
Brill and Noether studied groups of points on a plane curve that other curves cut out. Let $D = p_1 + \dots + p_d$ with different points, let $\omega_1, \dots, \omega_g$ be a basis of $\Omega(X)$ with $g \geq 1$, let $\omega_j = h_{ij} \, dz_i$ near $p_i$, and let $B$ be the matrix of the numbers $h_{ij}(p_i)$.

1. Show that $l(D) = d + 1 - \operatorname{rank} B$, so that the bound of @exr:divl-brill-noether is an equality.
2. Let $D + D' \sim K$. Prove the reciprocity $l(D) - l(D') = \frac{1}{2} (\deg D - \deg D')$.
3. Let $C$ be a smooth plane quartic. Find $l(D)$ for three different points of $C$ that lie on a line, for three that do not, and for the four points of a line that is not tangent to $C$.
:::

::: exercise exr:rroc-compute {level=2 compute=true}
Use the Go package `riemannroch`, or a program of your own after @alg:rroc-table.

1. Tabulate $l(n \infty)$ on $y^2 = x^{2g + 1} - 1$ for $1 \leq g \leq 4$ and $0 \leq n \leq 4g$, and check the theorem in each row.
2. Read off the gaps, and compare them with $1, 3, \dots, 2g - 1$.
3. For $g = 4$ find the largest value of $l(n \infty) - (n + 1 - g)$ and the first $n$ at which it is $0$.
:::

::: exercise exr:rroc-lean-count {level=2 lean=true}
On $y^2 = x^5 - 1$ the monomials $x^i y^j$ with $j \leq 1$ and $2i + 5j \leq 10$ form a basis of $L(10 \infty)$. Prove in Lean that there are $9 = 10 + 1 - 2$ of them.

```lean
import Mathlib.Data.Finset.Prod

example : ((Finset.range 6 ×ˢ Finset.range 2).filter
    (fun p => 2 * p.1 + 5 * p.2 ≤ 10)).card = 9 := by
  sorry
```
:::
