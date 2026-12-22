---
title: Computing
---

A table $a_0, \dots, a_{N-1}$ of numbers $a_j \ge 0$ stands for the step function $f$ with the value $a_j$ on $[j, j + 1)$ and $0$ outside $[0, N)$. We compute $M_d f$ and the set $\{M_+ f > \alpha\}$ from exact formulas, in a time proportional to $N$.

## The dyadic maximal function

Let $N = 2^m$. The dyadic intervals in $[0, N)$ of length at least $1$ form a binary tree with $2N - 1$ nodes: the root is $[0, N)$, and the leaves are the $N$ steps. The definition asks at each leaf for the maximum of the means over the $m + 1$ nodes above it. This takes $N(m + 1)$ steps if we do it for each leaf by itself. But two leaves share most of their nodes. So we go up the tree once for the means and down once for the maxima.

::: algorithm alg:hmx-dyadic (Dyadic maximal function of a table)
1. input: numbers $a_0, \dots, a_{N-1} \ge 0$ with $N = 2^m$
2. let $t_{N + j} = a_j$ for $j = 0, \dots, N - 1$
3. for $i = N - 1, \dots, 1$, let $t_i = \frac12 (t_{2i} + t_{2i+1})$
4. for $i = 2, \dots, 2N - 1$, let $t_i = \max(t_i, t_{\lfloor i/2 \rfloor})$
5. return $t_N, \dots, t_{2N-1}$, the values of $M_d f$ on the steps
:::

The node $i$ has the children $2i$ and $2i + 1$ and the parent $\lfloor i/2 \rfloor$. After step 3, $t_i$ is the mean over the node $i$. After step 4 it is the largest mean over this node and all nodes above it, because the parent comes before its children. Intervals larger than $[0, N)$ have a smaller mean, and intervals shorter than $1$ have the mean of their step, so they change nothing.

```go file=examples/N13/maximal/maximal.go region=dyadic
n := len(a)
t := make([]float64, 2*n)
copy(t[n:], a)
for i := n - 1; i >= 1; i-- {
    t[i] = (t[2*i] + t[2*i+1]) / 2
}
for i := 2; i < 2*n; i++ {
    t[i] = math.Max(t[i], t[i/2])
}
return t[n:]
```

For the table $0, 0, 1, 4, 0, 0, 3, 0$ the means over pairs are $0, \frac52, 0, \frac32$, over the halves $\frac54$ and $\frac34$, and over the whole $1$. The result is $\frac54, \frac54, \frac52, 4, 1, 1, 3, \frac32$. At the height $2$ the set $\{M_d f > 2\}$ is $[2, 4) \cup [6, 7)$ of length $3$, and $\int f = 8$ over it. So the weak bound $2 \cdot 3 \le 8$ holds, with room to spare.

## The set in the shadow

For $\{M_+ f > \alpha\}$ we use the function $F(x) = \int_0^x f \, dy - \alpha x$ of @lem:hmx-rising-sun. It is linear on each step with the slope $a_j - \alpha$. We go from the right to the left and keep the largest value $T$ of $F$ on the part that we have passed. A point of $[j, j + 1)$ is in the shadow if a later point of this step is higher, or if $F(x) < T$.

::: algorithm alg:hmx-rising-sun (The set $\{M_+ f > \alpha\}$ of a table)
1. input: numbers $a_0, \dots, a_{N-1} \ge 0$ and $\alpha > 0$
2. let $F_0 = 0$ and $F_{j+1} = F_j + a_j - \alpha$ for $j = 0, \dots, N - 1$, and let $T = F_N$
3. for $j = N - 1, \dots, 0$: let $s = 0$ if $a_j > \alpha$ or $F_j < T$, and else $s = \min\big( 1, \frac{F_j - T}{\alpha - a_j} \big)$. The part of the set in this step is $(j + s, j + 1)$. Then replace $T$ by $\max(T, F_j)$
4. the part of the set to the left of $0$ is $(-\frac{T}{\alpha}, 0)$
:::

In step 3 a slope $a_j - \alpha \le 0$ means that $F$ falls on the step, from $F_j$, and it is below $T$ after the length $\frac{F_j - T}{\alpha - a_j}$. For $F_j = T$ and $a_j = \alpha$ the quotient is read as $1$, since then $F$ is constant on the step. To the right of $N$ the function $F$ falls, so no point there is in the shadow. To the left of $0$ we have $F(x) = -\alpha x$, which is below $T$ for $x > -\frac{T}{\alpha}$.

```go file=examples/N13/maximal/maximal.go region=risingsun
F := make([]float64, len(a)+1)
for j, v := range a {
    F[j+1] = F[j] + v - alpha
}
top := F[len(a)]
for j := len(a) - 1; j >= 0; j-- {
    s := 0.0
    if a[j] <= alpha && F[j] >= top {
        s = 1
        if d := (F[j] - top) / (alpha - a[j]); d < 1 {
            s = d
        }
    }
    if s < 1 {
        add(float64(j)+s, float64(j+1), a[j])
    }
    top = math.Max(top, F[j])
}
if top > 0 {
    add(-top/alpha, 0, 0)
}
```

The call of `add` stores an interval and the integral of $f$ over it. For the same table and $\alpha = 2$ the result is the two shadows of @fig:hmx-rising-sun. The tests check the equality @eq:hmx-rising-sun for random tables of length $256$ to $12$ digits. The set for $M_-$ comes from the table in reverse order. By @eq:hmx-uncentred-line the union of both sets is $\{\widetilde{M}f > \alpha\}$, so the uncentred maximal function has exact level sets too.

The centred function has no equality like @eq:hmx-rising-sun, and we compute its values point by point. At one point $x$ the mean over $(x - r, x + r)$ is monotone in $r$ between two radii at which $x - r$ or $x + r$ is an integer. So $Mf(x)$ is the largest of at most $N + 2$ means. The program does this on a fine grid of points, and @exr:hmx-compute uses it.

::: check chk:hmx-computing
1. Apply @alg:hmx-dyadic to the table $2, 0, 0, 6$.
2. Apply @alg:hmx-rising-sun to the table $3$ with $N = 1$ and $\alpha = 1$. Check the equality.
3. How many additions and comparisons does @alg:hmx-dyadic use for $N = 2^m$?
:::
