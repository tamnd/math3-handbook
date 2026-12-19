---
title: Spaces of functions and sequences
---

A [[normed-space|normed space]] is a vector space $X$ with a norm $\lVert \cdot \rVert$ (@def:nsp-normed-space). The norm gives the distance $\lVert x - y \rVert$, and with it limits, continuity and Cauchy sequences. This section lists the normed spaces of the book.

## Functions on an interval

The first example is $C[0, 1]$, the continuous functions on $[0, 1]$ with the sup norm $\lVert f \rVert_\infty = \max_{0 \le x \le 1} |f(x)|$. Convergence in this norm is uniform convergence. G1, Chapter 12 promised that $C(K)$ with this norm is the basic example of this book, for each compact space $K$.

The same functions also have the norms $\lVert f \rVert_1 = \int_0^1 |f|$ and $\lVert f \rVert_2 = \big( \int_0^1 |f|^2 \big)^{1/2}$ of the opening. They measure a gap by its area, not by its height. A tall thin spike has a large sup norm and a small $\lVert \cdot \rVert_1$ norm, so these norms give different limits. N6 completes the continuous functions in $\lVert \cdot \rVert_p$ to the space $L^p[0, 1]$, and for each measure $\mu$ it gives the Banach space $L^p(\mu)$ with $1 \le p \le \infty$.

## Sequences

For $1 \le p < \infty$, $\ell^p$ is the space of the real sequences $x = (x_1, x_2, \ldots)$ with
$$ \lVert x \rVert_p = \Big( \sum_{k = 1}^\infty |x_k|^p \Big)^{1/p} < \infty , $$
and $\ell^\infty$ is the space of the bounded sequences with $\lVert x \rVert_\infty = \sup_k |x_k|$. The space $\ell^p$ is $L^p$ of counting measure on $\mathbb{N}$, and the inequality of Minkowski is its triangle inequality. Three subspaces of $\ell^\infty$ have their own names:

- $c$, the convergent sequences;
- $c_0$, the sequences with $x_k \to 0$, the **space of null sequences**;
- $c_{00}$, the sequences with only finitely many terms not $0$.

All three have the norm $\lVert \cdot \rVert_\infty$. The unit vector $e_n$ has $1$ in place $n$ and $0$ elsewhere, and $c_{00}$ is the span of the $e_n$.

::: example ex:bsp-inclusions (The sequence spaces in a row)
For $1 \le p < r \le \infty$, part 2 of @prop:lsp-inclusions gives $\lVert x \rVert_r \le \lVert x \rVert_p$, so $\ell^p \subseteq \ell^r$. A sequence of $\ell^p$ with $p < \infty$ tends to $0$. So
$$ c_{00} \subseteq \ell^1 \subseteq \ell^p \subseteq \ell^r \subseteq c_0 \subseteq c \subseteq \ell^\infty \qquad (1 < p < r < \infty) . $$
Each inclusion is strict. The sequence $x_k = k^{-1/2}$ lies in $\ell^3$, since $\sum k^{-3/2}$ converges, but not in $\ell^2$, since $\sum k^{-1}$ diverges. In the same way $x_k = k^{-1/p}$ lies in $\ell^r$ but not in $\ell^p$. The sequence $(1, 1, \ldots)$ lies in $c$ but not in $c_0$, and $((-1)^k)$ lies in $\ell^\infty$ but not in $c$.
:::

@fig:bsp-unit-balls shows the unit balls $\{\lVert x \rVert_p \le 1\}$ in the plane $\mathbb{R}^2$. They grow with $p$, as the inequality $\lVert x \rVert_r \le \lVert x \rVert_p$ says. All of them are convex, since a norm satisfies the triangle inequality. Their shapes differ: the balls for $p = 1$ and $p = \infty$ have corners and flat sides, and the balls for $1 < p < \infty$ have neither. @sec:bsp-convexity shows that the flat sides decide the questions of nearest points.

::: figure fig:bsp-unit-balls {fig=n7-bsp-unit-balls width=0.55}
The unit spheres $|x_1|^p + |x_2|^p = 1$ in the plane for $p = 1, 1.5, 2, 4$ and the square $\max(|x_1|, |x_2|) = 1$ for $p = \infty$. The dots are the points $(t, t)$ with $t = 2^{-1/p}$, which move out as $p$ grows.
:::

For a large $p$, the powers $|x_k|^p$ in the definition of $\lVert x \rVert_p$ overflow on a computer, although the norm itself is small. The remedy is to divide by the largest entry first.

::: algorithm alg:bsp-pnorm (The norm in $\ell^p$ of a finite sequence)
1. given $x_1, \dots, x_n$ and $1 \le p \le \infty$
2. let $m = \max_k |x_k|$
3. if $m = 0$ or $p = \infty$, return $m$
4. let $s = \sum_k (|x_k|/m)^p$
5. return $m \, s^{1/p}$
:::

Each $|x_k|/m$ lies in $[0, 1]$, and one of them is $1$, so $1 \le s \le n$ and no step overflows.

```go file=examples/N7/normspace/normspace.go region=pnorm
m := 0.0
for _, v := range x {
    m = math.Max(m, math.Abs(v))
}
if m == 0 || math.IsInf(p, 1) {
    return m
}
s := 0.0
for _, v := range x {
    s += math.Pow(math.Abs(v)/m, p)
}
return m * math.Pow(s, 1/p)
```

The tests check $\lVert (3, 4) \rVert_1 = 7$ and $\lVert (3, 4) \rVert_2 = 5$, and they check that $p = 1000$ gives a number near $4$ with no overflow.

## Four operators and the plan

The book has four running operators: the Volterra operator $V$, the right shift $S$, the multiplication operator $M$ and the operator $K$ of the string. They act on $L^2[0, 1]$ and on $\ell^2$, two spaces of this section. Chapter 3 computes their norms.

The plan of the chapter is as follows. @sec:bsp-complete proves that the spaces above are complete. @sec:bsp-finite-dim recalls what finite dimension gives. @sec:bsp-quotient builds quotients and complements, @sec:bsp-convexity studies the shape of the unit ball, @sec:bsp-bases studies bases, and @sec:bsp-isomorphism compares spaces by isomorphisms.

::: check chk:bsp-examples
1. Find $\lVert x \rVert_1$, $\lVert x \rVert_2$ and $\lVert x \rVert_\infty$ for $x = (2^{-k})_{k \ge 1}$.
2. Give a sequence that lies in $\ell^2$ but not in $\ell^1$.
3. Find $\lVert f \rVert_\infty$ and $\lVert f \rVert_1$ for $f(x) = \max(0, 1 - nx)$ on $[0, 1]$. What happens as $n \to \infty$?
:::
