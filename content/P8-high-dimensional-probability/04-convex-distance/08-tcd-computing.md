---
title: Computing
---

The definition of $d_T(x, A)$ is a supremum over all prices. @prop:tcd-hull turns it into a geometric problem: find the point nearest to $0$ in the convex hull $V$ of a finite set $U \subseteq \{0, 1\}^n$. The hull can have many faces, so we do not list them. We keep a point $v = \sum_j w_j u_j$ of the hull with its weights and improve it.

First we need to know when to stop. Each point of the hull gives an upper bound and a lower bound.

::: proposition prop:tcd-certify (An error bound for each point) {lean="none: it uses the convex distance"}
Let $U = U(x, A)$ and $V = V(x, A)$, and let $v \in V$ with $v \ne 0$. Then
$$ \frac{\min_{u \in U} \langle v, u \rangle}{\lvert v \rvert} \le d_T(x, A) \le \lvert v \rvert . $$ {#eq:tcd-certify}
:::

::: proof
The upper bound is @prop:tcd-hull. The coordinates of $v$ are not negative, so $\alpha = v/\lvert v \rvert$ is allowed in @eq:tcd-convex-distance. It gives the lower bound.
:::

If the two bounds are equal, $v$ is the nearest point. If they are not, some $u \in U$ has $\langle v, u \rangle < \lvert v \rvert^2$, and a move in the direction of $u$ makes $v$ shorter. The next method takes the weight for this move from the vector that points most away from $0$.

::: algorithm alg:tcd-least-norm (The least norm in a convex hull)
Input: vectors $u_1, \ldots, u_N$ with no negative coordinates, and a tolerance $\tau > 0$.

1. Let $v$ be the shortest of the vectors. Give it the weight $1$ and the others the weight $0$.
2. If $\lvert v \rvert \le \tau$, return the bounds $0$ and $\lvert v \rvert$.
3. Let $u_p$ have the least value of $\langle v, u_j \rangle$ over all $j$, and let $u_q$ have the largest value over all $j$ with a positive weight $w_j$.
4. If $\lvert v \rvert - \langle v, u_p \rangle / \lvert v \rvert \le \tau$, return the bounds $\langle v, u_p \rangle / \lvert v \rvert$ and $\lvert v \rvert$.
5. Put $s = \min\big( w_q, \langle v, u_q - u_p \rangle / \lvert u_q - u_p \rvert^2 \big)$. Move the weight $s$ from $u_q$ to $u_p$, so $v$ becomes $v + s(u_p - u_q)$. Go to step 2.
:::

```go file=examples/P8/convexdist/convexdist.go region=leastnorm
// LeastNorm returns numbers lower <= d <= upper with upper - lower <= tol,
// where d is the least length of a point in the convex hull of us. The vectors
// us are not empty and have no negative entries, and tol > 0.
func LeastNorm(us [][]float64, tol float64) (lower, upper float64) {
    w := make([]float64, len(us)) // the weights of the point v
    first := 0
    for j := range us {
        if Dot(us[j], us[j]) < Dot(us[first], us[first]) {
            first = j
        }
    }
    w[first] = 1
    v := slices.Clone(us[first])
    for {
        up := math.Sqrt(Dot(v, v))
        if up <= tol {
            return 0, up
        }
        lo, hi := 0, first
        g := make([]float64, len(us))
        for j := range us {
            g[j] = Dot(v, us[j])
            if g[j] < g[lo] {
                lo = j
            }
            if w[j] > 0 && (w[hi] == 0 || g[j] > g[hi]) {
                hi = j
            }
        }
        if up-g[lo]/up <= tol {
            return g[lo] / up, up
        }
        q := 0.0
        for i := range v {
            q += (us[hi][i] - us[lo][i]) * (us[hi][i] - us[lo][i])
        }
        s := min(w[hi], (g[hi]-g[lo])/q)
        w[hi] -= s
        w[lo] += s
        for i := range v {
            v[i] += s * (us[lo][i] - us[hi][i])
        }
    }
}

// Distance returns the convex distance from x to the finite set a, which is
// not empty, with an error of at most 1e-9.
func Distance(x []int, a [][]int) float64 {
    us := make([][]float64, len(a))
    for j, y := range a {
        us[j] = Pattern(x, y)
    }
    _, d := LeastNorm(us, 1e-9)
    return d
}
```

*Why it works.* The point $v$ stays in the hull, so the returned bounds are right by @prop:tcd-certify. In step 5 we have $\langle v, u_q \rangle \ge \lvert v \rvert^2 > \langle v, u_p \rangle$, because $\lvert v \rvert^2$ is an average of the values $\langle v, u_j \rangle$ with positive weights. The number $\langle v, u_q - u_p \rangle / \lvert u_q - u_p \rvert^2$ is the $s$ for which $v + s(u_p - u_q)$ is shortest. So each step makes $v$ shorter. The points $v$ converge to the nearest point, so the loop ends for each $\tau > 0$ [@mitchell1974].

For @ex:tcd-two-points one step is enough. The start is $v = (0, 0, 1)$, with $u_p = (1, 1, 0)$ and $u_q = v$. Then $s = \min(1, \frac13)$, and the new point is $(\frac13, \frac13, \frac23)$. Both bounds are now $\sqrt{2/3}$.

The tests compare the function with the hand examples and with @eq:tcd-levels. They also compute the left side of @eq:tcd-talagrand for each of the $255$ nonempty subsets of $\{0, 1\}^3$ and three laws of the bits. All values are at most $1$, and the largest value is $1$, for the whole cube.

::: check chk:tcd-computing
1. What does the algorithm return if $x \in A$?
2. The hull of the patterns $(1, 0, 0)$, $(0, 1, 0)$ and $(0, 0, 1)$ has the nearest point $\frac13 (1, 1, 1)$. Which bounds does @eq:tcd-certify give for $v = (\frac12, \frac12, 0)$?
3. Why can $\langle v, u_p \rangle$ be used in a lower bound for $d_T(x, A)$ only if no coordinate of $v$ is negative?
:::
