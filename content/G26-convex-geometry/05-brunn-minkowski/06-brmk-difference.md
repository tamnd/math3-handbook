---
title: The difference body
---

## An upper bound

Let $K$ be a convex body in $\mathbb{R}^n$. Its **difference body** is $K - K = K + (-K) = \{ y - y' : y, y' \in K \}$. It is a convex body, and it is symmetric about $0$. By the inequality, $\operatorname{vol}(K - K)^{1/n} \ge 2 \operatorname{vol}(K)^{1/n}$, so $\operatorname{vol}(K - K) \ge 2^n \operatorname{vol}(K)$. @exr:brmk-difference-lower shows that, for a body with interior points, equality holds exactly when $K$ has a centre of symmetry. The inequality of Rogers and Shephard gives an upper bound.

::: example ex:brmk-triangle-difference (A triangle and a tetrahedron)
For the triangle $T = \operatorname{conv}\{0, e_1, e_2\}$, @ex:cbod-triangle-hexagon shows that $T - T$ is a hexagon with the area $3 = 6 \operatorname{vol}(T)$. For the square $Q = [0, 1]^2$ we get $Q - Q = [-1, 1]^2$ and the factor $4$. For the tetrahedron $\operatorname{conv}\{0, e_1, e_2, e_3\}$ a grid count of $T - T$ in the Go package gives the factor $20$ to within $0.1$. The factors $6 = \binom{4}{2}$ and $20 = \binom{6}{3}$ are binomial numbers.
:::

::: theorem thm:brmk-rogers-shephard (The Rogers-Shephard inequality) {lean="none: Mathlib has no Brunn-Minkowski inequality"}
Each convex body $K \subseteq \mathbb{R}^n$ with interior points satisfies
$$ \operatorname{vol}(K - K) \le \binom{2n}{n} \operatorname{vol}(K) . $$
:::

This is the **Rogers-Shephard inequality**. The proof has four steps.

1. The volume $f(x)$ of the overlap $K \cap (K + x)$ has a concave $n$-th root on $K - K$.
2. So $f \ge (1 - s)^n \operatorname{vol}(K)$ on the dilate $s(K - K)$ for $0 \le s \le 1$.
3. Tonelli's theorem gives $\int f = \operatorname{vol}(K)^2$.
4. The layer cake formula and a beta integral give a lower bound for $\int f$.

::: proof
Let $V = \operatorname{vol}(K) > 0$ and $D = K - K$. For $x \in \mathbb{R}^n$ put $f(x) = \operatorname{vol}(K \cap (K + x))$. The set $K \cap (K + x)$ is nonempty exactly for $x \in D$, and $f(0) = V$.

*Step 1.* Let $x, x' \in D$ and $0 \le t \le 1$. If $y \in K \cap (K + x)$ and $y' \in K \cap (K + x')$, then $(1 - t) y + t y' \in K$, and it lies in $K + (1 - t)x + tx'$ since $K$ is convex. So
$$ (1 - t) \big( K \cap (K + x) \big) + t \big( K \cap (K + x') \big) \subseteq K \cap \big( K + (1 - t) x + t x' \big) . $$
The sets on the left are nonempty and compact, so form 2 of @cor:brmk-measurable gives $f((1 - t)x + tx')^{1/n} \ge (1 - t) f(x)^{1/n} + t f(x')^{1/n}$.

*Step 2.* Let $0 \le s \le 1$ and $x \in sD$. Then $x = s y$ with $y \in D$, and step 1 with $x = 0$ and $x' = y$ gives $f(x)^{1/n} \ge (1 - s) V^{1/n} + s f(y)^{1/n} \ge (1 - s) V^{1/n}$. So $f \ge (1 - s)^n V$ on $sD$.

*Step 3.* The set $\{ (x, y) : y \in K, \ y - x \in K \}$ is closed, and its indicator function is $\mathbf{1}_K(y) \mathbf{1}_{K + x}(y)$. For fixed $y$ the set of $x$ with $y - x \in K$ is $y - K$, of volume $V$. By @thm:fub-tonelli,
$$ \int f(x) \, dx = \int \mathbf{1}_K(y) \operatorname{vol}(y - K) \, dy = V^2 . $$

*Step 4.* Let $0 \le \tau < V$ and $s(\tau) = 1 - (\tau/V)^{1/n}$. For $s < s(\tau)$ step 2 gives $f > \tau$ on $sD$, and $\operatorname{vol}(sD) = s^n \operatorname{vol}(D)$ by @prop:omeas-dilation. So the set $\{ f > \tau \}$ contains $sD$ for each $s < s(\tau)$, and its volume is at least $s^n \operatorname{vol}(D)$ for each such $s$, so at least $s(\tau)^n \operatorname{vol}(D)$. The boundary of $s(\tau) D$ is not needed. Step 3 shows that $f$ is measurable. The layer cake formula (@prop:fub-layer-cake) and the substitution $\tau = V \sigma^n$ give
$$ \int f \ge \int_0^V \big( 1 - (\tau/V)^{1/n} \big)^n \operatorname{vol}(D) \, d\tau = n V \operatorname{vol}(D) \int_0^1 (1 - \sigma)^n \sigma^{n-1} \, d\sigma . $$
For integers $p, q \ge 0$ put $J(p, q) = \int_0^1 \sigma^p (1 - \sigma)^q \, d\sigma$. Integration by parts (@thm:integration-by-parts) gives $J(p, q) = \frac{q}{p + 1} J(p + 1, q - 1)$ for $q \ge 1$, and $J(p + q, 0) = \frac{1}{p + q + 1}$. So $J(p, q) = \frac{p! \, q!}{(p + q + 1)!}$, and $n J(n - 1, n) = \frac{n! \, n!}{(2n)!}$. With step 3,
$$ V^2 = \int f \ge V \operatorname{vol}(D) \binom{2n}{n}^{-1} . $$
Divide by $V$.
:::

The factor $\binom{2n}{n}$ is about $4^n / \sqrt{\pi n}$, while the lower bound is $2^n$. Equality holds for a simplex (@fig:brmk-hexagon). There $f = (1 - s)^n V$ on the boundary of each dilate $sD$, so the bounds of steps 2 and 4 are equalities, and @exr:brmk-simplex-difference proves equality for each simplex by computing $f$. The theorem is due to Rogers and Shephard [@rogersshephard1957], who also showed that equality holds only for simplices. This converse is not proved here; it is stated in [@kuperberg2008, proof of Corollary 1.8] and in [@abardiasaoringomez2017, (3)].

::: figure fig:brmk-hexagon {fig=g26-brmk-hexagon width=0.85}
(a) The triangle $T$ in its difference body, the hexagon $T - T$, and the dilates $\frac13 (T - T)$ and $\frac23 (T - T)$. On the boundary of $s(T - T)$ the overlap area is $(1 - s)^2 \operatorname{vol}(T)$. (b) For $x$ on this boundary, the overlap of $T$ and $T + x$ is the triangle $x^+ + (1 - s) T$, where $x^+$ is the positive part of $x$.
:::

```go file=examples/G26/brunn/brunn.go region=difference
// SimplexDifference returns the volume of T - T for the standard simplex
// T = {y >= 0, y_1 + ... + y_n <= 1}, from the midpoints of a grid with
// m cells per unit. A point x lies in T - T exactly when T meets T + x,
// that is when the sum of the positive parts and the sum of the negative
// parts of the coordinates of x are both at most 1.
func SimplexDifference(n, m int) float64 {
    h := 1 / float64(m)
    count := 0
    idx := make([]int, n)
    for {
        pos, neg := 0.0, 0.0
        for _, k := range idx {
            x := -1 + (float64(k)+0.5)*h
            if x > 0 {
                pos += x
            } else {
                neg -= x
            }
        }
        if pos <= 1 && neg <= 1 {
            count++
        }
        i := 0
        for i < n {
            idx[i]++
            if idx[i] < 2*m {
                break
            }
            idx[i] = 0
            i++
        }
        if i == n {
            break
        }
    }
    return float64(count) * math.Pow(h, float64(n))
}
```

::: check chk:brmk-difference

1. Find $f(x) = \operatorname{vol}(K \cap (K + x))$ for $K = [0, 1]$, and compare $\int f$ with $\operatorname{vol}(K)^2$.
2. Check the theorem for $n = 1$.
3. Compute $J(1, 1)$ from the recursion and from the integral.
:::
