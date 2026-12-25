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

Does every system without solutions have one? In other words, does every proper ideal $J$ have $V(J) \neq \emptyset$?

## Over the real numbers the answer is no

Let $f = x^2 + y^2 + 1$ in $\mathbb{R}[x, y]$. A nonzero multiple of $f$ has total degree at least $2$, so $1 \notin (f)$ and the ideal is proper. But $f(a, b) \geq 1$ for all real $a$ and $b$, so $V(f) = \emptyset$ (@fig:nlst-opening, left).

Over $\mathbb{C}$ there are many zeros, since $y^2 = -1 - a^2$ has a solution $y$ for each $a \in \mathbb{C}$.

One variable shows that some condition on the field is needed. If $k$ is not algebraically closed, there is a nonconstant $f \in k[x]$ with no root in $k$ (A5, @def:aclo-closed). Then $(f)$ is a proper ideal of $k[x]$ with no zero in $k$. The Nullstellensatz says that this one condition is enough in any number of variables.

## Points and maximal ideals

A point $a$ of $V(J)$ gives an ideal that contains $J$, the ideal of all polynomials that vanish at $a$. It is the kernel of the evaluation $k[x_1, \dots, x_n] \to k$, $f \mapsto f(a)$, which is onto. So it is a maximal ideal. If $J$ is proper, it lies in a maximal ideal $\mathfrak{m}$ (A4, @prop:rquo-maximal-exists). To find a zero of $J$ it is enough to know that $\mathfrak{m}$ comes from a point. The quotient $K = k[x_1, \dots, x_n]/\mathfrak{m}$ is a field that contains $k$, and it is generated as a ring by $k$ and the images $a_1, \dots, a_n$ of the variables. The point $(a_1, \dots, a_n) \in K^n$ is a common zero of $J$, but with coordinates in the larger field $K$. Everything depends on how large $K$ can be.

The next section proves that $K$ is a finite extension of $k$.

::: check chk:nlst-opening
1. Find a certificate that $x^2 + y^2 - 1$ and $x^2 + y^2 - 4$ have no common zero over $\mathbb{Q}$.
2. Show that $x^2 + y^2 - 1$ and $x - 2$ have no common real zero. Is there a certificate with real coefficients?
3. Find a proper ideal of $\mathbb{Q}[x]$ with no zero in $\mathbb{Q}$, and one of $\mathbb{F}_2[x]$ with no zero in $\mathbb{F}_2$.
:::
