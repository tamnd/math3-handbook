---
title: Slicing the range
---

Lebesgue's idea was to cut the range of a function in place of its domain, as in the right panel of @fig:riem-opening. We work out a small case first.

## A worked case

Let $f$ on $[0, 4]$ be the step function with the values $2$, $1$, $3$, $1$ on the pieces $[0, 1)$, $[1, 2)$, $[2, 3)$, $[3, 4]$. The Riemann sum over these pieces goes from left to right and adds value times length:
$$ 2 \cdot 1 + 1 \cdot 1 + 3 \cdot 1 + 1 \cdot 1 = 7 . $$
Lebesgue goes through the values instead. The value $1$ is taken on $\{f = 1\} = [1, 2) \cup [3, 4]$, of length $2$. The value $2$ is taken on $[0, 1)$ and the value $3$ on $[2, 3)$, each of length $1$. So
$$ 1 \cdot 2 + 2 \cdot 1 + 3 \cdot 1 = 7 . $$
The two sums contain the same products, grouped by place for Riemann and by value for Lebesgue. Grouping by value needs the length of a set such as $\{f = 1\}$, and that set need not be an interval.

## Lebesgue sums

For other functions we group by ranges of values. Cut the range by levels $y_0 < y_1 < \dots < y_m$ with $y_0 \le f < y_m$, and let
$$ E_k = \{ x : y_{k-1} \le f(x) < y_k \} , \qquad k = 1, \dots, m . $$ {#eq:riem-level-sets}
The sets $E_1, \dots, E_m$ are disjoint and cover the domain. On $E_k$ the function lies between $y_{k-1}$ and $y_k$. In this chapter a point counts as an interval of length $0$, and the length $|E|$ of a finite union $E$ of intervals is the sum of the lengths of disjoint intervals with union $E$.

::: definition def:riem-lebesgue-sum (Lebesgue sum)
Let $f$ be a function on $[a, b]$, and let $y_0 < y_1 < \dots < y_m$ be levels with $y_0 \le f < y_m$ such that every set $E_k$ of @eq:riem-level-sets is a finite union of intervals. The lower and the upper **Lebesgue sum** of $f$ for these levels are
$$ \sum_{k=1}^{m} y_{k-1} \, |E_k| \qquad \text{and} \qquad \sum_{k=1}^{m} y_k \, |E_k| . $$
:::

The two sums differ by $\sum_k (y_k - y_{k-1}) |E_k| \le \max_k (y_k - y_{k-1}) \cdot (b - a)$, however much $f$ oscillates. This is the gain over Riemann, whose gap depends on the oscillation of $f$ on each piece. The price is that the sets $E_k$ must have a length.

::: proposition prop:riem-slicing-step (Slicing a step function)
Let $\varphi$ be a step function on $[a, b]$, and let $y_0 < \dots < y_m$ be levels with $y_0 \le \varphi < y_m$. Then every $E_k$ is a finite union of intervals, and
$$ \sum_{k=1}^{m} y_{k-1} \, |E_k| \;\le\; \int_a^b \varphi \;\le\; \sum_{k=1}^{m} y_k \, |E_k| . $$
If every value of $\varphi$ is one of the levels, the lower Lebesgue sum equals $\int_a^b \varphi$.
:::

::: proof
Let $a = x_0 < \dots < x_n = b$ be a partition with $\varphi = c_i$ on $(x_{i-1}, x_i)$. The set $E_k$ is the union of the open pieces $(x_{i-1}, x_i)$ with $y_{k-1} \le c_i < y_k$ and of some of the points $x_i$, so it is a finite union of intervals, and $|E_k| = \sum_{i \in I_k} (x_i - x_{i-1})$, where $I_k$ is the set of the $i$ with $y_{k-1} \le c_i < y_k$. Each $i$ lies in exactly one $I_k$. Hence
$$ \sum_{k} y_{k-1} |E_k| = \sum_{k} \sum_{i \in I_k} y_{k-1} (x_i - x_{i-1}) \le \sum_{k} \sum_{i \in I_k} c_i (x_i - x_{i-1}) = \sum_{i=1}^{n} c_i (x_i - x_{i-1}) = \int_a^b \varphi , $$
and in the same way with $y_k > c_i$ for the upper bound. If each $c_i$ is a level, then $c_i = y_{k-1}$ for $i \in I_k$, and the inequality on the left is an equality.
:::

## Bars and slabs

@fig:riem-lebesgue-sum shows a lower Lebesgue sum in two ways: as bars of height $y_{k-1}$ over the sets $E_k$, and as horizontal slabs, the slab between $y_{j-1}$ and $y_j$ lying over the set $\{f \ge y_j\}$.

::: figure fig:riem-lebesgue-sum {fig=n6-riem-lebesgue-sum width=0.95}
The function of @fig:riem-opening with the levels $y_k = k/10$. Left: bars of height $y_{k-1}$ over $E_k$; the bars over $E_7$, four intervals, are in the accent colour. Right: slabs of height $y_j - y_{j-1}$ over $\{f \ge y_j\}$; the slab over $\{f \ge 0.7\}$ is in the accent colour. Both give $0.45$, below the integral $\frac12$ by less than the spacing $0.1$.
:::

The two pictures give the same number. Let $y_0 = 0 \le f$. Then $y_{k-1} = \sum_{j=1}^{k-1} (y_j - y_{j-1})$, and exchanging the order of the two finite sums gives
$$ \sum_{k=1}^{m} y_{k-1} \, |E_k| = \sum_{k=1}^{m} \sum_{j=1}^{k-1} (y_j - y_{j-1}) \, |E_k| = \sum_{j=1}^{m-1} (y_j - y_{j-1}) \, |\{ f \ge y_j \}| , $$ {#eq:riem-layer-cake}
since the sets $E_k$ with $k > j$ make up $\{f \ge y_j\}$. When the levels get finer, the right side tends to the layer-cake formula $\int f = \int_0^\infty |\{f > t\}| \, dt$, which Chapter 7 proves for every measure.

The program `slices` measures the sets $E_k$ on a grid of $n$ cells, putting a cell into $E_k$ when $f$ at its midpoint lies in $[y_{k-1}, y_k)$.

::: algorithm alg:riem-lebesgue-sum (A Lebesgue sum on a grid)
1. given $f$ on $[a, b]$, levels $y_0 < \dots < y_m$ with $y_0 \le f < y_m$, and a number $n$ of cells
2. set $h = (b - a)/n$ and $s_k = 0$ for $k = 1, \dots, m$
3. for $i = 0, \dots, n - 1$
4. | find the $k$ with $y_{k-1} \le f(a + (i + \frac12) h) < y_k$, and set $s_k = s_k + h$
5. return $\sum_{k=1}^{m} y_{k-1} s_k$
:::

Steps 2 to 5 are these lines, where `level` finds $k$ by bisection.

```go file=examples/N6/slices/slices.go region=lebesgue
size := make([]float64, m+1) // size[k] is the length of E_k
h := (b - a) / float64(n)
for i := 0; i < n; i++ {
    v := f(a + (float64(i)+0.5)*h)
    size[level(ys, v)] += h
}
sum := 0.0
for k := 1; k <= m; k++ {
    sum += ys[k-1] * size[k]
}
return sum
```

For the function of @fig:riem-lebesgue-sum with $n = 20000$ it returns $0.45$ for $m = 10$, and the tests check that it stays within $1/m$ of the Riemann sum for $m = 10$, $100$ and $1000$.

## The sets that slicing needs

For a continuous function the sets $\{f > t\}$ are simple. @fig:riem-slices shows them for a function with four bumps.

::: figure fig:riem-slices {fig=n6-riem-slices width=1.0}
A continuous function $g$ on $[0, 2]$ with four bumps, and the sets $\{g > t\}$ for $t = 0.3$, $0.5$ and $0.7$, drawn thick on the axis. They are unions of $3$, $4$ and $2$ open intervals, with hollow ends, and at each end the graph crosses the dashed line $y = t$.
:::

::: proposition prop:riem-level-sets-open (Level sets of a continuous function)
Let $f \colon \mathbb{R} \to \mathbb{R}$ be continuous and $t \in \mathbb{R}$. Then $\{f > t\}$ is an [[open-set|open set]], and it is the union of countably many disjoint open intervals.
:::

::: proof
Let $f(x) > t$. By continuity there is a $\delta > 0$ with $|f(y) - f(x)| < f(x) - t$ for $|y - x| < \delta$, and then $f(y) > t$. So $\{f > t\}$ contains an interval around each of its points, and it is open. Every open subset of $\mathbb{R}$ is the union of the disjoint open intervals that are its connected components (@exr:mtop-open-sets-of-r). Each of them contains a rational, and different components contain different rationals, so there are countably many.
:::

So for a continuous $f$ the set $\{f > t\}$ has an evident length, the sum of the lengths of its intervals (see also @exr:riem-lebesgue-sums-converge).

Limits destroy this. If $f_n$ increases to $f$, then $f(x) > t$ exactly when $f_n(x) > t$ for some $n$, so
$$ \{ f > t \} = \bigcup_{n \ge 1} \{ f_n > t \} . $$ {#eq:riem-union-of-slices}
For the spikes of @sec:riem-limits, $\{f_n > \frac12\} = \{r_1, \dots, r_n\}$ is finite, but $\{D > \frac12\} = \mathbb{Q} \cap [0, 1]$ is dense and contains no interval, so it is no finite union of intervals. To slice the limit we need a length for such sets, and @eq:riem-union-of-slices suggests the limit of the lengths of the sets $\{f_n > t\}$. The next section turns this into a list of demands.

::: check chk:riem-slicing
1. Compute the lower and the upper Lebesgue sum of the step function of the worked case for the levels $0, 2, 4$.
2. For $f(x) = x$ on $[0, 1]$ and the levels $0, \frac12, 1, \frac32$, find the sets $E_k$, the lower Lebesgue sum, and both sides of @eq:riem-layer-cake.
3. Is $\{f \ge t\}$ open for a continuous $f$? What is $\{f \ge t\}$ in terms of $\{f < t\}$?
:::
