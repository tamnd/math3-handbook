---
title: A curve with no points
---

Let $k$ be a field and let $f_1, \dots, f_m \in k[x_1, \dots, x_n]$. A common zero of these polynomials is a point $a \in k^n$ with $f_1(a) = \dots = f_m(a) = 0$. In the notation of A4, @def:noeth-variety, the common zeros form the variety $V(J)$ of the ideal $J = (f_1, \dots, f_m)$. When is it empty?

## Certificates

One reason is purely algebraic. Suppose that there are polynomials $g_1, \dots, g_m$ with
$$ 1 = g_1 f_1 + g_2 f_2 + \dots + g_m f_m . $$ {#eq:nlst-certificate}
At a common zero $a$ the right side would be $0$, and the left side is $1$. So there is no common zero. We call @eq:nlst-certificate a certificate that the system has no solution. It exists exactly when $J$ is the whole ring.

For example, $f_1 = xy - 1$ and $f_2 = x$ have no common zero, and
$$ 1 = (-1) \cdot (xy - 1) + y \cdot x . $$ {#eq:nlst-first-certificate}
You can check such an identity without knowing how it was found. That is the use of a certificate.

The question is whether every system without solutions has one. In other words, does every proper ideal $J$ have $V(J) \neq \emptyset$?

## Over the real numbers the answer is no

Let $f = x^2 + y^2 + 1$ in $\mathbb{R}[x, y]$. A nonzero multiple of $f$ has total degree at least $2$, so $1 \notin (f)$ and the ideal is proper. But $f(a, b) \geq 1$ for all real $a$ and $b$, so $V(f) = \emptyset$. The left side of @fig:nlst-opening is an honest picture of a curve with no points.

Over $\mathbb{C}$ there are many zeros. For each $a \in \mathbb{C}$ the equation $y^2 = -1 - a^2$ has a solution $y$. The points $(s, it)$ with $s, t$ real form one real slice of $\mathbb{C}^2$, and on this slice $f = s^2 - t^2 + 1$. So the zeros there form the hyperbola $t^2 - s^2 = 1$ on the right of the figure.

One variable shows that some condition on the field is needed. If $k$ is not algebraically closed, there is a nonconstant $f \in k[x]$ with no root in $k$ (A5, @def:aclo-closed). Then $(f)$ is a proper ideal of $k[x]$ with no zero in $k$. If $k$ is algebraically closed, a proper ideal of $k[x]$ is $(0)$ or $(f)$ with $f$ nonconstant, and it has a zero. The Nullstellensatz says that this one condition is enough in any number of variables.

## Points and maximal ideals

A point $a$ of $V(J)$ gives an ideal that contains $J$, the ideal of all polynomials that vanish at $a$. It is the kernel of the evaluation $k[x_1, \dots, x_n] \to k$, $f \mapsto f(a)$, which is onto. So it is a maximal ideal. If $J$ is proper, it lies in a maximal ideal $\mathfrak{m}$ (A4, @prop:rquo-maximal-exists). To find a zero of $J$ it is enough to know that $\mathfrak{m}$ comes from a point. The quotient $K = k[x_1, \dots, x_n]/\mathfrak{m}$ is a field that contains $k$, and it is generated as a ring by $k$ and the images $a_1, \dots, a_n$ of the variables. The point $(a_1, \dots, a_n) \in K^n$ is a common zero of $J$, but with coordinates in the larger field $K$. Everything depends on how large $K$ can be.

This is the plan of the chapter. @sec:nlst-zariski proves that $K$ is a finite extension of $k$. @sec:nlst-weak deduces that $K = k$ when $k$ is algebraically closed, so proper ideals have zeros. @sec:nlst-strong finds all polynomials that vanish on $V(J)$. @sec:nlst-normalization and @sec:nlst-dimension compare an affine algebra with a polynomial ring and compute its dimension. @sec:nlst-jacobson carries the results to $\mathbb{Z}[x_1, \dots, x_n]$, and @sec:nlst-effective asks how large a certificate must be.

::: check chk:nlst-opening
1. Find a certificate that $x^2 + y^2 - 1$ and $x^2 + y^2 - 4$ have no common zero over $\mathbb{Q}$.
2. Show that $x^2 + y^2 - 1$ and $x - 2$ have no common real zero. Is there a certificate with real coefficients?
3. Find a proper ideal of $\mathbb{Q}[x]$ with no zero in $\mathbb{Q}$, and one of $\mathbb{F}_2[x]$ with no zero in $\mathbb{F}_2$.
:::
