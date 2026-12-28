---
title: Carathéodory's theorem
---

Take the hexagon with the corners
$$x_1 = (2, 0),\ x_2 = (1, 2),\ x_3 = (-1, 2),\ x_4 = (-2, 0),\ x_5 = (-1, -2),\ x_6 = (1, -2).$$
The origin is their average, $0 = \frac16(x_1 + \dots + x_6)$. The six points satisfy the affine relation
$$x_1 - x_2 + x_3 - x_4 + x_5 - x_6 = 0, \qquad 1 - 1 + 1 - 1 + 1 - 1 = 0.$$
Subtract $t$ times this relation from the average. The coefficients become $\frac16 - t$ at $x_1, x_3, x_5$ and $\frac16 + t$ at $x_2, x_4, x_6$, and their sum stays $1$. At $t = \frac16$ three coefficients are $0$, and $0 = \frac13(x_2 + x_4 + x_6)$. So three corners are enough (@fig:cvxh-caratheodory). This step works for each set of points, and it is the proof of the next theorem.

::: figure fig:cvxh-caratheodory {fig=g26-cvxh-caratheodory width=0.9}
The centre of a hexagon as a convex combination of fewer and fewer corners. Left: all six corners, each with the coefficient $1/6$. Middle: the triangle $x_2 x_4 x_6$, each corner with the coefficient $1/3$. Right: the segment $x_1 x_4$, each end with the coefficient $1/2$.
:::

::: theorem thm:cvxh-caratheodory (Carathéodory's theorem) {lean="none: Mathlib has it as eq_pos_convex_span_of_mem_convexHull"}
Let $A \subseteq \mathbb{R}^n$ and $x \in \operatorname{conv} A$. Then $x$ is a convex combination of affinely independent points of $A$. So $x$ is a convex combination of at most $\dim A + 1$ points of $A$, and in particular of at most $n + 1$ points.
:::

::: proof
By @prop:cvxh-combinations we can write $x = \lambda_1 x_1 + \dots + \lambda_m x_m$ with $x_i \in A$, $\lambda_i \ge 0$ and $\sum_i \lambda_i = 1$. Choose such a combination with $m$ as small as possible. Then all $\lambda_i > 0$, since a point with the coefficient $0$ could be dropped.

Suppose that the points have an affine relation $(\mu_i)$ with not all $\mu_i = 0$. Since $\sum_i \mu_i = 0$, some $\mu_i$ is positive. Let $t$ be the least of the numbers $\lambda_i/\mu_i$ with $\mu_i > 0$. Then
$$x = \sum_{i=1}^{m} (\lambda_i - t\mu_i) x_i, \qquad \sum_{i=1}^{m} (\lambda_i - t\mu_i) = 1.$$
All new coefficients are nonnegative, and at least one of them is $0$. This gives a combination with fewer points, against the choice of $m$. So $x_1, \dots, x_m$ are affinely independent. They lie in $\operatorname{aff} A$, so $m \le \dim A + 1$ by @lem:cvxh-affine-relation.
:::

The bound is sharp. Let $x_0, \dots, x_n$ be affinely independent, and let $b$ be their barycentre. Suppose that $b = \sum_{i \ne j} \lambda_i x_i$ for some $j$, a convex combination without $x_j$. Put $\lambda_j = 0$. Then the numbers $\frac{1}{n+1} - \lambda_i$ are an affine relation of the $x_i$, and the one at $i = j$ is not $0$. This is impossible, so $b$ needs all $n + 1$ points.

The same idea works for cones. The positive hull $\operatorname{pos} A$ of $A \subseteq \mathbb{R}^n$ is the set of all sums $\sum_i \lambda_i x_i$ of finitely many points $x_i \in A$ with $\lambda_i \ge 0$. The empty sum is $0$, so $\operatorname{pos} \varnothing = \{0\}$.

::: corollary cor:cvxh-caratheodory-cone (Carathéodory's theorem for cones) {lean="none: Mathlib does not have this form"}
Let $A \subseteq \mathbb{R}^n$ and $x \in \operatorname{pos} A$. Then $x = \sum_i \lambda_i x_i$ with $\lambda_i > 0$ and linearly independent points $x_i \in A$. So at most $n$ points are enough.
:::

::: proof
Write $x = \sum_{i=1}^{m} \lambda_i x_i$ with $x_i \in A$, $\lambda_i \ge 0$, and $m$ as small as possible. For $x = 0$ we get $m = 0$. Otherwise all $\lambda_i > 0$. Suppose that $\sum_i \mu_i x_i = 0$ with not all $\mu_i = 0$. Replace $\mu$ by $-\mu$ if needed, so that some $\mu_i > 0$. With the least $t$ of the numbers $\lambda_i/\mu_i$ for $\mu_i > 0$, the combination $\sum_i (\lambda_i - t\mu_i) x_i = x$ has nonnegative coefficients and fewer points. This is impossible. So the $x_i$ are linearly independent, and $m \le n$ by @thm:exchange.
:::

For example, $(2, 3) = 2 \cdot (1, 1) + 1 \cdot (0, 1)$ uses two of the three points $(1, 1)$, $(0, 1)$ and $(1, 0)$. The bound $n$ is sharp: the point $(1, \dots, 1) = e_1 + \dots + e_n$ of $\operatorname{pos}\{e_1, \dots, e_n\}$ needs all $n$ vectors, since the coordinates of a vector in the basis $e_1, \dots, e_n$ are unique.

## Compact and closed sets

::: corollary cor:cvxh-hull-compact (The hull of a compact set is compact) {lean="none: Mathlib has it as Set.Finite.isCompact_convexHull for finite sets, and this chapter proves the general case"}
Let $K \subseteq \mathbb{R}^n$ be compact. Then $\operatorname{conv} K$ is compact.
:::

::: proof
If $K = \varnothing$, then $\operatorname{conv} K = \varnothing$. Let $K \ne \varnothing$, and let $\Delta$ be the set of $\lambda \in \mathbb{R}^{n+1}$ with $\lambda_i \ge 0$ and $\sum_i \lambda_i = 1$. Define $F \colon K^{n+1} \times \Delta \to \mathbb{R}^n$ by
$$F(x_0, \dots, x_n, \lambda) = \lambda_0 x_0 + \dots + \lambda_n x_n.$$
Each value of $F$ lies in $\operatorname{conv} K$. Conversely, by @thm:cvxh-caratheodory each point of $\operatorname{conv} K$ is a combination of at most $n + 1$ points of $K$. We add points with the coefficient $0$ until there are $n + 1$ of them, so the point is a value of $F$. The domain of $F$ is closed and bounded, so it is compact by @thm:heine-borel. Let $y_k = F(z_k)$ be a sequence in $\operatorname{conv} K$. By @def:compact-rn some subsequence $z_{k_j}$ tends to a point $z$ of the domain. Since $F$ is continuous, $y_{k_j}$ tends to $F(z) \in \operatorname{conv} K$. So $\operatorname{conv} K$ is compact.
:::

The hull of a closed set need not be closed. Let $A$ be the union of the origin and the line $y = 1$ in $\mathbb{R}^2$. A convex combination of points of $A$ has the form $\lambda (0, 0) + (1 - \lambda)(s, 1)$, since the points on the line combine to one point $(s, 1)$. Conversely, $(s, y) = (1 - y)(0, 0) + y (s/y, 1)$ for $0 < y \le 1$. So
$$\operatorname{conv} A = \{(0, 0)\} \cup \{(s, y) : 0 < y \le 1\}.$$
The points $(1, 1/k)$ lie in this set, but their limit $(1, 0)$ does not. So $\operatorname{conv} A$ is not closed.

## The step in a program

The proof gives an algorithm: find an affine relation, subtract the right multiple of it, and repeat. The program of this chapter works with exact rational numbers in Go. It finds an affine relation as a vector in the kernel of a matrix. The matrix has one row for each coordinate and a last row of ones. Then the step of the proof subtracts $t$ times the relation, with the least ratio $t$.

```go file=examples/G26/helly/helly.go region=caratheodory
// Caratheodory takes weights w_i > 0 with sum 1 and returns indices and
// new positive weights with the same point sum w_i pts[i], such that the
// points that are left are affinely independent. Each step subtracts
// t c from w, where c is an affine relation and t = min w_i / c_i over
// c_i > 0; at least one weight becomes 0 and its point is dropped.
func Caratheodory(pts []Vec, w []*big.Rat) ([]int, []*big.Rat) {
    idx := make([]int, len(pts))
    wt := make([]*big.Rat, len(pts))
    for i := range pts {
        idx[i] = i
        wt[i] = new(big.Rat).Set(w[i])
    }
    for {
        sub := make([]Vec, len(idx))
        for i, j := range idx {
            sub[i] = pts[j]
        }
        c := AffineRelation(sub)
        if c == nil {
            return idx, wt
        }
        var t *big.Rat
        for i, ci := range c {
            if ci.Sign() > 0 {
                q := new(big.Rat).Quo(wt[i], ci)
                if t == nil || q.Cmp(t) < 0 {
                    t = q
                }
            }
        }
        var idx2 []int
        var wt2 []*big.Rat
        for i := range idx {
            wi := new(big.Rat).Sub(wt[i], new(big.Rat).Mul(t, c[i]))
            if wi.Sign() > 0 {
                idx2 = append(idx2, idx[i])
                wt2 = append(wt2, wi)
            }
        }
        idx, wt = idx2, wt2
    }
}
```

For the hexagon with all weights $\frac16$ the program prints `[0 3] [1/2 1/2]`. Its first relation is not the one above, and it ends with $0 = \frac12 x_1 + \frac12 x_4$. So the result of the theorem is not unique, and sometimes fewer than $\dim A + 1$ points are enough.

::: check chk:cvxh-caratheodory
1. The square has the corners $(0, 0)$, $(2, 0)$, $(0, 2)$ and $(2, 2)$, and its centre $(1, 1)$ is their average. Use the affine relation with the coefficients $1, -1, -1, 1$ to write $(1, 1)$ with two corners.
2. Show that the point $(\frac13, \frac13)$ of the triangle with the corners $(0, 0)$, $(1, 0)$ and $(0, 1)$ lies on no segment between two corners.
3. Find the hull of the two lines $y = 0$ and $y = 1$ in $\mathbb{R}^2$. Is it closed?
:::
