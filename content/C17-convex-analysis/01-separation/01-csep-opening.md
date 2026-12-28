---
title: Two closed sets that no functional separates
---

In a Hilbert space two disjoint closed convex sets need not have a separating functional, as @fig:csep-two-sets shows.

## The two sets

Let $e_1, e_2, \dots$ be the unit vectors of $\ell^2$. Group the coordinates in pairs, so that coordinates $2n - 1$ and $2n$ form plane $n$. Put
$$ X = \{ x \in \ell^2 : x_{2n} = 0 \text{ for each } n \} , \qquad Y = \{ y \in \ell^2 : y_{2n} = 2^{-n} y_{2n-1} \text{ for each } n \} , $$ {#eq:csep-opening-sets}
and let $c = \sum_{n \ge 1} 2^{-n} e_{2n}$. Then $c \in \ell^2$, since $\lVert c \rVert^2 = \sum_n 4^{-n} = \frac13$.

The sets $X$ and $Y$ are closed subspaces of $\ell^2$, because each condition $x_{2n} = 0$ or $y_{2n} - 2^{-n} y_{2n-1} = 0$ says that a continuous linear functional vanishes. So $X - c$ is closed and convex.

The sets $X - c$ and $Y$ are disjoint. Let $x - c = y$ with $x \in X$ and $y \in Y$. In plane $n$ this says $x_{2n-1} = y_{2n-1}$ and $-2^{-n} = y_{2n} = 2^{-n} y_{2n-1}$. So $y_{2n-1} = -1$ for each $n$, against $y \in \ell^2$. In plane $n$ the two lines meet at $(-1, -2^{-n})$, but these points together do not form a vector of $\ell^2$.

## No functional separates them

Let $f \in (\ell^2)^*$ and $\alpha \in \mathbb{R}$ with
$$ f(x - c) \le \alpha \le f(y) \qquad (x \in X , \ y \in Y) . $$
We show that $f = 0$, so that no closed hyperplane separates the two sets, even in the weak sense. The reverse inequalities give the same result, with $-f$ in place of $f$.

1. The functional $f$ is bounded below on the subspace $Y$. If $f(y) \ne 0$ for some $y \in Y$, then $f(t y) = t f(y)$ takes all real values as $t$ runs over $\mathbb{R}$. So $f = 0$ on $Y$.
2. In the same way $f(x) \le \alpha + f(c)$ for each $x$ in the subspace $X$, and so $f = 0$ on $X$.
3. The vector $e_{2n-1}$ lies in $X$. The vector $2^n e_{2n-1} + e_{2n}$ lies in $Y$, and so $e_{2n} = (2^n e_{2n-1} + e_{2n}) - 2^n e_{2n-1}$ lies in $X + Y$.
4. So $f$ vanishes on each $e_k$, and hence on the finite sequences $c_{00}$. These are dense in $\ell^2$, and $f$ is continuous. So $f = 0$.

The two sets are not even at a positive distance. Fix $N$, and let
$$ x = -\sum_{k \le N} e_{2k-1} , \qquad y = -\sum_{k \le N} \bigl( e_{2k-1} + 2^{-k} e_{2k} \bigr) . $$
Then $x \in X$, $y \in Y$, and $x - c - y = -\sum_{k > N} 2^{-k} e_{2k}$. So
$$ \lVert x - c - y \rVert = \Bigl( \sum_{k > N} 4^{-k} \Bigr)^{1/2} = \frac{2^{-N}}{\sqrt 3} . $$ {#eq:csep-opening-gap}
The function `Gap` computes this sum, and it returns $2.886751 \cdot 10^{-1}$, $1.804220 \cdot 10^{-2}$ and $5.638186 \cdot 10^{-4}$ for $N = 1, 5, 10$.

```go file=examples/C17/separation/separation.go region=gap
s := 0.0
for k := terms; k > n; k-- { // the planes k > N: x - c - y = -2^{-k} e_{2k}
    t := math.Ldexp(1, -k)
    s += t * t
}
return math.Sqrt(s)
```

The near pairs escape to infinity: $\lVert x \rVert = \sqrt N$. So the difference set $(X - c) - Y$ is convex, it does not contain $0$, and $0$ lies in its closure. A strict separation of $0$ from this set is impossible, and @sec:csep-recession explains why it is not closed.

## The finite pieces

Cut the example after plane $N$. Let $X_N$ and $Y_N$ be the parts of $X$ and $Y$ in the first $2N$ coordinates. In plane $k$ the line of $Y$ is spanned by the unit vector
$$ u_k = \frac{e_{2k-1} + 2^{-k} e_{2k}}{\sqrt{1 + 4^{-k}}} , $$
which makes the angle $\arctan 2^{-k}$ with the line of $X$. Let $c_N$ keep the first $2N$ entries of $c$. In $\mathbb{R}^{2N}$ the pieces $X_N - c_N$ and $Y_N$ meet, at the point with the coordinates $-1$ and $-2^{-k}$ in plane $k$. Also $X_N + Y_N = \mathbb{R}^{2N}$, so no nonzero functional vanishes on both subspaces. The table below measures how close $Y_N$ comes to $X_N$, and what this costs a functional that vanishes on $X$.

The function `Opening` computes this angle, the least angle between a unit vector of $Y_N$ and the subspace $X_N$. It also computes the least norm of a functional that vanishes on $X$ and takes the value $1$ at $u_N$. By @prop:hahn-distance this norm is $1 / \operatorname{dist}(u_N, X_N)$.

```go file=examples/C17/separation/separation.go region=opening
bx := basisX(n)
res := make([][]float64, n) // the parts of u_1, ..., u_N orthogonal to X_N
for k := 1; k <= n; k++ {
    res[k-1] = residual(unitY(n, k), bx)
}
// dist(y, X_N)^2 = c^T G c for y = sum c_k u_k, |c| = 1, G the Gram matrix
g := make([][]float64, n)
for i := range g {
    g[i] = make([]float64, n)
    for j := range g[i] {
        g[i][j] = dot(res[i], res[j])
    }
}
sinAngle := math.Sqrt(minEigen(g))
// the least norm of f with f = 0 on X_N and f(u_N) = 1
norm := 1 / math.Sqrt(dot(res[n-1], res[n-1]))
```

For $N = 1, 2, 6, 12$ the output is as follows.

| $N$ | angle | norm | norm$/2^N$ |
| --- | --- | --- | --- |
| $1$ | $4.636476 \cdot 10^{-1}$ | $2.236068$ | $1.118034$ |
| $2$ | $2.449787 \cdot 10^{-1}$ | $4.123106$ | $1.030776$ |
| $6$ | $1.562373 \cdot 10^{-2}$ | $64.00781$ | $1.000122$ |
| $12$ | $2.441406 \cdot 10^{-4}$ | $4096.000$ | $1.000000$ |

The angle is $\arctan 2^{-N}$, and the norm is $\sqrt{1 + 4^N}$. The part of $u_N$ orthogonal to $X_N$ is a multiple of $e_{2N}$, so it is orthogonal to all of $X$, and $\operatorname{dist}(u_N, X) = \operatorname{dist}(u_N, X_N)$. So a bounded $f$ that vanishes on $X$ has $\lvert f(u_N) \rvert \le \lVert f \rVert / \sqrt{1 + 4^N}$. It sees the far planes of $Y$ less and less, and no bounded functional vanishes on $X$ and is $1$ at each $u_N$.

## The right hypothesis

In $\mathbb{R}^n$ any two disjoint nonempty convex sets are separated by a hyperplane (@prop:cvxs-disjoint-separation). In infinite dimension this needs more, and three kinds of hypotheses work.

1. One of the sets has an interior point (@thm:csep-separation), or a point of its algebraic interior (@thm:csep-core-separation).
2. One set is compact and the other is closed (@thm:csep-separation).
3. The difference of the two sets is closed (@sec:csep-recession, after @thm:csep-dieudonne).

In the example none of them holds. The subspaces $X$ and $Y$ have no interior points, their closed balls are not compact (@cor:nsp-compact-ball), and $(X - c) - Y$ is not closed.

::: check chk:csep-opening
1. Show that the vector $(1, \frac12, 1, \frac14, 1, \frac18, \dots)$ is not in $\ell^2$, and give the vector of $Y$ with $y_1 = y_3 = 1$ and $y_k = 0$ for $k \ne 1, 2, 3, 4$.
2. Find $x \in X$ and $y \in Y$ with $\lVert x - c - y \rVert < 10^{-3}$.
3. Do the closed subspaces $X$ and $Y$ meet in a point other than $0$? Is $X + Y$ closed?
:::
