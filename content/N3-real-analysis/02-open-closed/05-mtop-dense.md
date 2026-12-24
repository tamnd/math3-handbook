---
title: Dense sets and separable spaces
---

N1 called a set $D$ of real numbers dense when each interval $(x, y)$ contains a point of $D$ (@def:reals-dense), and proved that $\mathbb{Q}$ is dense (@thm:reals-rationals-dense). In a metric space the balls take the place of the intervals.

::: definition def:mtop-dense (Dense subset)
A set $D \subseteq X$ is a **dense subset** of $X$, or is **dense** in $X$, when $\overline{D} = X$. In other words, each ball $B(x, r)$ of $X$ contains a point of $D$, and each point of $X$ is the limit of a sequence of points of $D$.
:::

::: lean def:mtop-dense
:::

The three forms agree by @def:mtop-closure and @thm:mtop-closure-limits. A dense set lets us reach each point of $X$ as a limit of points of a smaller, simpler set. A computer works with such a set: it stores the rational numbers with finite binary forms, which are dense in $\mathbb{R}$.

::: definition def:mtop-separable (Separable space)
A metric space is **separable** when it has a countable dense subset.
:::

::: lean def:mtop-separable
:::

::: example ex:mtop-separable-spaces (Separable spaces)
1. The set $\mathbb{Q}^n$ of the points with rational coordinates is dense in $\mathbb{R}^n$ with $d_2$, and it is countable by @prop:card-product-countable. Each box $(x_1 - \tfrac{r}{n}, x_1 + \tfrac{r}{n}) \times \dots \times (x_n - \tfrac{r}{n}, x_n + \tfrac{r}{n})$ contains a point of $\mathbb{Q}^n$, and it lies in $B(x, r)$. So $\mathbb{R}^n$ is separable (@fig:mtop-dense-rationals).
2. A discrete space is separable exactly when it is countable. Each ball $B(x, \tfrac12) = \{x\}$ must contain a point of a dense set, so the only dense subset is the whole space.
3. The space $\ell^1$ is separable. Let $D$ be the set of the sequences of rational numbers with only finitely many nonzero terms. Then $D$ is countable by @prop:card-countable-union, as a union over $N$ of copies of $\mathbb{Q}^N$. Given $x \in \ell^1$ and $\varepsilon > 0$, choose $N$ with $\sum_{k > N} |x_k| < \varepsilon/2$, and rational numbers $q_k$ with $|x_k - q_k| < \varepsilon/(2N)$ for $k \le N$. The sequence $q = (q_1, \dots, q_N, 0, 0, \dots)$ lies in $D$, and $d_1(x, q) < \varepsilon$.
4. The space $C[a, b]$ with $d_\infty$ is separable. By the Weierstrass approximation theorem (@thm:weierstrass-approximation), the polynomials are dense. A polynomial $c_0 + c_1 x + \dots + c_m x^m$ is within $\varepsilon$ of the polynomial with rational coefficients $q_k$, if $\sum_k |c_k - q_k| M^k < \varepsilon$ with $M = \max(|a|, |b|, 1)$. The polynomials with rational coefficients form a countable set.
:::

::: figure fig:mtop-dense-rationals {fig=n3-mtop-dense-rationals width=0.75}
Left: the rational numbers with denominators up to 8 on the interval $[0, 1]$, drawn as ticks. Each interval, however short, contains some rational number. Right: the points with rational coordinates and denominators up to 6 in the unit square, and a small disc that contains several of them.
:::

Not every metric space is separable, and the space $\ell^\infty$ of the bounded sequences is the first example of this kind.

::: theorem thm:mtop-linf-not-separable (The bounded sequences are not separable)
The space $\ell^\infty$ is not separable.
:::

::: proof
Let $S$ be the set of the sequences whose terms are all 0 or 1. Each lies in $\ell^\infty$, and by Cantor's diagonal argument $S$ is uncountable (@thm:cantor-diagonal). Two different sequences $s$ and $t$ of $S$ differ at some place, so $d_\infty(s, t) = 1$. Thus the balls $B(s, \tfrac12)$ for $s \in S$ are pairwise disjoint: a point $x$ in $B(s, \tfrac12) \cap B(t, \tfrac12)$ would give $d_\infty(s, t) < 1$. A dense subset $D$ of $\ell^\infty$ has a point in each of these balls. Different balls give different points, so $D$ is uncountable.
:::

The proof shows more: a space with an uncountable set of points at pairwise distance at least $\delta > 0$ is not separable (@fig:mtop-linf-binary). In this sense $\ell^\infty$ is much larger than $\ell^1$ and $C[a, b]$. Chapter 4 proves that each compact metric space is separable. The separable spaces with a complete metric are the setting of much of modern analysis and probability, under the name of Polish spaces [@kechris1995].

::: figure fig:mtop-linf-binary {fig=n3-mtop-linf-binary width=0.8}
Two sequences $s$ and $t$ of 0s and 1s, with their first twelve terms drawn as dots. The ball $B(s, \tfrac12)$ of $\ell^\infty$ holds the sequences whose terms lie in the shaded bars about the terms of $s$, and the same for $t$. At a place where $s$ and $t$ differ, here 3, 6 and 10, the bars do not overlap, so the two balls are disjoint.
:::

::: check chk:mtop-dense
1. Is the set of the irrational numbers dense in $\mathbb{R}$? Is the set $\{ m/2^k : m \in \mathbb{Z}, k \ge 0 \}$?
2. Show that the set $c_{00}$ of the sequences with finitely many nonzero terms is dense in $\ell^1$ and is not dense in $\ell^\infty$.
3. In $\mathbb{Q}$ with the 2-adic distance, is $\mathbb{Z}$ dense? Compute $|\tfrac12 - n|_2$ for an integer $n$.
:::
