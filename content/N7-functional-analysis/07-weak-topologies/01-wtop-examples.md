---
title: Bounded sequences with no convergent subsequence
---

In $\mathbb{R}^m$ each bounded sequence has a convergent subsequence (@prop:cpt-rm-sequential). Much of analysis rests on this fact: a continuous function on a closed bounded set has a minimum, and an approximate solution of an equation gives an exact one in the limit. In an infinite-dimensional normed space the closed unit ball is not compact (@cor:nsp-compact-ball), and this section shows what remains.

## Orthonormal sequences

::: proposition prop:wtop-orthonormal (Orthonormal sequences)
Let $(e_n)$ be an orthonormal sequence in a Hilbert space $H$.

1. $\lVert e_n - e_m \rVert = \sqrt2$ for $n \ne m$, so no subsequence of $(e_n)$ converges in norm.
2. $\langle e_n, y \rangle \to 0$ for each $y \in H$. So $f(e_n) \to 0$ for each $f \in H^*$.
:::

::: proof
For $n \ne m$, $\lVert e_n - e_m \rVert^2 = \lVert e_n \rVert^2 + \lVert e_m \rVert^2 = 2$ by Pythagoras. A convergent subsequence would be a Cauchy sequence, and its terms are at the distance $\sqrt2$ from each other. By Bessel's inequality (@prop:hilb-bessel), $\sum_n |\langle e_n, y \rangle|^2 \le \lVert y \rVert^2$. The terms of a convergent series tend to $0$, so $\langle e_n, y \rangle \to 0$. Each $f \in H^*$ is $f(x) = \langle y, x \rangle$ for some $y \in H$ (@thm:hilb-riesz-frechet).
:::

::: lean prop:wtop-orthonormal
:::

The numbers $\langle e_n, y \rangle$ are the coefficients of $y$ in the orthonormal system. Part 2 says that the coefficients of a vector of $H$ tend to $0$, and the speed depends on $y$. For $y_k = 1/k$ in $\ell^2$, $\langle e_n, y \rangle = 1/n$, as in @fig:wtop-opening. For $y_k = 1/(\sqrt{k} \log(k + 1))$ the decay is slower, and no single rate holds for all $y$.

A computer sees only finitely many coordinates. The next algorithm computes pairings in $\ell^2$ with the first $N$ coordinates of each vector.

::: algorithm alg:wtop-pairings (Pairings with a fixed vector)
1. given the number $m$ of vectors, the number $N$ of coordinates, the coordinates $x_n(k)$ of the vectors $x_1, \dots, x_m$, and $y_1, \dots, y_N$
2. for $n = 1, \dots, m$, return $p_n = \sum_{k=1}^{N} x_n(k) \, y_k$
:::

```go file=examples/N7/weak/weak.go region=pairings
p := make([]float64, m)
for n := 1; n <= m; n++ {
    s := 0.0
    for k := 1; k <= len(y); k++ {
        s += x(n, k) * y[k-1]
    }
    p[n-1] = s
}
```

For $x_n = e_n$ and $n \le N$ the algorithm returns $p_n = y_n$ exactly. For the averages $\frac1n (e_1 + \dots + e_n)$ of Section 7.3 it returns $\frac1n (y_1 + \dots + y_n)$, which also tends to $0$.

::: example ex:wtop-sin (Fast oscillations)
In $L^2[0, 2\pi]$ the functions $\sin(n x)/\sqrt{\pi}$ form an orthonormal sequence. By @prop:wtop-orthonormal, $\int_0^{2\pi} g(x) \sin(n x) \, dx \to 0$ for each $g \in L^2[0, 2\pi]$. For $g(x) = x$, an integration by parts gives
$$ \int_0^{2\pi} x \sin(n x) \, dx = \Big[ -\frac{x \cos(n x)}{n} \Big]_0^{2\pi} + \frac1n \int_0^{2\pi} \cos(n x) \, dx = -\frac{2\pi}{n} . $$
@fig:wtop-sin shows three of the functions and these integrals. Each $\sin(n x)$ has the norm $\sqrt{\pi}$. For large $n$ its positive and negative parts nearly cancel against a fixed $g$, since $g$ changes little over one period.
:::

::: figure fig:wtop-sin {fig=n7-wtop-sin width=0.95}
Left: $\sin(n x)$ on $[0, 2\pi]$ for $n = 1$, $4$ and $16$. Right: the integrals $\int_0^{2\pi} x \sin(n x) \, dx$ for $n = 1, \dots, 20$, which tend to $0$ like $1/n$.
:::

## Sums of unit vectors in $c_0$

In $c_0$, let $s_n = e_1 + \dots + e_n = (1, \dots, 1, 0, 0, \ldots)$. Each $f \in c_0^*$ is $f(x) = \sum_k a_k x_k$ for some $a \in \ell^1$ (@sec:bop-dual). So
$$ f(s_n) = a_1 + \dots + a_n \to \sum_{k = 1}^\infty a_k , $$ {#eq:wtop-sums-c0}
and the numbers $f(s_n)$ converge for each $f$. But no $s \in c_0$ has $f(s) = \sum_k a_k$ for all $a \in \ell^1$. With $a = e_k$ this would give $s_k = 1$ for each $k$, and $(1, 1, \ldots) \notin c_0$. The limit exists as a functional on $c_0^* = \ell^1$, namely the sequence $\mathbf{1} = (1, 1, \ldots)$ of $\ell^\infty$, which lies in the bidual and not in $c_0$. Section 7.6 returns to this example.

## The plan

These examples suggest a weaker convergence: $x_n$ tends to $x$ if $f(x_n) \to f(x)$ for each $f \in X^*$. Section 7.2 defines the weak topology of $X$, the topology of this convergence. Its open sets are few, so a sequence has more chances to converge, and a set has more chances to be compact. Section 7.3 shows that closed convex sets keep their closedness. Section 7.4 defines the weak-star topology of $X^*$, which is coarser still, and Section 7.5 proves the Banach-Alaoglu theorem: the closed unit ball of $X^*$ is compact for it. Section 7.6 finds when the closed unit ball of $X$ itself is weakly compact, and Section 7.7 studies the extreme points of compact convex sets.

::: check chk:wtop-examples
1. Let $(e_n)$ be the unit vectors of $\ell^2$. Find $\langle e_n, y \rangle$ for $y = (1, -\frac12, \frac14, -\frac18, \ldots)$.
2. In @ex:wtop-sin, find $\int_0^{2\pi} \sin(n x) \, dx$ and $\int_0^{2\pi} \sin(n x)^2 \, dx$ for $n \ge 1$. Does $\sin(n x)$ tend to $0$ in the norm of $L^2[0, 2\pi]$?
3. Let $a_k = (-1)^{k+1}/k$. Find the limit of $f(s_n)$ in @eq:wtop-sums-c0.
:::
