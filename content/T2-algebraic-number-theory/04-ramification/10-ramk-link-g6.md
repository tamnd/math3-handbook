---
title: "Link: branched covers"
---

This section is for the readers of G6 Riemann Surfaces. The later chapters do not depend on it. The word "ramified" comes from the theory of surfaces, and the formula $\sum e_if_i = [L : K]$ has a twin there.

## Points and primes {#sec:ramk-link-branched link=G6}

Consider the map $x$ from the surface $y^2 = x$ to the plane of $x$. Over a point $x = a \neq 0$ there are two points, $y = \pm\sqrt a$. Over $x = 0$ there is one point, and there the map looks like $y \mapsto y^2$, so its multiplicity is $2$ (@def:brc-multiplicity). The point $0$ is a branch point (@def:brc-branch-point).

In algebra the same map is the inclusion of the polynomial ring $\mathbb{C}[x]$ in $\mathbb{C}[y]$ with $x = y^2$. A point $a$ of the plane is the prime ideal $(x - a)$. For $a \neq 0$ it generates in $\mathbb{C}[y]$ the product $(y - \sqrt a)(y + \sqrt a)$ of two different prime ideals, and $(x) = (y)^2$. So the multiplicity of the map at a point is the exponent of a prime ideal, exactly as in @def:ramk-ef.

Now put $\mathbb{Z} \subseteq \mathbb{Z}[i]$ beside it. The prime $p$ is a point of the base. Over $5 = (2 + i)(2 - i)$ there are two points, and over $2$ there is one point with $e = 2$, since $(2) = (1 + i)^2$. There is one difference. Over $3$ there is one point with $e = 1$, the prime $(3)$, and its residue field is larger, with $f = 2$ (@fig:ramk-branched). Over $\mathbb{C}$ this cannot occur, because every residue field $\mathbb{C}[y]/(y - b)$ is $\mathbb{C}$, and $\mathbb{C}$ has no larger finite extension.

::: figure fig:ramk-branched {fig=t2-ramk-branched width=0.95}
On the left, the real points of $y^2 = x$ over the line of $x$, and the two points $y = \pm i$ over $x = -1$ as hollow points. The two sheets meet over $0$. On the right, the primes of $\mathbb{Z}[i]$ over $2, 3, 5, 7, 11, 13$. The sheets meet over $2$, where $e = 2$. They also join at the large hollow points over $3$, $7$ and $11$, but there $e = 1$ and $f = 2$.
:::

The two theories agree in the following places.

| | branched cover $X \to Y$ of degree $n$ | extension $K \subseteq L$ of degree $n$ |
| --- | --- | --- |
| below | point of $Y$ | prime $\mathfrak{p}$ of $K$ |
| above | points of the fibre | primes $\mathfrak{P}$ over $\mathfrak{p}$ |
| local number | multiplicity $e_p$ | $e(\mathfrak{P}/\mathfrak{p})$ and $f(\mathfrak{P}/\mathfrak{p})$ |
| the sum | $\sum e_p = n$ for compact $X$ and $Y$ (@thm:brc-degree) | $\sum ef = n$ (@thm:ramk-fundamental) |
| exceptions | finitely many branch points, if $Y$ is compact | finitely many ramified primes |
| their weight | $e_p - 1$ | exponent of $\mathfrak{P}$ in $\mathfrak{D}_{L/K}$ |

The last row compares two formulas. The Riemann-Hurwitz formula (@thm:brc-riemann-hurwitz) is
$$ 2g(X) - 2 = n\,(2g(Y) - 2) + \sum_{p \in X}(e_p - 1) . $$
For number fields @cor:ramk-tower says, after taking logarithms, that
$$ \log\lvert d_L \rvert = n\log\lvert d_K \rvert + \log\operatorname{N}\mathfrak{D}_{L/K} . $$ {#eq:ramk-log-tower}
So $\log\lvert d_K \rvert$ plays the role of $2g - 2$, and the different plays the role of the ramification points. Over $\mathbb{C}$ the weight is always $e_p - 1$, because the characteristic of the residue field is $0$. @thm:ramk-different-exponent shows where the number fields behave differently, namely at the primes whose residue characteristic divides $e$.

The sphere has no unramified cover of degree $n \geq 2$ that is connected. By the formula it would need $2g(X) - 2 = -2n \leq -4$. In the same way $\mathbb{Q}$ has no unramified extension of degree $n \geq 2$, as Chapter 5 proves. In this comparison $\mathbb{Q}$ is the sphere.
