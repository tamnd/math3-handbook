---
title: Reinhardt domains again
---

Chapter 2 extends the functions on a Reinhardt domain $\Omega$ to a larger domain $\hat\Omega$. Is $\hat\Omega$ the end? And is each complete, logarithmically convex Reinhardt domain the domain of convergence of a power series? The hulls answer both questions. For Reinhardt domains the monomials are enough to bound a hull.

::: theorem thm:dhol-reinhardt (Complete Reinhardt domains) {lean="none: not in Mathlib"}
For a complete Reinhardt domain $\Omega \subseteq \mathbb{C}^n$ these statements are equivalent.

1. $\Omega$ is a domain of holomorphy.
2. $\Omega$ is logarithmically convex.
3. $\Omega$ is the domain of convergence of a power series $\sum_\nu c_\nu z^\nu$.
:::

::: proof
**(1) implies (2).** The domain $\Omega$ is complete, so it contains 0. By @thm:hart-reinhardt each $f \in \mathcal{O}(\Omega)$ extends to the domain $\hat\Omega$ of @eq:hart-hull, which is logarithmically convex. If $\hat\Omega \ne \Omega$, then $V = \hat\Omega$ and $W = \Omega$ show that $\Omega$ is not a domain of holomorphy. So $\Omega = \hat\Omega$.

**(2) implies (1).** We show that $\Omega$ is holomorphically convex. Let $K \subset \Omega$ be compact and not empty.

*A compact set that contains $K$.* By @lem:hart-tori each $z \in K$ has $\rho \in \lvert \Omega \rvert^*$ with $\rho_j > \lvert z_j \rvert$ for all $j$. So the polydiscs $P(0, \rho)$ of this kind cover $K$. Finitely many of them are enough, with radii $\rho^1, \ldots, \rho^N$. Let $s^i = (\log \rho^i_1, \ldots, \log \rho^i_n)$, and let $S$ be the convex hull of $s^1, \ldots, s^N$. It is compact, and by (2) it lies in $\log \lvert \Omega \rvert$. Put
$$ L = \{ z \in \mathbb{C}^n : \text{there is } s \in S \text{ with } \lvert z_j \rvert \le e^{s_j} \text{ for all } j \} . $$ {#eq:dhol-log-compact}
This is the image of the compact set $S \times \overline{\Delta}^n$ under the continuous map $(s, \omega) \mapsto (e^{s_j} \omega_j)_j$, so $L$ is compact. We have $K \subseteq L$, and $L \subseteq \Omega$ because $\Omega$ is complete.

*A monomial for each point outside.* Let $a \in \Omega \setminus L$. We look for a multi-index $\nu$ with $\lvert a^\nu \rvert > \max_K \lvert z^\nu \rvert$. Let $J$ be the set of all $j$ with $a_j \ne 0$. It is not empty, because $0 \in L$. In $\mathbb{R}^J$ let $x = (\log \lvert a_j \rvert)_{j \in J}$ and
$$ A = \{ (s_j - t_j)_{j \in J} : s \in S , \ t_j \ge 0 \text{ for } j \in J \} . $$
The set $A$ is convex, and it is closed as the sum of a compact set and a closed set. It does not contain $x$: otherwise $\lvert a_j \rvert \le e^{s_j}$ for $j \in J$, and for the other $j$ this is true since $a_j = 0$, so $a \in L$. By @cor:hahn-closed-convex there is $\lambda \in \mathbb{R}^J$ with $\sup_{y \in A} \lambda \cdot y < \lambda \cdot x$. If some $\lambda_j$ were negative, the supremum would be $\infty$. So $\lambda_j \ge 0$ for all $j \in J$. In particular
$$ \sum_{j \in J} \lambda_j s^i_j < \sum_{j \in J} \lambda_j \log \lvert a_j \rvert , \qquad i = 1, \ldots, N . $$ {#eq:dhol-separate}
These are finitely many strict inequalities, so they stay true if we change $\lambda$ a little to rational numbers $\lambda_j \ge 0$. Multiply by a common denominator. Then the $\lambda_j = \nu_j$ are integers with $\nu_j \ge 0$. Put $\nu_j = 0$ for $j \notin J$. By @eq:dhol-separate $(\rho^i)^\nu < \lvert a^\nu \rvert$ for all $i$. Each $z \in K$ lies in one of the polydiscs $P(0, \rho^i)$, so $\lvert z^\nu \rvert \le (\rho^i)^\nu$. It follows that $\max_K \lvert z^\nu \rvert < \lvert a^\nu \rvert$ and $a \notin \hat K_\Omega$.

So $\hat K_\Omega \subseteq L$, and $\hat K_\Omega$ is compact by @prop:dhol-hull. By @thm:dhol-cartan-thullen $\Omega$ is a domain of holomorphy.

**(1) implies (3).** By @thm:dhol-cartan-thullen $\Omega$ is the domain of existence of some $f \in \mathcal{O}(\Omega)$. By @thm:hart-laurent the Laurent series of $f$ is a power series, because $0 \in \Omega$, and it converges to $f$ on $\Omega$. Let $G$ be its domain of convergence. It contains $\Omega$. By @prop:hart-log-convex $G$ is connected and the sum $g$ is holomorphic on $G$. If $G \ne \Omega$, then $V = G$, $W = \Omega$ and $g$ show that $\Omega$ is not the domain of existence of $f$. So $G = \Omega$.

**(3) implies (2).** This is @prop:hart-log-convex.
:::

Now the first question has an answer. Let $\Omega$ be a Reinhardt domain that meets each plane $z_j = 0$. The domain $\hat\Omega$ of @thm:hart-reinhardt is complete and logarithmically convex. By the theorem it is a domain of holomorphy, and some $F \in \mathcal{O}(\hat\Omega)$ stops at its whole boundary. So the function $F$ on $\Omega$ extends to $\hat\Omega$ and no further. In this sense one cannot go further than $\hat\Omega$.

The proof is also a method. To see that a point is outside a hull, search for a monomial.

```go file=examples/N15/hulls/hulls.go region=separate
// Separate looks for a monomial z^j w^k with 1 <= j+k <= deg that is
// larger at the point a than on each of the tori in K.
func Separate(K []Radii, a Radii, deg int) (j, k int, ok bool) {
    for d := 1; d <= deg; d++ {
        for k := 0; k <= d; k++ {
            top := 0.0
            for _, r := range K {
                top = math.Max(top, monomial(r, d-k, k))
            }
            if monomial(a, d-k, k) > top {
                return d - k, k, true
            }
        }
    }
    return 0, 0, false
}
```

Let $\Omega$ be the hull of @ex:hart-bidiscs, given by $\lvert z \rvert, \lvert w \rvert, \lvert zw \rvert < 2$. Let $K$ be the union of the two tori with the radii $(1, 1.9)$ and $(1.9, 1)$. For the point $(1.5, 1.5)$ the program finds $zw$, since $2.25 > 1.9$. For $(1.3, 1.4)$ it finds no monomial, for any degree. By the proof this point is in the set $L$ that belongs to the two tori.

## Four pictures

::: figure fig:dhol-reinhardt {fig=n15-dhol-reinhardt width=0.95 panels=4}
The sets $\log \lvert \Omega \rvert$ of four complete Reinhardt domains, with $s = \log \lvert z \rvert$ and $t = \log \lvert w \rvert$. From left to right: the ball, the ellipsoid $\lvert z \rvert^2 + \lvert w \rvert^4 < 1$, the part $\lvert zw \rvert < 2$ of the bidisc of radius 2, and the region $\lvert z \rvert < 1$ or $\lvert w \rvert < 1$. The first three sets are convex. The last one is not.
:::

::: example ex:dhol-ellipsoid (Ellipsoids)
Let $p_1, \ldots, p_n > 0$ and $E = \{ z : \sum_j \lvert z_j \rvert^{p_j} < 1 \}$. This is a complete Reinhardt domain, and
$$ \log \lvert E \rvert = \Bigl\{ s \in \mathbb{R}^n : \sum_j e^{p_j s_j} < 1 \Bigr\} . $$
The function on the left side of the inequality is convex, so the set is convex. Thus $E$ is a domain of holomorphy for all exponents. For $p_1 = 2$ and $p_2 = 4$ it is the ellipsoid in @fig:dhol-reinhardt. For $p_1 = p_2 = \frac12$ the domain is not convex: the points $(0.9, 0)$ and $(0, 0.9)$ belong to it, but their midpoint does not, since $2 \sqrt{0.45} \approx 1.34$.
:::

::: example ex:dhol-corner (A region without a function)
Let $\Omega = \{ (z, w) : \lvert z \rvert < 1 \text{ or } \lvert w \rvert < 1 \}$. The set $\log \lvert \Omega \rvert$ is the union of the half planes $s < 0$ and $t < 0$. Its convex hull is $\mathbb{R}^2$: the point $(s, t)$ is the midpoint of $(2s + c, -c)$ and $(-c, 2t + c)$, and both points belong to the union for $c > 0$. So $\hat\Omega = \mathbb{C}^2$. Each holomorphic function on $\Omega$ is the restriction of an entire function, and its power series converges on $\mathbb{C}^2$.
:::

::: example ex:dhol-series (A power series for the third domain)
The hull of the two bidiscs in @ex:hart-bidiscs is $G = \{ \lvert z \rvert < 2, \lvert w \rvert < 2, \lvert zw \rvert < 2 \}$. The power series
$$ \sum_{k \ge 0} \Bigl( \frac z2 \Bigr)^k + \sum_{k \ge 0} \Bigl( \frac w2 \Bigr)^k + \sum_{k \ge 0} \Bigl( \frac{zw}{2} \Bigr)^k $$ {#eq:dhol-three}
converges exactly on $G$: the sum of the absolute values consists of three geometric series with the ratios $\frac{\lvert z \rvert}2$, $\frac{\lvert w \rvert}2$ and $\frac{\lvert zw \rvert}2$. Its sum is
$$ \frac{2}{2 - z} + \frac{2}{2 - w} + \frac{2}{2 - zw} , $$
and it is rational. It extends across most boundary points of $G$. So $G$ is the domain of convergence of this series, but not the domain of existence of its sum. Another series has both properties, by the theorem.
:::

The theorem needs a complete domain. The set $\Delta^2 \setminus \{0\}$ has the same image in the plane of the logarithms as $\Delta^2$, and this image is convex. But $\Delta^2 \setminus \{0\}$ is not a domain of holomorphy, by @ex:dhol-center.

::: check chk:dhol-reinhardt
1. Is $\{ (z, w) : \lvert z \rvert^2 \lvert w \rvert < 1 \}$ logarithmically convex? Give a power series with this domain of convergence.
2. In the proof of (2) implies (1), why can we not choose $\lambda$ rational from the start?
3. Which statement in the proof is false for $\Omega = \Delta^2 \setminus \{0\}$?
:::
