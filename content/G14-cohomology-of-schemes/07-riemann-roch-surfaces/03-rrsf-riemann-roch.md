---
title: The theorem of Riemann and Roch
---

## The theorem

Let $X$ be a surface and $K$ a *canonical divisor*, so $\mathcal{O}_X(K) \cong \omega_X$ (@def:smo-canonical). We write $h^i(D)$ for $\dim_k H^i(X, \mathcal{O}_X(D))$ and $\chi(D)$ for $\chi(\mathcal{O}_X(D))$. Duality (@cor:sdua-smooth) says $h^i(D) = h^{2-i}(K - D)$, so $\chi(D) = \chi(K - D)$.

The next statement is the **Riemann-Roch theorem for surfaces**.

::: theorem thm:rrsf-riemann-roch (Riemann-Roch for surfaces) {lean="none: Mathlib has no canonical sheaf of a scheme"}
For each divisor $D$ on a surface $X$ we have
$$ h^0(D) - h^1(D) + h^0(K - D) = \chi(D) = \tfrac{1}{2} D \cdot (D - K) + \chi(\mathcal{O}_X) . $$ {#eq:rrsf-riemann-roch}
:::

::: proof
The first equation is duality for $h^2(D)$. For the second we apply @def:rrsf-intersection to the divisors $-D$ and $D - K$:
$$ (-D) \cdot (D - K) = \chi(\mathcal{O}_X) - \chi(D) - \chi(K - D) + \chi(K) . $$
By duality $\chi(K - D) = \chi(D)$ and $\chi(K) = \chi(\mathcal{O}_X)$. So $-D \cdot (D - K) = 2\chi(\mathcal{O}_X) - 2\chi(D)$.
:::

The theorem is short because the definition of the pairing contains the work. On a curve the first half of Riemann-Roch defines the degree. On a surface the formula with $\chi$ defines the pairing in the same way, and the content is the additivity in @thm:rrsf-pairing. As a function of $n$ we get
$$ \chi(nD) = \tfrac{1}{2}D^2n^2 - \tfrac{1}{2}(D \cdot K)n + \chi(\mathcal{O}_X) . $$ {#eq:rrsf-polynomial}
For a very ample $D$ this is the Hilbert polynomial of $X \subset \mathbb{P}^N_k$. So $D^2$ is the degree of the surface.

## The numbers of a surface

::: definition def:rrsf-invariants (Geometric genus and irregularity) {lean="none: Mathlib has no canonical sheaf of a scheme"}
The **geometric genus of a surface** $X$ is $p_g = h^0(X, \omega_X) = h^2(X, \mathcal{O}_X)$. The **irregularity** of $X$ is $q = h^1(X, \mathcal{O}_X)$.
:::

By @cor:sfin-functions $h^0(\mathcal{O}_X) = 1$. So $\chi(\mathcal{O}_X) = 1 - q + p_g$, and the arithmetic genus of @def:sfin-arithmetic-genus is $p_a(X) = p_g - q$. In Section 7.8 the letter $q$ is the number of elements of a field.

::: example ex:rrsf-space (Surfaces in space)
Let $X \subset \mathbb{P}^3_k$ be a smooth surface of degree $d$, and $H$ a plane section. Then $H^2 = d$. By @cor:smo-hypersurface $K \sim (d - 4)H$, and by @prop:cpsp-hypersurface $q = 0$ and $p_g = \binom{d-1}{3}$. So $K^2 = d(d - 4)^2$, and
$$ \chi(nH) = \tfrac{1}{2}dn(n - d + 4) + 1 + \tbinom{d - 1}{3} . $$ {#eq:rrsf-space}

| $d$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ |
|---|---|---|---|---|---|---|---|
| $K^2$ | $9$ | $8$ | $3$ | $0$ | $5$ | $24$ | $63$ |
| $p_g$ | $0$ | $0$ | $0$ | $1$ | $4$ | $10$ | $20$ |

For $d = 1$ the surface is the plane, with $K = -3H$ and $\chi(nH) = \frac{(n + 1)(n + 2)}{2}$, as in @cor:cpsp-numbers.
:::

## The genus of a curve on a surface

For an effective divisor $C \neq 0$ the arithmetic genus is $p_a(C) = 1 - \chi(\mathcal{O}_C)$. If $C$ is integral, then $h^0(\mathcal{O}_C) = 1$, so $p_a(C) = h^1(\mathcal{O}_C) \geq 0$. If $C$ is a smooth curve, this is its genus. For a reducible or nonreduced $C$ it can be negative: two disjoint lines have $p_a = -1$.

::: corollary cor:rrsf-adjunction (Adjunction formula) {lean="none: Mathlib has no canonical sheaf of a scheme"}
For each effective divisor $C \neq 0$ on a surface $X$ we have
$$ 2p_a(C) - 2 = C \cdot (C + K) . $$ {#eq:rrsf-adjunction}
:::

::: proof
The sequence of $C$ and the theorem for $D = -C$ give
$$ \chi(\mathcal{O}_C) = \chi(\mathcal{O}_X) - \chi(-C) = -\tfrac{1}{2}(-C) \cdot (-C - K) = -\tfrac{1}{2}C \cdot (C + K) . $$
:::

For a smooth curve $C$ this is also the degree of $\omega_C \cong \omega_X(C)|_C$ (@thm:smo-adjunction). In particular $C \cdot (C + K)$ is always even, and so is $D \cdot (D - K)$ for each divisor $D$, by the theorem.

::: example ex:rrsf-adjunction (Four uses)

1. *Plane curves.* A curve of degree $d$ has $2p_a - 2 = d(d - 3)$, so $p_a = \frac{(d - 1)(d - 2)}{2}$, as in @eq:sfin-plane-genus.
2. *The quadric.* Here $K = \mathcal{O}(-2, -2)$. An effective divisor of type $(a, b)$ has $2p_a - 2 = a(b - 2) + b(a - 2)$, so $p_a = (a - 1)(b - 1)$.
3. *Lines.* A line $L$ on a smooth surface of degree $d$ in $\mathbb{P}^3_k$ has $-2 = L^2 + (d - 4)$, so $L^2 = 2 - d$. This is $1, 0, -1, -2$ for $d = 1, 2, 3, 4$. It agrees with Section 7.1, and now no plane section with $d$ lines is needed.
4. *Surfaces with $K = 0$.* Here $2p_a(C) - 2 = C^2$. A smooth rational curve has the square $-2$, and a smooth curve of genus $1$ has the square $0$.
:::

## Multiples of a divisor

::: corollary cor:rrsf-effective (Effective multiples) {lean="none: Mathlib has no canonical sheaf of a scheme"}
Let $D$ be a divisor on a surface $X$ with $D^2 > 0$, and let $H$ be ample with $D \cdot H > 0$. Then $h^0(nD) \geq \chi(nD)$ for all large $n$. So $h^0(nD)$ grows at least like $\frac{1}{2}D^2n^2$, and $nD$ is linearly equivalent to an effective divisor $C \neq 0$ for all large $n$.
:::

::: proof
Let $n$ be so large that $nD \cdot H > K \cdot H$. If $h^2(nD) = h^0(K - nD)$ is not $0$, then $K - nD \sim C'$ for an effective $C'$. By @cor:rrsf-positive $C' \cdot H \geq 0$, but $(K - nD) \cdot H < 0$. So $h^2(nD) = 0$ and $h^0(nD) \geq \chi(nD)$. By @eq:rrsf-polynomial this is positive for large $n$. The divisor $C$ of a nonzero section is not $0$, since $C \cdot H = nD \cdot H > 0$.
:::

This is how the theorem is most often used: numbers go in, and a curve comes out. We need no information on $h^1$, because it enters with a favourable sign.

::: check chk:rrsf-riemann-roch

1. Let $X$ be a smooth quartic surface in $\mathbb{P}^3_k$. Show that $D^2$ is even for each divisor $D$, and that $D$ or $-D$ is linearly equivalent to an effective divisor if $D^2 \geq -2$.
2. A smooth curve on the quadric has type $(2, 3)$. Find its genus and its degree in $\mathbb{P}^3_k$.
3. For which effective divisors $C \neq 0$ in the plane is $p_a(C) = 0$?
:::
