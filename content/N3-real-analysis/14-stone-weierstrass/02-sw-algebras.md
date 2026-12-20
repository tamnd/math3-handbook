---
title: Algebras of functions
---

From now on, $K$ is a compact metric space and $C(K)$ is the Banach space of the continuous real functions on $K$, with the max norm $\lVert f \rVert_\infty$ (@thm:nsp-ck-banach). The polynomials on $[a, b]$ have three properties that the proofs of @sec:sw-theorem use. Sums and products of polynomials are polynomials, constant multiples are polynomials, and the polynomial $x$ takes different values at different points. Marshall Stone asked which sets of functions on $K$ with these properties are dense in $C(K)$.

## Subalgebras of C(K)

::: definition def:sw-subalgebra (Algebra of functions)
A set $A \subseteq C(K)$ is an **algebra of functions** on $K$, or a subalgebra of $C(K)$, when it is a linear subspace of $C(K)$ and $fg \in A$ for all $f, g \in A$.
:::

::: lean def:sw-subalgebra
:::

::: example ex:sw-algebras (Algebras of functions)
1. The polynomials, as functions on $[a, b]$. The even polynomials on $[-1, 1]$, which satisfy $p(-x) = p(x)$.
2. The functions $f \in C[0, 1]$ with $f(0) = 0$. The polynomials without a constant term.
3. The Lipschitz functions on $K$ (@def:mcont-lipschitz). For $f$ and $g$ with the Lipschitz constants $L_f$ and $L_g$,
$$ |f(x) g(x) - f(y) g(y)| \le |f(x)| \, |g(x) - g(y)| + |g(y)| \, |f(x) - f(y)| \le \big( \lVert f \rVert_\infty L_g + \lVert g \rVert_\infty L_f \big) d(x, y) . $$
4. The functions $\sum_{k=0}^{n} c_k e^{-kx}$ on $[0, 1]$, since $e^{-jx} e^{-kx} = e^{-(j + k)x}$.
:::

The odd polynomials on $[-1, 1]$ form a linear subspace, but $x \cdot x = x^2$ is not odd, so they do not form an algebra. The intersection of algebras of functions is an algebra of functions. So for each set $S \subseteq C(K)$ there is a smallest algebra that contains $S$. It consists of the polynomials without a constant term in finitely many elements of $S$.

::: proposition prop:sw-closure-algebra (The closure of an algebra)
If $A$ is a subalgebra of $C(K)$, then its closure $\overline A$ in $C(K)$ is a subalgebra of $C(K)$.
:::

::: proof
Let $f, g \in \overline A$ and $c \in \mathbb{R}$, and choose $f_n, g_n \in A$ with $f_n \to f$ and $g_n \to g$ uniformly. Then $f_n + g_n \to f + g$ and $c f_n \to c f$, so $\overline A$ is a linear subspace. The norms $\lVert f_n \rVert_\infty$ are bounded, say by $B$, and
$$ \lVert f_n g_n - f g \rVert_\infty \le \lVert f_n \rVert_\infty \lVert g_n - g \rVert_\infty + \lVert g \rVert_\infty \lVert f_n - f \rVert_\infty \le B \lVert g_n - g \rVert_\infty + \lVert g \rVert_\infty \lVert f_n - f \rVert_\infty . $$
This tends to $0$, so $fg$ is a limit of elements $f_n g_n$ of $A$, and $fg \in \overline A$.
:::

::: lean prop:sw-closure-algebra
:::

## Two necessary conditions

When is a subalgebra $A$ dense in $C(K)$? Suppose that two points $x \ne y$ of $K$ have $f(x) = f(y)$ for all $f \in A$. The set of the functions $h$ with $h(x) = h(y)$ is closed in $C(K)$, since uniform limits keep this equality. So it contains $\overline A$. The function $h = d(\cdot, x)$ is continuous, with $h(x) = 0 \ne h(y)$, so $h$ is not in $\overline A$ and $A$ is not dense. In the same way, if some point $x$ has $f(x) = 0$ for all $f \in A$, then $\overline A$ contains only functions that vanish at $x$, and the constant $1$ is not in $\overline A$.

::: definition def:sw-separates-points (Separating points)
A set $A$ of functions on $K$ **separates points** when for all $x \ne y$ in $K$ some $f \in A$ has $f(x) \ne f(y)$. The set $A$ vanishes at no point of $K$ when for each $x \in K$ some $f \in A$ has $f(x) \ne 0$.
:::

::: lean def:sw-separates-points
:::

So a dense subalgebra separates points and vanishes at no point. The Stone-Weierstrass theorem of @sec:sw-theorem is the converse. An algebra that contains the constants vanishes at no point. An algebra that contains one injective function separates points, as the polynomials on $[a, b]$ do with $x$.

Whether an algebra separates points depends on $K$. @fig:sw-separation shows the even polynomials. On $[-1, 1]$ each of them takes the same value at $a$ and $-a$. On $[0, 1]$ the even polynomial $x^2$ is injective, so the even polynomials separate points there.

::: figure fig:sw-separation {fig=n3-sw-separation width=0.85}
(a) On $[-1, 1]$ the even polynomials $x^2$ and $x^4 - x^2 + \frac12$ take equal values at $-a$ and $a$, as all even polynomials do. They do not separate the two points. (b) On $[0, 1]$ the even polynomial $x^2$ is increasing, and it takes different values at any two points $x_1 < x_2$.
:::

## Two values at two points

The two conditions give each pair of values at each pair of points.

::: lemma lem:sw-two-points (Interpolation at two points)
Let $A$ be a subalgebra of $C(K)$ that separates points and vanishes at no point. Let $x_1 \ne x_2$ be points of $K$, and let $c_1, c_2 \in \mathbb{R}$. Then some $f \in A$ has $f(x_1) = c_1$ and $f(x_2) = c_2$.
:::

::: proof
Choose $g, h, k \in A$ with $g(x_1) \ne g(x_2)$, $h(x_1) \ne 0$ and $k(x_2) \ne 0$. Put
$$ u = g k - g(x_1) k , \qquad v = g h - g(x_2) h . $$
These lie in $A$, since $A$ is closed under products and linear combinations. They satisfy $u(x_1) = 0$, $u(x_2) = \big(g(x_2) - g(x_1)\big) k(x_2) \ne 0$, $v(x_2) = 0$ and $v(x_1) = \big(g(x_1) - g(x_2)\big) h(x_1) \ne 0$. The function
$$ f = \frac{c_1}{v(x_1)} v + \frac{c_2}{u(x_2)} u $$
lies in $A$ and has the values $c_1$ at $x_1$ and $c_2$ at $x_2$.
:::

::: lean lem:sw-two-points
:::

The proof needs no constants in $A$. For the polynomials without a constant term on $[1, 2]$, with $g = h = k = x$, it gives $u = x^2 - x_1 x$ and $v = x^2 - x_2 x$.

::: check chk:sw-algebras
1. Do the polynomials in $x^3$ separate the points of $[-1, 1]$? Does this algebra, without constants, vanish at no point?
2. Do the functions $f \in C[0, 1]$ with $f(0) = f(1)$ form an algebra? Do they separate points?
3. Use the proof of @lem:sw-two-points to find a polynomial $f$ without a constant term with $f(1) = 0$ and $f(2) = 1$.
:::
