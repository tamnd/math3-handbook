---
title: The exponential formula
---

Many labelled objects fall apart into pieces that cannot be split further: a graph into its connected components, a permutation into its cycles, a set partition into its blocks. The pieces lie on label sets that do not meet, and they have no order. So the object is a set of pieces, and the set construction gives its series from the series of the pieces. This is the **exponential formula**, and it works in both directions.

## Objects made of connected parts

::: theorem thm:lbl-exponential-formula (The exponential formula) {lean="none: same, plus the decomposition into parts"}
Let $\mathcal{G}$ and $\mathcal{C}$ be labelled classes with $c_0 = 0$ and $\mathcal{G} \cong \operatorname{SET}(\mathcal{C})$, with the series $G(x)$ and $C(x)$.

1. $G(x) = \exp C(x)$.
2. For $n \ge 1$,
$$ g_n = \sum_{k=1}^{n} \binom{n-1}{k-1} c_k \, g_{n-k} . $$ {#eq:lbl-exp-recurrence}
3. $C(x)$ is the only series with the constant term 0 whose exponential is $G(x)$.
4. Let $g_{n,k}$ be the number of objects of $\mathcal{G}$ of size $n$ with $k$ parts. Then
$$ \sum_{n, k \ge 0} g_{n,k} \, u^k \frac{x^n}{n!} = \exp \bigl( u \, C(x) \bigr) . $$ {#eq:lbl-exp-bivariate}
:::

::: proof
Part 1 is @thm:lbl-set-cycle. For part 2, take the derivative of $G = \exp C$. By part 2 of @lem:smb-exp-log, $G' = C' G$. The coefficient of $x^{n-1}/(n-1)!$ in $G'$ is $g_n$, and in $C' G$ it is $\sum_{j} \binom{n-1}{j} c_{j+1} g_{n-1-j}$ by @thm:lbl-product. Put $k = j + 1$.

For part 3, let $D$ be a series with $d_0 = 0$ and $\exp D = G$. The proof of part 2 used only these two facts, so @eq:lbl-exp-recurrence holds with $d_k$ in place of $c_k$. The term with $k = n$ is $d_n g_0 = d_n$, so the recurrence gives $d_n$ from $g_1, \dots, g_n$ and $d_1, \dots, d_{n-1}$. By induction on $n$, $d_n = c_n$ for all $n$.

For part 4, the objects with $k$ parts form $\operatorname{SET}_k(\mathcal{C})$, with the series $C(x)^k/k!$ by @thm:lbl-set-cycle. Multiply by $u^k$ and sum over $k$.
:::

The recurrence @eq:lbl-exp-recurrence has a direct proof as well. In an object of size $n$, look at the part that holds the label $n$. If it has $k$ labels, there are $\binom{n-1}{k-1}$ choices for its other labels, $c_k$ choices for the part itself and $g_{n-k}$ choices for the rest. By part 3, we may call $C(x)$ the logarithm of $G(x)$ and write $C = \log G$. When $G = 1/(1 - A)$, this agrees with @eq:smb-exp-log by part 3 of @lem:smb-exp-log.

The parts are often called the connected parts of the object. The theorem makes no use of a meaning of "connected". It needs only that each object of $\mathcal{G}$ is a set of parts from $\mathcal{C}$ in exactly one way.

## Connected graphs

A **connected labelled graph** is a connected graph on the vertex set $[n]$ for some $n \ge 1$, and we write $\mathcal{C}$ for their class. A graph on $[n]$ is the set of its [[connected-component|connected components]], each a connected graph on its own set of vertices, and @fig:lbl-components shows one split. Each component, reduced to the labels $1, \dots, k$, is an object of $\mathcal{C}$.

::: figure fig:lbl-components {fig=d2-lbl-components width=0.9}
A graph on the labels 1 to 12 with four connected components, each in its own colour. Its parts lie on the label sets $\{1, 5, 9, 12\}$, $\{2, 6, 7\}$, $\{3, 8, 10, 11\}$ and $\{4\}$, which split $[12]$.
:::

::: theorem thm:lbl-connected-graphs (Connected labelled graphs) {lean="none: rests on the exponential formula"}
Let $c_n$ be the number of connected labelled graphs on $[n]$, with $c_0 = 0$. Then
$$ \sum_{n \ge 1} c_n \frac{x^n}{n!} = \log \sum_{n \ge 0} 2^{\binom{n}{2}} \frac{x^n}{n!} , $$ {#eq:lbl-connected}
and $c_n = 2^{\binom{n}{2}} - \sum_{k=1}^{n-1} \binom{n-1}{k-1} c_k \, 2^{\binom{n-k}{2}}$ for $n \ge 1$.
:::

::: proof
The split into components is a bijection from the graphs on $[n]$ to the sets of connected graphs on label sets that split $[n]$. So $\mathcal{G} \cong \operatorname{SET}(\mathcal{C})$, and parts 2 and 3 of @thm:lbl-exponential-formula give the two claims, with $g_n = 2^{\binom{n}{2}}$.
:::

The recurrence gives $c_3 = 8 - (1 \cdot 1 \cdot 2 + 2 \cdot 1 \cdot 1) = 4$, the three paths and the triangle, and $c_4 = 64 - (8 + 6 + 12) = 38$, as in @fig:lbl-opening. The algorithm below runs it.

::: algorithm alg:lbl-connected-graphs (Connected labelled graphs)
1. input: a number $N \ge 1$
2. for $n = 0, \dots, N$: $g_n \gets 2^{n(n-1)/2}$
3. for $n = 1, \dots, N$:
4. | $c_n \gets g_n$
5. | for $k = 1, \dots, n - 1$: $c_n \gets c_n - \binom{n-1}{k-1} c_k \, g_{n-k}$
6. return $c_1, \dots, c_N$
:::

Line 5 removes the graphs in which the component of the vertex $n$ has only $k < n$ vertices. The algorithm uses about $N^2$ operations on integers with up to $N^2/2$ bits. In `examples/D2/labelled` the loop reads:

```go file=examples/D2/labelled/labelled.go region=connected
for n := 1; n < size; n++ {
    c[n].Set(g[n])
    for k := 1; k < n; k++ {
        t.Mul(binom(n-1, k-1), c[k])
        c[n].Sub(c[n], t.Mul(t, g[n-k])) // remove the graphs where the part of n has k vertices
    }
}
```

The same package computes the logarithm of the series of all graphs with the function `Log` of `examples/D2/series`, and the test checks that both ways agree up to $n = 29$. The first values are
$$ 1, \ 1, \ 4, \ 38, \ 728, \ 26704, \ 1866256, \ 251548592 \qquad (n = 1, \dots, 8) . $$
@fig:lbl-connected-table compares them with all graphs. Most graphs are connected, and the share of the others falls fast. A graph with an isolated vertex is not connected, and there are at most $n \, 2^{\binom{n-1}{2}}$ such graphs. Their share is at most $n/2^{n-1}$, and for large $n$ this is the main way to fail.

::: figure fig:lbl-connected-table {fig=d2-lbl-connected-table width=0.85}
The numbers of all graphs and of the connected graphs on $[n]$ for $n \le 8$, on a scale of powers of 10, as two coloured series of points. The two curves come together: for $n = 8$, the connected graphs are 93.7 per cent of all graphs.
:::

## Permutations and partitions again

The cycles of a permutation are its connected parts, and @fig:lbl-permutation-cycles draws them. Here $\mathcal{C} = \mathcal{K}$, the cyclic permutations, and the exponential formula is the identity $\exp \log \frac{1}{1 - x} = \frac{1}{1 - x}$ of @sec:lbl-constructions. The recurrence @eq:lbl-exp-recurrence reads $n! = \sum_k \binom{n-1}{k-1} (k - 1)! \, (n - k)!$: the cycle of $n$ has $k$ elements in $\binom{n-1}{k-1} (k - 1)!$ ways, and each term of the sum is $(n - 1)!$.

::: figure fig:lbl-permutation-cycles {fig=d2-lbl-permutation-cycles width=0.9}
The permutation $4 7 1 3 9 6 2 5 8$ of $[9]$ in one-line notation, and its cycles $(1 4 3)$, $(2 7)$, $(5 9 8)$ and $(6)$. Each cycle is drawn as a ring of arrows in its own colour. The cycles are the connected parts of the permutation.
:::

The blocks of a set partition are its connected parts, with $\mathcal{C} = \mathcal{U}_{\ge 1}$, and the formula is @eq:lbl-bell-egf. The recurrence @eq:lbl-exp-recurrence with $c_k = 1$ is $B_n = \sum_k \binom{n-1}{k-1} B_{n-k}$, the recurrence of the Bell numbers in D1. The next section counts the permutations and partitions whose parts have restricted sizes.

::: check chk:lbl-exponential
1. Use the recurrence of @thm:lbl-connected-graphs to compute $c_5$ from $c_1, \dots, c_4$.
2. A forest on $[n]$ is a set of trees. Use the recurrence @eq:lbl-exp-recurrence with $c_k = k^{k-2}$ from Cayley's formula to count the forests on $[3]$ and $[4]$.
3. Use @eq:lbl-exp-bivariate to write the series of the graphs on $[n]$ with exactly two components.
:::
