---
title: The degree of a differential
---

A nonzero meromorphic function on a compact surface has as many zeros as poles. For a differential the difference is not $0$. It is the same number for all nonzero meromorphic differentials on one surface, and that number is $2g - 2$. So the zeros of one differential give the genus.

## Counting zeros and poles

Let $X$ be a compact Riemann surface and $\omega \neq 0$ a meromorphic differential on it. By Section 3.3 it has finitely many zeros and poles. The *degree* of $\omega$ is the number of its zeros minus the number of its poles, counted with their orders:
$$ \deg \omega = \sum_{p \in X} \operatorname{ord}_p \omega . $$ {#eq:sdf-degree-def}
For $dz$ on $\mathbb{P}^1$ it is $-2$, for $dz$ on a torus $0$, and for $dx/y$ on $y^2 = x^5 - 1$ it is $2$. These are the values of $2g - 2$ for $g = 0, 1, 2$.

::: theorem thm:sdf-degree (Degree of a differential)
Let $X$ be a compact Riemann surface of genus $g$ on which there is a meromorphic function that is not constant. Then for each nonzero meromorphic differential $\omega$ on $X$,
$$ \deg \omega = 2g - 2 . $$ {#eq:sdf-degree}
:::

::: proof
*All degrees are equal.* Let $\omega$ and $\eta$ be nonzero meromorphic differentials. By @prop:sdf-quotient, $\omega = \varphi \, \eta$ with a nonzero meromorphic function $\varphi$, and $\deg \omega = \deg \eta + \sum_p \operatorname{ord}_p \varphi$. The last sum is $0$. For a constant $\varphi$ each term is $0$. Otherwise $\varphi$ takes the values $0$ and $\infty$ equally often, by @thm:brc-degree.

*The degree of $df$.* Let $f$ be a meromorphic function that is not constant. It is a holomorphic map $X \to \mathbb{P}^1$ (@prop:rsurf-meromorphic-maps). Let $n$ be its degree (@def:brc-degree) and $e_p$ its multiplicity at $p$ (@def:brc-multiplicity). At a pole $p$ of $f$ the order of the pole is $e_p$. So by @eq:sdf-order-df, $\operatorname{ord}_p (df)$ is $e_p - 1$ if $f(p) \neq \infty$, and $- e_p - 1 = (e_p - 1) - 2 e_p$ if $f(p) = \infty$. The sum of $e_p$ over the poles is $n$, so
$$ \deg (df) = \sum_{p \in X} (e_p - 1) - 2n . $$
The Riemann-Hurwitz formula (@thm:brc-riemann-hurwitz) for $f \colon X \to \mathbb{P}^1$ says $2g - 2 = n \cdot (-2) + \sum_p (e_p - 1)$. So $\deg (df) = 2g - 2$.
:::

Chapter 4 proves that each compact Riemann surface has a meromorphic function that is not constant. After that the hypothesis can be dropped. All examples so far have such functions: $z$ on $\mathbb{P}^1$, $\wp$ on a torus, $x$ on $y^2 = h(x)$, and $x$ or $y$ on a plane curve of degree at least $2$.

On such a surface, the theorem answers part of the question of Section 3.1.

- For $g = 0$ the degree is $-2$, so each nonzero differential has a pole, and $\Omega(X) = 0$.
- For $g = 1$ the degree is $0$, so a nonzero holomorphic differential has no zeros. The quotient of two such differentials is a holomorphic function, so it is constant, and $\dim \Omega(X) \leq 1$.
- For $g \geq 2$ a nonzero holomorphic differential has exactly $2g - 2$ zeros, counted with their orders.

## Examples

The table lists differentials on the running surfaces.

| Surface | Genus | Differential | Zeros | Poles | Degree |
| --- | --- | --- | --- | --- | --- |
| $\mathbb{P}^1$ | $0$ | $dz$ | none | $\infty$, double | $-2$ |
| $\mathbb{P}^1$ | $0$ | $dz/z$ | none | $0$ and $\infty$, simple | $-2$ |
| $\mathbb{C}/\Lambda$ | $1$ | $dz$ | none | none | $0$ |
| $y^2 = x^5 - 1$ | $2$ | $dx/y$ | $\infty$, double | none | $2$ |
| $y^2 = x^5 - 1$ | $2$ | $x \, dx/y$ | $(0, \pm i)$, simple | none | $2$ |
| Klein quartic | $3$ | $dx/f_y$ | $(0 : 1 : 0)$, triple, and $(1 : 0 : 0)$, simple | none | $4$ |

::: example ex:sdf-klein-zeros (The last row)
Let $f = x^3 y + y^3 + x$ and $P = 1$. On the affine part $\omega_1$ has no zeros, since $x$ or $y$ is a chart there. The points at infinity are $(1 : 0 : 0)$ and $(0 : 1 : 0)$. By @eq:sdf-plane-infinity with $Q = t^{d - 3} = t$, the order of $\omega_1$ at $(1 : 0 : 0)$ is the order of $t = Z/X$ there. The curve is $s + s^3 t + t^3 = 0$ in the chart $X = 1$, so $t$ is a chart at $(0, 0)$, and the order is $1$. At $(0 : 1 : 0)$ exchange $x$ and $y$. In the chart $Y = 1$ with $r = X/Y$ and $t = Z/Y$ the curve is $r^3 + t + t^3 r = 0$. So $r$ is a chart, $t = - r^3 + \cdots$, and the order is $3$. The total is $4 = 2 \cdot 3 - 2$.
:::

The same argument finds the zeros of $\omega_P$ on any smooth plane curve. If $P^* (X, Y, Z) = Z^{d - 3} P(X/Z, Y/Z)$ is the homogeneous form of degree $d - 3$ that belongs to $P$, then $\omega_P$ vanishes exactly at the points of $C$ where $P^* = 0$. For $d = 4$ these are the points where a line meets the quartic, four points when each is counted with its order.

The theorem also computes the genus. On $y^2 = h(x)$ with $\deg h = 2g + 1$ or $2g + 2$, @eq:sdf-hyperelliptic-infinity shows that $dx/y$ has no zeros except over $\infty$, where its order is $(g - 1) \operatorname{ord} u$. For odd degree there is one such point with $\operatorname{ord} u = 2$. For even degree there are two with $\operatorname{ord} u = 1$. In both cases $\deg (dx/y) = 2g - 2$, so the genus of $X$ is $g$, as in @prop:brc-hyperelliptic-genus.

::: check chk:sdf-degree
1. Find the zeros and poles of $d\wp$ on $\mathbb{C}/\Lambda$, and check @eq:sdf-degree.
2. A holomorphic differential on a compact surface $X$ has exactly two zeros, of orders $1$ and $5$, and $X$ has a nonconstant meromorphic function. Find the genus of $X$.
3. Find the zeros of $x \, dx/f_y$ on the Klein quartic, with their orders.
:::
