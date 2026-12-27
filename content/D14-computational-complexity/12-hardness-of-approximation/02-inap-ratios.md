---
title: Ratios and schemes
---

## Problems with a value

::: definition def:inap-ratio (NP optimization problem, approximation ratio, scheme) {lean="none: this library has no optimization problems with a time bound"}
An [[optimization-problem-np|**NP optimization problem**]] consists of

- a set of instances that can be recognized in polynomial time,
- for each instance $x$ a set of *feasible solutions*, which is not empty. Their length is at most a fixed polynomial in $|x|$, and a polynomial-time algorithm decides if a string is a feasible solution of $x$,
- an integer value $c(x, y) \geq 0$ for each feasible solution $y$, which is computed in polynomial time,
- the word "maximize" or "minimize".

The optimum $\mathrm{opt}(x)$ is the largest or the least value of a feasible solution. An [[approximation-algorithm|**approximation algorithm**]] is a polynomial-time algorithm that finds a feasible solution $y$ for each instance $x$. It has the [[approximation-ratio|**approximation ratio**]] $\rho$ if for all $x$
$$
c(x, y) \leq \rho \cdot \mathrm{opt}(x) \ \text{(minimize, } \rho \geq 1\text{)}, \qquad c(x, y) \geq \rho \cdot \mathrm{opt}(x) \ \text{(maximize, } 0 < \rho \leq 1\text{)}.
$$
The ratio may also be a function of the instance, for example of the number $n$ of cities. A [[polynomial-time-approximation-scheme|**polynomial-time approximation scheme**]] is an algorithm with the input $x$ and a rational number $\varepsilon \in (0, 1)$. It has the ratio $1 + \varepsilon$ for a minimization problem and $1 - \varepsilon$ for a maximization problem. For each fixed $\varepsilon$ its running time is at most a polynomial in $|x|$.
:::

There are finitely many solutions, so the optimum exists. If the optimum of a minimization problem is $0$, then an algorithm with any ratio must find a best solution.

The polynomial of a scheme may change with $\varepsilon$. A time of $n^{1/\varepsilon}$ is allowed, although one percent then costs $n^{100}$. The next scheme is much better: its time is a polynomial in $|x|$ and in $1/\varepsilon$. C7 calls such a scheme fully polynomial.

## Knapsack: round the values

By @thm:dyp-knapsack a table finds the best packing in time $O(nW)$ for the capacity $W$. This is not polynomial, since $W$ has only about $\log_2 W$ digits. We use a table over the *values* and make the values small first. A small change of all values changes the best value only a little.

::: proposition prop:inap-knapsack (A scheme for the knapsack problem) {lean="none: this library has no optimization problems with a time bound"}
The knapsack problem has a scheme that needs at most $n(n^2/\varepsilon + 1)$ table entries. Its running time is at most a polynomial in the length of the input and in $1/\varepsilon$.
:::

::: proof
*The table.* Let the weights be $w_i \geq 1$, the values $v_i \geq 0$, and let $V = \sum_i v_i$. For $0 \leq i \leq n$ and $0 \leq p \leq V$ let $L(i, p)$ be the least weight of a subset of the first $i$ items with value exactly $p$, or $\infty$ if there is none. Then $L(0, 0) = 0$, $L(0, p) = \infty$ for $p > 0$, and for $i \geq 1$
$$
L(i, p) = \min\bigl(L(i - 1, p),\ w_i + L(i - 1, p - v_i)\bigr),
$$
where the second term is left out if $p < v_i$. The largest $p$ with $L(n, p) \leq W$ is the optimum, and the walk back through the table finds a set. This gives a best packing with about $n(V + 1)$ entries.

*Rounding.* Remove all items with $w_i > W$, since they are in no feasible set. Let $n$ be the number of items that are left. If there are none, or if all values are $0$, then the empty set is a best packing. Otherwise let $v_{\max} > 0$ be the largest value and
$$
K = \frac{\varepsilon v_{\max}}{n}, \qquad v_i' = \lfloor v_i / K \rfloor .
$$
Find a best set $S$ for the values $v_i'$ with the table, and output $S$. It is feasible, since the weights did not change.

*The error.* We have $K v_i' \leq v_i < K v_i' + K$. Let $O$ be a best set for the values $v_i$. Then
$$
\sum_{i \in S} v_i \geq K \sum_{i \in S} v_i' \geq K \sum_{i \in O} v_i' \geq \sum_{i \in O} v_i - nK = \mathrm{opt} - \varepsilon v_{\max} \geq (1 - \varepsilon)\, \mathrm{opt} .
$$
The second step holds because $S$ is best for the values $v_i'$. The last one holds because the item with the value $v_{\max}$ fits by itself, so $\mathrm{opt} \geq v_{\max}$.

*The time.* Each $v_i'$ is at most $n/\varepsilon$, so the sum of the $v_i'$ is at most $n^2/\varepsilon$. The table has at most $n(n^2/\varepsilon + 1)$ entries besides the row for $i = 0$. Each entry is a number with at most the length of $\sum_i w_i$.
:::

::: example ex:inap-knapsack (Four items)
Take the pairs of weight and value $(3, 297)$, $(4, 401)$, $(5, 498)$, $(6, 612)$, the capacity $W = 10$ and $\varepsilon = \frac12$. The best set has the items $2$ and $4$ with weight $10$ and value $1013$. Here $K = \frac12 \cdot 612/4 = 76.5$, and the rounded values are $3, 5, 6, 8$. The best set for them is again $\{2, 4\}$, with the rounded value $13$. The table has $23$ columns in place of $1809$. The promise was only half of the optimum, that is $506.5$. The answer is the optimum itself (@fig:inap-rounding).
:::

::: figure fig:inap-rounding {fig=d14-inap-rounding width=0.95}
The four values of @ex:inap-knapsack on the scale of $K = 76.5$. Each value goes down to the next multiple of $K$, so it loses less than $K$.
:::

The function `Scheme` does the rounding with integers. The error is `a/b`, so the rounded value is $\lfloor v \cdot bn/(a \cdot v_{\max}) \rfloor$. The function `Best` fills the table of the proof and returns the indices of a best set.

```go file=examples/D14/approx/approx.go region=scheme
// Scheme returns a set of items of weight at most capacity. Its value is at least 1 - a/b times the
// largest value. The value v of an item becomes the integer part of v/scale for scale = (a/b)*top/n.
func Scheme(weights, values []int, capacity, a, b int) []int {
    var items, light, small []int // the items that fit, with weights and rounded values
    top := 0
    for i, w := range weights {
        if w <= capacity {
            items, light = append(items, i), append(light, w)
            top = max(top, values[i])
        }
    }
    if top == 0 {
        return nil
    }
    for _, i := range items {
        small = append(small, values[i]*b*len(items)/(a*top))
    }
    chosen := Best(light, small, capacity)
    for j, k := range chosen {
        chosen[j] = items[k]
    }
    return chosen
}
```

## Tours: nothing at all

::: proposition prop:inap-tsp (No ratio for arbitrary distances) {lean="none: this library has no optimization problems with a time bound"}
Let $\rho(n) \geq 1$ be an integer that is computed from $n$ in time polynomial in $n$. If $\mathrm{P} \neq \mathrm{NP}$, then no approximation algorithm for the travelling salesman problem with arbitrary distances has the ratio $\rho(n)$ for $n$ cities.
:::

::: proof
Let $A$ be such an algorithm. We decide in polynomial time if a graph $G$ with $n$ vertices has a Hamiltonian cycle. This is an $\mathrm{NP}$-complete problem (@prop:ckl-undirected). For $n \leq 2$ the answer is no. For $n \geq 3$ the cities are the vertices, with the distances
$$
d(u, v) = 1 \ \text{ if } uv \text{ is an edge}, \qquad d(u, v) = n\rho(n) + 1 \ \text{ if not.}
$$
The numbers have polynomial length. If $G$ has a Hamiltonian cycle, then the optimum is $n$, and $A$ finds a tour of length at most $n\rho(n)$. If $G$ has none, then each tour uses a pair that is no edge, so it has a length of at least $n\rho(n) + 1$. So the length of the tour of $A$ gives the answer.
:::

The factor $\rho(n) = 2^n$ is allowed: it has $n + 1$ binary digits. For $n = 5$ and the factor $100$ the distances are $1$ and $501$. A graph with a Hamiltonian cycle has a tour of length $5$. Without one, each tour has a length of at least $505$.

The proof makes distances that break the triangle inequality: a way through a third city can be shorter than the direct way. If the triangle inequality holds, a ratio of $\frac32$ is possible (@exr:inap-metric-tsp).

The proof has a form that we use again and again. The reduction sends "yes" to a small optimum and "no" to a large one, and *no instance lies between*. The wider the gap, the more algorithms it excludes.

::: check chk:inap-ratios
1. In @ex:inap-knapsack, how small must $\varepsilon$ be so that @prop:inap-knapsack promises a set of value $1013$? All values are integers.
2. Why does the scheme first remove the items that are heavier than $W$? Which step of the proof fails without this?
3. Is "find a Hamiltonian cycle of least length in a graph with edge lengths" an NP optimization problem in the sense of @def:inap-ratio?
:::
