---
title: Fixed points and types
---

A Möbius map is fixed by three points, and the identity is the only one with three fixed points. So every other Möbius map has one or two fixed points in $\hat{\mathbb{C}}$, and the fixed points decide what the map looks like.

## Fixed points

Let $T(z) = \frac{az + b}{cz + d}$ with $ad - bc = 1$, and let $T$ not be the identity. A point $z \in \mathbb{C}$ is fixed when $cz^2 + (d - a) z - b = 0$. If $c \ne 0$, this quadratic equation has the solutions
$$ z = \frac{a - d \pm \sqrt{(a + d)^2 - 4}}{2c} , $$ {#eq:conf-fixed-points}
and $\infty$ is not fixed. If $c = 0$, then $\infty$ is fixed, and $T(z) = \frac{a}{d} z + \frac{b}{d}$ has one more fixed point when $a \ne d$. In both cases $T$ has exactly one fixed point when $(a + d)^2 = 4$, and two fixed points otherwise. The number $\tau = a + d$ is the [[trace]] of the matrix. It is fixed up to sign, so $\tau^2$ depends only on $T$.

## Normal forms

If $T$ has two fixed points $p$ and $q$ in $\mathbb{C}$, let $S(z) = \frac{z - p}{z - q}$, which sends $p$ to $0$ and $q$ to $\infty$. Then $S \circ T \circ S^{-1}$ fixes $0$ and $\infty$, so it is a map $w \mapsto k w$ with $k \ne 0$, $k \ne 1$. In terms of $T$,
$$ \frac{T(z) - p}{T(z) - q} = k \, \frac{z - p}{z - q} . $$ {#eq:conf-normal-two}
The number $k$ is the multiplier of $T$ at $p$. If $T$ has one fixed point $p \in \mathbb{C}$, let $S(z) = \frac{1}{z - p}$. Then $S \circ T \circ S^{-1}$ fixes only $\infty$, so it is a translation $w \mapsto w + \beta$ with $\beta \ne 0$, and
$$ \frac{1}{T(z) - p} = \frac{1}{z - p} + \beta . $$ {#eq:conf-normal-one}
When a fixed point is $\infty$, we use $S(z) = z - p$ in place of these maps.

The trace finds the multiplier without the fixed points. The map $w \mapsto k w$ has the matrix $\operatorname{diag}(\sqrt k, 1/\sqrt k)$ of determinant $1$. Conjugation does not change the trace of a matrix, so
$$ \tau^2 = \Big( \sqrt k + \frac{1}{\sqrt k} \Big)^2 = k + 2 + \frac1k . $$ {#eq:conf-trace-multiplier}
The two solutions of this equation for $k$ are $k$ and $\frac1k$, the multipliers at $p$ and at $q$.

::: theorem thm:conf-types (Types of Möbius maps) {lean="none: Mathlib has the types of matrices but not the normal forms up to conjugation"}
Let $T$ be a Möbius map other than the identity, with a matrix of determinant $1$ and trace $\tau$. Then $T$ is of exactly one of the following types.

1. Parabolic: $\tau^2 = 4$. Then $T$ has one fixed point, and it is conjugate to a translation.
2. Elliptic: $\tau^2$ is real and $0 \le \tau^2 < 4$. Then the multiplier is $k = e^{i\alpha}$ with $0 < \alpha < 2\pi$, and $T$ is conjugate to a turn.
3. Hyperbolic: $\tau^2$ is real and $\tau^2 > 4$. Then the multiplier $k$ is real and positive, and $T$ is conjugate to a scaling.
4. Loxodromic: $\tau^2$ is not in $[0, \infty)$. Then $|k| \ne 1$ and $k$ is not a positive number, and $T$ is conjugate to a turn combined with a scaling.
:::

::: proof
Part 1 is the count of fixed points above. Otherwise, by @eq:conf-trace-multiplier, $t = k + \frac{1}{k} = \tau^2 - 2$, and $k, \frac1k$ are the roots of $k^2 - t k + 1 = 0$. If $t = 2\cos\alpha$ with $0 < \alpha < 2\pi$, the roots are $e^{\pm i\alpha}$. This covers the real $t$ in $[-2, 2)$, that is, $\tau^2 \in [0, 4)$. If $t > 2$ is real, the roots are positive, and they differ from $1$. Conversely, if $|k| = 1$, then $t = 2 \operatorname{Re} k$ lies in $[-2, 2]$, and if $k > 0$, then $t \ge 2$. So in the remaining case, $t$ not real or $t < -2$, the multiplier has $|k| \ne 1$ and is not positive.
:::

Some books call every map with $|k| \ne 1$ loxodromic, so that the hyperbolic maps are loxodromic maps of a special kind. With a real matrix $\tau^2$ is real and not negative, so the automorphisms of $\mathbb{H}$ are never loxodromic.

## Iteration

The normal form computes the iterates $T^n = T \circ \dots \circ T$. By @eq:conf-normal-two, $S \circ T^n \circ S^{-1}$ is $w \mapsto k^n w$. If $|k| < 1$, then $k^n w \to 0$ for every $w \ne \infty$, so $T^n(z) \to p$ for every $z \ne q$. The point $p$ attracts and $q$ repels. If $|k| = 1$, the points move on the circles on which $|S(z)|$ is constant, which are the circles of Apollonius of $p$ and $q$. By @eq:conf-normal-one a parabolic map has $T^n(z) \to p$ for every $z$, but more slowly, like $\frac{1}{n\beta}$.

@fig:conf-types shows orbits of an elliptic and of a hyperbolic map with the fixed points $\pm 1$. In the elliptic case each orbit stays on a circle around one fixed point. In the hyperbolic case each orbit runs along an arc of a circle through both fixed points, from $-1$ to $1$.

::: figure fig:conf-types {fig=n5-conf-types width=0.66 panels=2}
(a) The elliptic map with the fixed points $1$ and $-1$ and the multiplier $e^{i\pi/6}$. The orbits of $0.4$, $1.8$ and $-1.8$ have period $12$ and lie on the circles $|z - 1| = \lambda |z + 1|$ with $\lambda = \frac37, \frac27, \frac72$. (b) The hyperbolic map with the same fixed points and the multiplier $k = \frac23$ at $1$. The orbits of $-0.95 \pm 0.4i$ and $-0.9 \pm 1.2i$ move along circles through $\pm 1$ towards $1$.
:::

::: check chk:conf-types
1. Find the fixed points and the type of $z \mapsto \frac{1}{z}$ and of $z \mapsto -\frac{1}{z}$.
2. Find the type of $z \mapsto \frac{z}{z + 1}$, and compute its $n$-th iterate.
3. Find the type of $z \mapsto 2iz + 1$.
:::
