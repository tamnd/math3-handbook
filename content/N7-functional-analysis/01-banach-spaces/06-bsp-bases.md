---
title: Separability and bases
---

A metric space is [[separable-space|separable]] when it has a countable dense subset (@def:mtop-separable). Most spaces of this book are separable, and then a countable family of simple elements approximates every element.

- $\ell^p$ for $p < \infty$, and $c_0$. Given $x$ and $\varepsilon > 0$, take $N$ with a tail $\sum_{k > N} |x_k|^p < \varepsilon^p$, or with $|x_k| < \varepsilon$ for $k > N$ in $c_0$. Then change $x_1, \dots, x_N$ to nearby rationals. So the sequences of $c_{00}$ with rational terms are dense.
- $C[0, 1]$, where the polynomials with rational coefficients are dense (@cor:sw-separable).
- $L^p(\mathbb{R}^n)$ for $p < \infty$. The step functions are dense (@thm:lsp-dense), and each step function is close to one with rational values on boxes with rational corners.

## A space that is not separable

N3 proved that $\ell^\infty$ is not separable (@thm:mtop-linf-not-separable). Two different sequences of zeros and ones are at distance $1$, and there are uncountably many of them. @fig:bsp-nonseparable shows eight of them, through their first three terms.

::: figure fig:bsp-nonseparable {fig=n7-bsp-nonseparable width=0.45}
The cube $[0, 1]^3$ with its eight corners, labelled by three digits $0$ or $1$. A corner gives the first three terms of a sequence of zeros and ones. Any two corners are at distance $1$ in the max norm, along an edge and along the dashed diagonal from $000$ to $111$ alike.
:::

::: proposition prop:bsp-ellinfty-nonseparable (Two spaces that are not separable)
The spaces $\ell^\infty$ and $L^\infty[0, 1]$ are not separable.
:::

::: proof
The case of $\ell^\infty$ is @thm:mtop-linf-not-separable. In $L^\infty[0, 1]$, take the functions $f_t = \mathbf{1}_{[0, t]}$ for $0 < t \le 1$. For $s < t$, $|f_t - f_s| = 1$ on the interval $(s, t]$ of positive measure, so $\lVert f_t - f_s \rVert_\infty = 1$. So the open balls of radius $\frac12$ about the $f_t$ are disjoint. A dense set has a point in each of these uncountably many balls, so it is not countable.
:::

::: lean prop:bsp-ellinfty-nonseparable
:::

## Schauder bases

::: definition def:bsp-schauder-basis (Schauder basis)
A sequence $(e_n)_{n \ge 1}$ in a Banach space $X$ is a **Schauder basis** if each $x \in X$ has exactly one expansion $x = \sum_{n = 1}^\infty a_n e_n$ with real $a_n$, where the series converges in norm.
:::

::: lean def:bsp-schauder-basis
:::

The order of the terms matters, since the series need not converge absolutely. The unit vectors $e_n$ form a Schauder basis of $\ell^p$ for $p < \infty$ and of $c_0$. The partial sum $\sum_{n \le N} x_n e_n$ differs from $x$ by the tail of $x$, which tends to $0$. The coefficients are unique, since the $k$-th term of a sum $\sum a_n e_n$ that converges in norm is $a_k$. In $\ell^\infty$ the unit vectors are not a basis: each finite combination of them is at distance at least $1$ from $\mathbf{1} = (1, 1, \ldots)$.

The space $c$ has the Schauder basis $\mathbf{1}, e_1, e_2, \ldots$ (@exr:bsp-basis-c).

## The Faber-Schauder system

A basis of $C[0, 1]$ is built from hats. For $j \ge 0$ and $0 \le k < 2^j$, the hat $h_{j,k}$ of level $j$ and place $k$ is the function that is $0$ outside $[k 2^{-j}, (k + 1) 2^{-j}]$, $1$ at the midpoint of this interval, and linear on each half. The **Faber-Schauder system** is the sequence
$$ 1, \; x, \; h_{0,0}, \; h_{1,0}, \; h_{1,1}, \; h_{2,0}, \dots, h_{2,3}, \; h_{3,0}, \dots $$
with the levels in order and the places in order inside a level. @fig:bsp-faber-schauder shows its first seven hats.

::: figure fig:bsp-faber-schauder {fig=n7-bsp-faber-schauder width=0.95}
The hats of levels $0$, $1$ and $2$ of the Faber-Schauder system: one hat on $[0, 1]$, two on the halves, and four on the quarters. Each hat has height $1$ at the midpoint of its interval.
:::

The coefficients of a function $f \in C[0, 1]$ come from its values at the dyadic points $m/2^n$. Let $L_n f$ be the broken line through the points $(m/2^n, f(m/2^n))$, $m = 0, \dots, 2^n$, the interpolant of $f$ of level $n$. Then $L_0 f = f(0) + (f(1) - f(0)) x$. The difference $L_{j+1} f - L_j f$ is a broken line that vanishes at the points $m/2^j$, so it is a sum of hats of level $j$. Its value at the midpoint of a hat gives the coefficient
$$ a_{j,k} = f\big((2k + 1) 2^{-j-1}\big) - \tfrac12 \big( f(k 2^{-j}) + f((k + 1) 2^{-j}) \big) , $$
and $L_n f = f(0) + (f(1) - f(0)) x + \sum_{j < n} \sum_k a_{j,k} h_{j,k}$.

::: example ex:bsp-faber-square (The parabola)
For $f(x) = x^2$ and a hat on $[l, r]$ with $r - l = 2^{-j}$, the coefficient is $\big(\frac{l + r}{2}\big)^2 - \frac{l^2 + r^2}{2} = -\frac{(r - l)^2}{4} = -4^{-j-1}$. On a cell $[l, r]$ of width $2^{-n}$, $L_n f(x) - f(x) = (x - l)(r - x)$, so $\lVert L_n f - f \rVert_\infty = 4^{-n-1}$. Each new level divides the error by $4$. @fig:bsp-interpolants shows $L_1 f$, $L_2 f$ and the gaps.
:::

::: figure fig:bsp-interpolants {fig=n7-bsp-interpolants width=0.95}
Left: $f(x) = x^2$ with its broken lines $L_1 f$ and $L_2 f$, which agree with $f$ at the dyadic points. Right: the gaps $L_n f - f$ for $n = 1, \dots, 4$. Each curve has twice as many arches as the row before, a quarter as high: $\frac1{16}$, $\frac1{64}$, $\frac1{256}$ and $\frac1{1024}$.
:::

::: theorem thm:bsp-faber-schauder (Faber-Schauder basis)
The Faber-Schauder system is a Schauder basis of $C[0, 1]$. The coefficients of $f$ are $f(0)$, $f(1) - f(0)$ and the numbers $a_{j,k}$.
:::

::: proof
1. A partial sum of the series of $f$ with at least one hat stops after a hat $h_{n,k}$. It is $L_n f$ plus the hats $h_{n,0}, \dots, h_{n,k}$ with their coefficients, so it is the broken line through the points of $f$ at the dyadic points $m 2^{-n-1}$ in $[0, (k + 1) 2^{-n}]$ and $m 2^{-n}$ in the rest of $[0, 1]$. Neighbouring points are at most $2^{-n}$ apart.
2. Let $g$ be a broken line through the points of $f$ at nodes at most $\eta$ apart. On a piece $[u, v]$, the value $g(x)$ lies between $f(u)$ and $f(v)$, so $|g(x) - f(x)| \le \max(|f(u) - f(x)|, |f(v) - f(x)|)$. By uniform continuity this tends to $0$ with $\eta$, uniformly in $x$. With step 1, the partial sums converge to $f$ in $C[0, 1]$.
3. For uniqueness, let a series $b_0 + b_1 x + \sum b_{j,k} h_{j,k}$ in the order of the system converge uniformly to $0$. All hats vanish at $0$ and $1$, so $b_0 = 0$ and $b_0 + b_1 = 0$. At the midpoint $t = (2k + 1) 2^{-j-1}$ of $h_{j,k}$, each later hat vanishes. A hat $h_{j,k'}$ with $k' > k$ is $0$ outside $[k' 2^{-j}, (k' + 1) 2^{-j}]$, which does not contain $t$. A hat of level $j' > j$ is $0$ at $t$, since $t$ is a multiple of $2^{-j'}$. So the value of the series at $t$ is $b_{j,k}$ plus earlier terms. By induction along the order, every coefficient is $0$. Apply this to the difference of two expansions of $f$.
:::

::: lean thm:bsp-faber-schauder
:::

The algorithm computes the coefficients of the levels below $n$ from the $2^n + 1$ values $f(m/2^n)$.

::: algorithm alg:bsp-faber (The Faber-Schauder coefficients)
1. given $f$ on $[0, 1]$ and a level $n$
2. let $a_0 = f(0)$ and $a_1 = f(1) - f(0)$
3. for $j = 0, \dots, n - 1$
4. | let $w = 2^{-j}$
5. | for $k = 0, \dots, 2^j - 1$
6. | | let $a_{j,k} = f(kw + w/2) - \frac12 (f(kw) + f(kw + w))$
7. return $a_0$, $a_1$ and the $a_{j,k}$
:::

```go file=examples/N7/normspace/normspace.go region=faber
a0, a1 = f(0), f(1)-f(0)
c = make([][]float64, n)
for j := 0; j < n; j++ {
    w := math.Ldexp(1, -j) // the width of a hat of level j
    c[j] = make([]float64, 1<<j)
    for k := range c[j] {
        l := float64(k) * w
        c[j][k] = f(l+w/2) - (f(l)+f(l+w))/2
    }
}
return a0, a1, c
```

The tests check that the series of these coefficients equals $L_n f$, that every coefficient of $x^2$ at level $j$ is $-4^{-j-1}$, and that $\lVert L_n x^2 - x^2 \rVert_\infty = 4^{-n-1}$.

## Bases give separability

::: theorem thm:bsp-basis-separable (A basis makes a space separable)
A Banach space with a Schauder basis is separable.
:::

::: proof
Let $(e_n)$ be a Schauder basis of $X$. The finite sums $\sum_{n \le N} q_n e_n$ with rational $q_n$ form a countable set $D$. Given $x = \sum a_n e_n$ and $\varepsilon > 0$, take $N$ with $\lVert x - \sum_{n \le N} a_n e_n \rVert < \varepsilon/2$. Then take rationals $q_n$ with $|a_n - q_n| \, \lVert e_n \rVert < \varepsilon/(2N)$ for $n \le N$. The triangle inequality gives $\lVert x - \sum_{n \le N} q_n e_n \rVert < \varepsilon$, so $D$ is dense.
:::

::: lean thm:bsp-basis-separable
:::

So $\ell^\infty$ and $L^\infty[0, 1]$ have no Schauder basis. Banach asked in his book of 1932 whether each separable Banach space has a Schauder basis [@banach1932]. Enflo answered no in 1973 [@enflo1973]. He built a separable Banach space without the following weaker property. A Banach space $X$ has the **approximation property** if it has the following property for each compact set $K \subseteq X$ and each $\varepsilon > 0$. There is a bounded operator $T$ on $X$ with a range of finite dimension and $\lVert T x - x \rVert < \varepsilon$ for all $x \in K$. A space with a Schauder basis has the approximation property. The proof bounds the partial sum maps by the open mapping theorem and the uniform boundedness principle of Chapter 5, and we only state the result here.

::: check chk:bsp-bases
1. Find the Faber-Schauder coefficients of $f(x) = |2x - 1|$.
2. Show that the sequences of zeros and ones with only finitely many ones form a countable set. Why does this not contradict @prop:bsp-ellinfty-nonseparable?
3. Is $(e_1, e_1 + e_2, e_1 + e_2 + e_3, \ldots)$ a Schauder basis of $c_0$?
:::
