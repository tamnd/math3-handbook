---
title: Total variation
---

A partition of $[a, b]$ cuts the graph of a function into pieces. On each piece we record how far the function moves from one end to the other, and we add these distances. Finer partitions see more of the motion, and the supremum over all partitions measures the whole up and down travel of the graph.

## The variation of a function

As in N1 (@def:ri-partition), a partition $P$ of $[a, b]$ is a finite set of points $a = x_0 < x_1 < \dots < x_m = b$. For a function $f \colon [a, b] \to \mathbb{R}$ we write
$$ V(f, P) = \sum_{i = 1}^{m} |f(x_i) - f(x_{i-1})| . $$ {#eq:bv-variation-sum}

::: definition def:bv-variation (Total variation)
The **total variation** of $f \colon [a, b] \to \mathbb{R}$ is
$$ V_a^b(f) = \sup_P V(f, P) , $$
the supremum over all partitions $P$ of $[a, b]$. It is a number in $[0, \infty]$.
:::

::: lean def:bv-variation
:::

If we add a point $y$ between $x_{i-1}$ and $x_i$, the term $|f(x_i) - f(x_{i-1})|$ becomes $|f(y) - f(x_{i-1})| + |f(x_i) - f(y)|$, which is at least as large by the triangle inequality. So a refinement $Q$ of $P$ gives
$$ V(f, Q) \ge V(f, P) . $$ {#eq:bv-refinement}
The partition $\{a, b\}$ gives $V_a^b(f) \ge |f(b) - f(a)|$. For the function of @fig:bv-opening the partition at the four turning points gives the sum $6.08$, and each refinement keeps this value, since $f$ is monotone between the turning points. So $V_0^3(f) = 6.08$.

::: definition def:bv-bounded-variation (Bounded variation)
A function $f \colon [a, b] \to \mathbb{R}$ has **bounded variation** when $V_a^b(f) < \infty$. We write $BV[a, b]$ for the set of these functions.
:::

::: lean def:bv-bounded-variation
:::

A function of bounded variation is bounded. For $x \in [a, b]$ the partition $\{a, x, b\}$ gives $|f(x) - f(a)| \le V_a^b(f)$, so $|f(x)| \le |f(a)| + V_a^b(f)$. The triangle inequality gives $V(f + g, P) \le V(f, P) + V(g, P)$ and $V(cf, P) = |c| \, V(f, P)$. So sums and multiples of functions of bounded variation have bounded variation, and $BV[a, b]$ is a vector space. Products are treated in @exr:bv-algebra.

## Monotone and Lipschitz functions

For an increasing function the terms of @eq:bv-variation-sum are $f(x_i) - f(x_{i-1})$, and the sum telescopes to $f(b) - f(a)$ for each partition. So an increasing function has $V_a^b(f) = f(b) - f(a)$, and a decreasing function has $V_a^b(f) = f(a) - f(b)$. Smooth functions have bounded variation too.

::: proposition prop:bv-lipschitz (Lipschitz and smooth functions) {lean="none: this library has only part 1, the bound for a Lipschitz function, not the integral formula of part 2"}
1. If $|f(x) - f(y)| \le L |x - y|$ for all $x, y \in [a, b]$, then $V_a^b(f) \le L (b - a)$.
2. If $f$ has a continuous derivative on $[a, b]$, then
$$ V_a^b(f) = \int_a^b |f'(x)| \, dx . $$ {#eq:bv-variation-integral}
:::

::: proof
1. For each partition, $V(f, P) \le \sum L (x_i - x_{i-1}) = L (b - a)$.
2. By the fundamental theorem of calculus (@thm:ftc-second), $|f(x_i) - f(x_{i-1})| = \big| \int_{x_{i-1}}^{x_i} f' \big| \le \int_{x_{i-1}}^{x_i} |f'|$. We add over $i$ and get $V(f, P) \le \int_a^b |f'|$. For the reverse inequality, the mean value theorem (@thm:mean-value) gives a point $s_i \in (x_{i-1}, x_i)$ with $f(x_i) - f(x_{i-1}) = f'(s_i)(x_i - x_{i-1})$. So $V(f, P) = \sum |f'(s_i)| (x_i - x_{i-1})$ is at least the lower sum of $|f'|$ for $P$. The supremum of the lower sums over $P$ is $\int_a^b |f'|$, so $V_a^b(f) \ge \int_a^b |f'|$.
:::

For example, $V_0^{2\pi}(\sin) = \int_0^{2\pi} |\cos x| \, dx = 4$. The sine rises by $1$, falls by $2$ and rises by $1$. The function $x^2 \sin(1/x)$ with the value $0$ at $0$ has the derivative $2x \sin(1/x) - \cos(1/x)$ for $x \ne 0$ and $0$ at $0$. The derivative is bounded by $3$ on $[0, 1]$, so the mean value theorem makes the function Lipschitz with constant $3$, and it has bounded variation on $[0, 1]$. The factor $x^2$ matters.

::: example ex:bv-xsin (A continuous function of unbounded variation)
Let $f(x) = x \sin(1/x)$ for $0 < x \le 1$, and $f(0) = 0$. The bound $|f(x)| \le x$ makes $f$ continuous at $0$, so $f$ is continuous on $[0, 1]$. At the points $x_k = 1/((k + \frac12)\pi)$ the sine is $\pm 1$, and $f(x_k) = (-1)^k x_k$. The partition $0 < x_n < x_{n-1} < \dots < x_1 < 1$ gives
$$ V(f, P) \ge \sum_{k = 1}^{n - 1} |f(x_k) - f(x_{k+1})| = \sum_{k = 1}^{n - 1} (x_k + x_{k+1}) \ge \frac{1}{\pi} \sum_{k = 1}^{n - 1} \frac{1}{k + 1} . $$
The harmonic series diverges, so $V_0^1(f) = \infty$. @fig:bv-xsin shows the heights $x_k$, which are summed twice.
:::

::: figure fig:bv-xsin {fig=n3-bv-xsin width=0.85}
The function $x \sin(1/x)$ on $[0, 0.4]$, between the lines $y = \pm x$. At the points $x_k = 1/((k + \frac12)\pi)$ it touches the lines. Each step from $x_{k+1}$ to $x_k$ moves the value by $x_k + x_{k+1}$, and these heights decrease like $2/(\pi k)$, so their sum diverges.
:::

## Variation adds over intervals

::: proposition prop:bv-additive (Additivity of the variation)
Let $a < c < b$. Then $V_a^b(f) = V_a^c(f) + V_c^b(f)$, with the usual rules for $\infty$. In particular $f$ has bounded variation on $[a, b]$ exactly when it has bounded variation on $[a, c]$ and on $[c, b]$.
:::

::: proof
A partition $P_1$ of $[a, c]$ and a partition $P_2$ of $[c, b]$ together form a partition $P$ of $[a, b]$ with $V(f, P) = V(f, P_1) + V(f, P_2)$. We take the supremum over $P_1$ and then over $P_2$, and get $V_a^b(f) \ge V_a^c(f) + V_c^b(f)$. Conversely, let $P$ be a partition of $[a, b]$, and let $Q = P \cup \{c\}$. By @eq:bv-refinement, $V(f, P) \le V(f, Q)$, and $Q$ splits into partitions of $[a, c]$ and $[c, b]$. So $V(f, P) \le V_a^c(f) + V_c^b(f)$, and so is the supremum.
:::

::: lean prop:bv-additive
:::

## Computing the variation

The definition takes a supremum over all partitions, and a program can only try finitely many. For continuous functions the uniform partitions are enough.

::: proposition prop:bv-mesh-limit (Variation as a limit)
Let $f$ be continuous on $[a, b]$. Then $V(f, P) \to V_a^b(f)$ as the mesh of $P$ tends to $0$. In particular, the sums for the uniform partitions with $n$ pieces tend to $V_a^b(f)$, finite or not.
:::

::: proof
By @thm:mcont-heine-cantor the function $f$ is uniformly continuous. Let $\omega(\delta)$ be the supremum of $|f(u) - f(v)|$ over $|u - v| \le \delta$, so $\omega(\delta) \to 0$ as $\delta \to 0$. Take a number $s < V_a^b(f)$ and a partition $P_0$ with $V(f, P_0) > s$, with $k$ points inside $(a, b)$. Let $P$ have mesh $\delta$. When we add one point $y$ between $x_{i-1}$ and $x_i$, the sum grows by at most $|f(y) - f(x_{i-1})| + |f(x_i) - f(y)| \le 2 \omega(\delta)$. So $V(f, P) \ge V(f, P \cup P_0) - 2 k \, \omega(\delta) \ge V(f, P_0) - 2 k \, \omega(\delta)$, which exceeds $s$ for small $\delta$. Since $V(f, P) \le V_a^b(f)$ for each $P$, this proves the claim.
:::

::: algorithm alg:bv-variation (The variation of a sampled function)
1. given $f$, $a < b$ and a number $n$ of pieces
2. set $x_i = a + i (b - a)/n$ for $i = 0, \dots, n$
3. set $V = 0$
4. for $i = 1, \dots, n$
5. | set $V = V + |f(x_i) - f(x_{i-1})|$
6. return $V$
:::

The Go program `stieltjes` follows the algorithm. Steps 3 to 5 are these lines.

```go file=examples/N3/stieltjes/stieltjes.go region=variation
v := 0.0
prev := f(x[0])
for _, xi := range x[1:] {
    cur := f(xi)
    if cur > prev {
        v += cur - prev
    } else {
        v += prev - cur
    }
    prev = cur
}
```

For the function of @fig:bv-opening the sums with $n = 16$, $256$ and $4096$ pieces are $5.9968$, $6.0759$ and $6.0762$. For $x \sin(1/x)$ on $[0, 1]$ the sums with $n = 2^8$, $2^{12}$, $2^{16}$ and $2^{20}$ pieces are $2.32$, $3.21$, $4.06$ and $4.97$. They grow by about $0.88 = (\log 16)/\pi$ each time $n$ is multiplied by $16$, so like $(\log n)/\pi$, and @prop:bv-mesh-limit confirms that they have no finite limit.

::: check chk:bv-variation
1. Find $V_{-1}^{2}(f)$ for $f(x) = x^2$.
2. Let $f$ be $0$ on $[0, 1)$ and $1$ on $[1, 2]$, and let $g = f$ except that $g(1) = 3$. Find $V_0^2(f)$ and $V_0^2(g)$.
3. Show that $V_a^b(f) = 0$ exactly when $f$ is constant.
:::
