---
title: Sudakov's minoration
---

A supremum over a large set can be small if the points of the set are near to each other. If many points are far from each other, then the supremum is large. The comparison with independent variables makes this precise. Let $N(T, d, \varepsilon)$ be the [[covering-number|covering number]] of @def:rmn-covering for the canonical metric $d$ of a process.

::: theorem thm:gcp-sudakov (Sudakov minoration) {lean="none: not in Mathlib"}
There is a universal constant $c > 0$ such that for every centred Gaussian process $(X_t)_{t \in T}$ on a nonempty set $T$ and every $\varepsilon > 0$
$$ \mathbb{E} \sup_{t \in T} X_t \ge c \, \varepsilon \sqrt{\log N(T, d, \varepsilon)} . $$ {#eq:gcp-sudakov}
If $N(T, d, \varepsilon) = \infty$ for some $\varepsilon > 0$, then the left side is $\infty$.
:::

This lower bound is called the **Sudakov minoration**.

::: proof
Let $t_1, \ldots, t_N \in T$ satisfy $d(t_i, t_j) \ge \varepsilon$ for $i \ne j$. For independent standard Gaussian variables $g_i$ the variables $Y_i = \frac{\varepsilon}{\sqrt2} \, g_i$ have the distances $\varepsilon \le d(t_i, t_j)$. By @thm:gcp-sudakov-fernique
$$ \mathbb{E} \sup_{t \in T} X_t \ge \mathbb{E} \max_{i \le N} X_{t_i} \ge \frac{\varepsilon}{\sqrt2} \, \mathbb{E} \max_{i \le N} g_i . $$ {#eq:gcp-separated}
For $N \ge 2$ the ratio $\mathbb{E} \max_{i \le N} g_i / \sqrt{\log N}$ is positive, and it tends to $\sqrt2$ for $N \to \infty$ (@prop:sgv-gaussian-maximum). So it is at least a universal constant $c_1 > 0$. For $N = 1$ both $\mathbb{E} g_1$ and $\log N$ are $0$. Hence the right side of @eq:gcp-separated is at least $c \, \varepsilon \sqrt{\log N}$ with $c = c_1/\sqrt2$.

If $N(T, d, \varepsilon)$ is finite, there are at least $N(T, d, \varepsilon)$ points with distances of at least $\varepsilon$ (@prop:rmn-packing), and @eq:gcp-sudakov follows. If it is infinite, then for each $N$ there are $N$ such points, and the left side is at least $c \, \varepsilon \sqrt{\log N}$ for all $N$.
:::

A numerical integration gives the ratio $0.678$ for $N = 2$, and larger ratios for $3 \le N \le 1{,}000$. @fig:gcp-sudakov compares the bound @eq:gcp-separated with the supremum.

::: figure fig:gcp-sudakov {fig=p8-gcp-sudakov width=0.95 panels=2}
(a) An ellipse with the half axes $1$ and $\frac12$ and $NPTS$ points in it with distances of at least $\varepsilon = 0.4$. (b) The bound @eq:gcp-separated for sets of separated points that a random search found, against $\varepsilon$. The dashed line is the mean of the supremum over the ellipse, $0.966$.
:::

::: example ex:gcp-ball-covering (The ball)
For the unit ball $B$ of $\mathbb{R}^n$ the supremum is $\lvert g \rvert$, with a mean of at most $\sqrt n$. So @thm:gcp-sudakov gives $\log N(B, \varepsilon) \le n/(c\varepsilon)^2$. The volume gives $n \log(1/\varepsilon) \le \log N(B, \varepsilon) \le n \log(1 + 2/\varepsilon)$ (@prop:rmn-volume). For a constant $\varepsilon < 1$ all three bounds have the order $n$. For $\varepsilon \to 0$ the bound from the Gaussian process is far too large, since it does not see that the dimension is finite.
:::

An upper bound for the supremum by covering numbers needs all scales $\varepsilon$ at once. This is the subject of Chapter 10.

## Polytopes with few vertices {#sec:gcp-maurey}

In a high dimension there is also a direct way to small covers. It takes a point of a convex hull as the mean of a random vector.

::: lemma lem:gcp-maurey (Maurey's lemma) {lean="none: not in Mathlib"}
Let $K \subseteq \mathbb{R}^n$ be the convex hull of $V$ points, and let the diameter of $K$ be at most $1$. Then for each $\varepsilon > 0$
$$ N(K, \varepsilon) \le V^{\lceil 1/\varepsilon^2 \rceil} . $$ {#eq:gcp-maurey}
:::

The idea is short. A point $x \in K$ has the form $x = \sum_i \lambda_i v_i$ with vertices $v_i$ and numbers $\lambda_i \ge 0$ of sum $1$. So $x = \mathbb{E} Z$ for the random vertex $Z$ that is $v_i$ with probability $\lambda_i$. The mean of $k = \lceil 1/\varepsilon^2 \rceil$ independent copies of $Z$ is near $x$ with positive probability, and it can take at most $V^k$ values. The proof is @exr:gcp-maurey. The bound does not depend on the dimension $n$. @fig:gcp-maurey shows the values for a triangle.

::: figure fig:gcp-maurey {fig=p8-gcp-maurey width=0.95 panels=2}
(a) The means of three vertices of a triangle, with repetition. The large dot is the mean of $v_1$, $v_1$ and $v_2$. (b) The same for the means of eight vertices. The circles have a point $x$ of the triangle as centre and the radius $1/\sqrt{2k}$ for $k = 3$ and $k = 8$, when the sides have the length $1$.
:::

A polytope with few vertices in the unit ball has a very small volume. If it has $V$ vertices and $4 \log V \le n$, then @exr:gcp-polytope-volume shows
$$ \frac{\operatorname{vol}(K)}{\operatorname{vol}(B)} \le \Big( 4 \sqrt{e} \, \sqrt{\frac{\log V}{n}} \Big)^n . $$ {#eq:gcp-polytope-volume}
For a million vertices in dimension $1{,}000$ the bracket is $0.775$, and its power is less than $10^{-110}$.

::: check chk:gcp-sudakov
1. Let $e_1, e_2, \ldots$ be an orthonormal basis of a Hilbert space and $X_i = g_i$. Why does @eq:gcp-sudakov say that $\mathbb{E} \sup_i g_i = \infty$?
2. The number of centres in @lem:gcp-maurey is finite for the convex hull of a finite set in any dimension. Is this also true for the unit ball of an infinite-dimensional Hilbert space?
:::
