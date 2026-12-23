---
title: Square roots and injective limits
---

The proof of the mapping theorem uses two tools besides Montel's theorem. The first is the square root of a function with no zeros, which turns an injective map into one whose image misses a disc. The second controls limits of injective maps into the disc.

## Square roots

::: proposition prop:rmt-square-root (Square roots of injective maps)
Let $U$ be a simply connected region, and let $f$ be holomorphic on $U$ with no zeros. Then there is a holomorphic $h$ on $U$ with $h^2 = f$. If $f$ is injective, then $h$ is injective, and the sets $h(U)$ and $-h(U)$ do not meet.
:::

::: proof
The root $h$ exists by @cor:cint-log-simply-connected with $m = 2$. Let $f$ be injective. If $h(z_1) = h(z_2)$ or $h(z_1) = -h(z_2)$, then $f(z_1) = h(z_1)^2 = h(z_2)^2 = f(z_2)$, so $z_1 = z_2$. In the second case this gives $h(z_1) = -h(z_1)$, so $h(z_1) = 0$ and $f(z_1) = 0$, which is excluded. So $h$ is injective, and no value of $h$ is minus another value.
:::

::: lean prop:rmt-square-root
:::

The second statement is the useful one. The set $h(U)$ is open by the open mapping theorem (@thm:argp-open-mapping), so it contains a disc $D(h(a), \rho)$ for each $a \in U$. Then $-h(U)$ contains $D(-h(a), \rho)$, and $h(U)$ misses this disc. @fig:rmt-square-root shows the picture for a region shaped like the letter C.

::: figure fig:rmt-square-root {fig=n5-rmt-square-root width=1}
(a) The region $U = \{ \frac12 < |z| < 2 , \ |\arg z| < \frac{5\pi}{6} \}$, which misses $0$, and the point $b = 1$. (b) The image $V$ of $U$ under the principal square root, and $-V$. They do not meet, so $V$ misses the disc about $-1$ of radius $\rho = 1 - \frac{1}{\sqrt 2}$, drawn dashed.
:::

## Limits of injective maps

For a region $U$ and a point $a \in U$ let
$$ \mathcal{S}_a = \{ g \in H(U) : g \text{ is injective}, \ g(U) \subseteq \mathbb{D}, \ g(a) = 0 \} . $$ {#eq:rmt-family}
This is the family in which the proof of the mapping theorem looks for its map. Its members are bounded by $1$, so it is normal by Montel's theorem. The next theorem finds its limits.

::: theorem thm:rmt-injective-limit (Limits in the family) {lean="none: rests on cor:argp-univalent-limits"}
Let $U$ be a region, $a \in U$, and let $g_n \in \mathcal{S}_a$ converge locally uniformly to $g$. Then either $g \in \mathcal{S}_a$ or $g$ is the constant $0$. So the closure of $\mathcal{S}_a$ in $H(U)$ is $\mathcal{S}_a \cup \{ 0 \}$.
:::

::: proof
The limit $g$ is holomorphic, with $g(a) = \lim g_n(a) = 0$ and $|g| \le 1$ on $U$. By @cor:argp-univalent-limits, which comes from Hurwitz's theorem, $g$ is injective or constant. If it is constant, it is the constant $g(a) = 0$. If it is injective, it is not constant, so by the maximum modulus principle (@thm:cif-maximum-modulus) $|g|$ has no largest value in $U$. A point with $|g(z)| = 1$ would give one, so $|g| < 1$ on $U$ and $g \in \mathcal{S}_a$.
:::

The constant $0$ is a real possibility: $g_n(z) = z/n$ lies in $\mathcal{S}_0$ for $U = \mathbb{D}$, and $g_n \to 0$. To keep the limit away from $0$ the proof will use the derivative at $a$. If $|g_n'(a)| \ge c > 0$ for all $n$, then $|g'(a)| \ge c$ by Weierstrass's theorem, so $g$ is not constant and $g \in \mathcal{S}_a$.

::: check chk:rmt-roots
Let $U = \mathbb{C} \setminus (-\infty, 0]$ and $f(z) = z$. Name a square root $h$ of $f$ on $U$, describe $h(U)$ and $-h(U)$, and give the largest disc about $-1$ that $h(U)$ misses.
:::

