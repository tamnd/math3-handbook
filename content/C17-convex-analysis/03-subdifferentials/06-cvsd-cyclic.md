---
title: Cyclically monotone sets
---

Which sets of pairs $(x, y)$ are pieces of a subdifferential? On $\mathbb{R}$ the graph of $\partial f$ rises: if $y \in \partial f(x)$ and $v \in \partial f(u)$, then $(x - u)(y - v) \ge 0$. In the plane this test is too weak. The rotation $R(x_1, x_2) = (-x_2, x_1)$ has $\langle x - u, R x - R u \rangle = 0$, but it is not a gradient. This section gives the right test, and a formula that builds $f$ from the pairs.

## The definition

Let $X$ be a locally convex space. A set $\Gamma \subseteq X \times X^*$ is monotone when $\langle x - u, y - v \rangle \ge 0$ for all $(x, y), (u, v) \in \Gamma$.

::: definition def:cvsd-cyclically-monotone (Cyclically monotone set) {lean="none: Mathlib has no cyclically monotone sets"}
A set $\Gamma \subseteq X \times X^*$ is a **cyclically monotone set** when for each $n \ge 1$ and all $(x_0, y_0), \dots, (x_n, y_n) \in \Gamma$, with $x_{n+1} = x_0$,
$$ \sum_{i=0}^{n} \langle x_{i+1} - x_i, y_i \rangle \le 0 . $$ {#eq:cvsd-cyclic}
:::

For $n = 1$ the sum is $-\langle x_1 - x_0, y_1 - y_0 \rangle$, so a cyclically monotone set is monotone. The graph of $\partial f$ is cyclically monotone for each $f \colon X \to (-\infty, +\infty]$. Indeed, for $y_i \in \partial f(x_i)$ the values $f(x_i)$ are finite and $f(x_{i+1}) - f(x_i) \ge \langle x_{i+1} - x_i, y_i \rangle$. The left sides add up to $0$ around the cycle.

## Rockafellar's theorem

::: theorem thm:cvsd-rockafellar (Rockafellar) {lean="none: Mathlib has no subdifferential of an extended real valued function on a locally convex space"}
Let $X$ be a locally convex space, and let $\Gamma \subseteq X \times X^*$ be nonempty. Then $\Gamma$ is cyclically monotone if and only if there is a proper, convex, lower semicontinuous $f$ with $y \in \partial f(x)$ for all $(x, y) \in \Gamma$. If $\Gamma$ is cyclically monotone and $(x_0, y_0) \in \Gamma$, then one such $f$ is
$$ f(x) = \sup \Bigl\{ \langle x - x_n, y_n \rangle + \sum_{i=0}^{n-1} \langle x_{i+1} - x_i, y_i \rangle : n \ge 0 , \ (x_1, y_1), \dots, (x_n, y_n) \in \Gamma \Bigr\} , $$ {#eq:cvsd-rockafellar}
and it has $f(x_0) = 0$.
:::

::: proof
The paragraph above the theorem gives "if". Let $\Gamma$ be cyclically monotone, and define $f$ by @eq:cvsd-rockafellar. Each term is a continuous affine function of $x$, so $f$ is convex and lower semicontinuous. The term with $n = 0$ is $\langle x - x_0, y_0 \rangle$, so $f > -\infty$ and $f(x_0) \ge 0$. At $x = x_0$ each term is the sum @eq:cvsd-cyclic for the cycle $x_0, \dots, x_n$, so $f(x_0) \le 0$. Thus $f(x_0) = 0$.

Let $(x, y) \in \Gamma$ and $u \in X$. Extend a chain $(x_1, y_1), \dots, (x_n, y_n)$ by $(x_{n+1}, y_{n+1}) = (x, y)$. The term for the longer chain at $u$ is
$$ \langle u - x, y \rangle + \Bigl( \langle x - x_n, y_n \rangle + \sum_{i=0}^{n-1} \langle x_{i+1} - x_i, y_i \rangle \Bigr) \le f(u) . $$
The bracket is the term for the old chain at $x$. Take the supremum over the old chains to get $f(u) \ge f(x) + \langle u - x, y \rangle$. If $f(x) = +\infty$, then $f(u) = +\infty$ for all $u$, which contradicts $f(x_0) = 0$. So $f(x)$ is finite, $f$ is proper, and $y \in \partial f(x)$.
:::

## The real line

::: proposition prop:cvsd-real-line (Monotone sets in the line) {lean="none: Mathlib has no cyclically monotone sets"}
Each monotone set $\Gamma \subseteq \mathbb{R} \times \mathbb{R}$ is cyclically monotone.
:::

::: proof
We use induction on the length $n + 1$ of the cycle, with the indices modulo $n + 1$. Cycles of lengths $1$ and $2$ give $0$ and $-(x_1 - x_0)(y_1 - y_0) \le 0$. Let $n \ge 2$. If all $x_i$ are equal, the sum is $0$. Otherwise some $k$ has $x_k = \max_i x_i$ and $x_{k-1} < x_k$. Then monotonicity gives $y_{k-1} \le y_k$. Remove $(x_k, y_k)$ from the cycle. The old sum minus the new sum is
$$ (x_k - x_{k-1}) y_{k-1} + (x_{k+1} - x_k) y_k - (x_{k+1} - x_{k-1}) y_{k-1} = (x_{k+1} - x_k)(y_k - y_{k-1}) \le 0 . $$
So the old sum is at most the new sum, which is at most $0$ by induction.
:::

So on $\mathbb{R}$ the monotone sets are exactly the subsets of graphs $\partial f$. In the plane the rotation $R$ is monotone, but the cycle $(1, 0), (0, 1), (-1, 0)$ with $y_i = R x_i$ gives
$$ \langle x_1 - x_0, R x_0 \rangle + \langle x_2 - x_1, R x_1 \rangle + \langle x_0 - x_2, R x_2 \rangle = 1 + 1 + 0 = 2 > 0 . $$
Here $\langle x_{i+1} - x_i, R x_i \rangle$ is the oriented area $x_{i,1} x_{i+1,2} - x_{i,2} x_{i+1,1}$ of the parallelogram of $x_i$ and $x_{i+1}$, as @fig:cvsd-cycle shows. So the graph of $R$ lies in no graph $\partial f$.

::: figure fig:cvsd-cycle {fig=c17-cvsd-cycle width=0.6}
The rotation field $R x$ at the three points $(1, 0)$, $(0, 1)$ and $(-1, 0)$, and the cycle through them. On the first two steps the field points forward, and on the last it is perpendicular. So the sum @eq:cvsd-cyclic is $1 + 1 + 0 = 2 > 0$, twice the area of the shaded triangle.
:::

## Three pairs and their function

For a finite $\Gamma = \{ (x_j, y_j) : j = 0, \dots, m \}$ in $\mathbb{R}^d \times \mathbb{R}^d$, put $w_{ij} = \langle x_j - x_i, y_i \rangle$. Then @eq:cvsd-cyclic says that each cycle of the complete graph with the weights $w_{ij}$ has a sum of at most $0$. Let $\varphi_j$ be the largest weight of a path from $0$ to $j$, for a cyclically monotone $\Gamma$. Then @eq:cvsd-rockafellar becomes
$$ f(x) = \max_j \bigl( \varphi_j + \langle x - x_j, y_j \rangle \bigr) . $$
The function `Potential` computes $\varphi$ by the method of Bellman and Ford for longest paths. After $m$ rounds it tries one more round. If a path still becomes longer, it returns a cycle with a positive sum.

```go file=examples/C17/subdifferential/cyclic.go region=potential
n := len(p)
phi = make([]float64, n)
pred := make([]int, n)
for j := range phi {
    phi[j] = math.Inf(-1)
    pred[j] = -1
}
phi[0] = 0
relax := func() int { // one round; it returns a node that improved, or -1
    last := -1
    for i := 0; i < n; i++ {
        for j := 0; j < n; j++ {
            if i == j || math.IsInf(phi[i], -1) {
                continue
            }
            if v := phi[i] + Weight(p, i, j); v > phi[j]+tol {
                phi[j], pred[j], last = v, i, j
            }
        }
    }
    return last
}
for r := 1; r < n; r++ {
    relax()
}
j := relax()
if j < 0 {
    return phi, nil, true
}
// A path that still improves after n - 1 rounds runs through a cycle.
// Walk back n steps to stand on it, then follow it once.
for k := 0; k < n; k++ {
    j = pred[j]
}
cycle = []int{j}
for i := pred[j]; i != j; i = pred[i] {
    cycle = append(cycle, i)
}
for a, b := 0, len(cycle)-1; a < b; a, b = a+1, b-1 { // forward order
    cycle[a], cycle[b] = cycle[b], cycle[a]
}
return nil, cycle, false
```

Take the pairs $x_0 = (0, 0)$, $y_0 = (0, 0)$; $x_1 = (1, 0)$, $y_1 = (1, 1)$; $x_2 = (1, 1)$, $y_2 = (2, 2)$. The weights are
$$ w_{01} = 0 , \quad w_{02} = 0 , \quad w_{10} = -1 , \quad w_{12} = 1 , \quad w_{20} = -4 , \quad w_{21} = -2 . $$
The three cycles of length $2$ have the sums $-1$, $-4$ and $-1$ for the pairs $\{0, 1\}$, $\{0, 2\}$ and $\{1, 2\}$, and both cycles of length $3$ have the sum $-3$. So $\Gamma$ is cyclically monotone. The longest paths are $\varphi_0 = 0$, $\varphi_1 = \max(0, w_{02} + w_{21}) = 0$ and $\varphi_2 = \max(0, w_{01} + w_{12}) = 1$, and
$$ f(x) = \max(0, \ x_1 + x_2 - 1, \ 2 x_1 + 2 x_2 - 3) . $$
At $(1, 0)$ the first two pieces are active, so $\partial f(1, 0) = \operatorname{conv} \{ (0, 0), (1, 1) \}$ by @prop:cvsd-max-rule. At $(1, 1)$ the last two are active, and $\partial f(1, 1) = \operatorname{conv} \{ (1, 1), (2, 2) \}$. Each $y_j$ lies in $\partial f(x_j)$. The test `TestThreePoints` checks these numbers, and `TestRotation` finds the cycle of the rotation.

::: check chk:cvsd-cyclic
1. Is $\{ (0, 1), (1, 0) \} \subseteq \mathbb{R} \times \mathbb{R}$ cyclically monotone?
2. For the three pairs above, compute $f(2, 0)$ and $f(0, 3)$.
3. Let $\Gamma = \{ (x, A x) : x \in \mathbb{R}^2 \}$ for a symmetric positive semidefinite matrix $A$. Give a function $f$ as in @thm:cvsd-rockafellar.
:::
