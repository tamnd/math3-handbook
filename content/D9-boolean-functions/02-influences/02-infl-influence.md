---
title: The influence of a coordinate
---

This section turns the count of the opening into a definition for every Boolean function. Recall that $x^{\oplus i}$ is the point $x$ with the sign of $x_i$ changed.

::: definition def:infl-influence (Influence of a coordinate) {lean="none: planned for Math3/D9/Ch02Influence.lean, which is not written yet"}
Let $f \colon \{-1, 1\}^n \to \{-1, 1\}$ and $i \in [n]$. The coordinate $i$ is a **pivotal coordinate** for $f$ at the point $x$ if $f(x) \ne f(x^{\oplus i})$. The **influence of the coordinate** $i$ on $f$ is

$$ \operatorname{Inf}_i[f] = \Pr_x\big[ f(x) \ne f(x^{\oplus i}) \big] , $$

the probability that $i$ is a pivotal coordinate at a uniform random point $x$. The **total influence** of $f$ is $\mathbf{I}[f] = \sum_{i=1}^{n} \operatorname{Inf}_i[f]$, and $\operatorname{MaxInf}[f] = \max_i \operatorname{Inf}_i[f]$ is the largest influence.
:::

The coordinate $i$ is a pivotal coordinate at $x$ exactly when it is one at $x^{\oplus i}$. So the points come in pairs, and the influence is the share of the pairs $\{x, x^{\oplus i}\}$ on which $f$ takes two values. These pairs are the edges of the [[hypercube-graph|hypercube]] $Q_n$ (@def:graph-hypercube) in the direction $i$, when we write each point as a word of bits.

## Two ways to read the total influence

Each of the $n$ directions has $2^{n-1}$ edges, so $Q_n$ has $n 2^{n-1}$ edges. Let $b_i$ be the number of edges in the direction $i$ whose two ends have different values. An edge of this kind has two ends, and $i$ is a pivotal coordinate at both. So $\operatorname{Inf}_i[f] = 2 b_i / 2^n = b_i / 2^{n-1}$, and

$$ \mathbf{I}[f] = \sum_{i=1}^n \frac{b_i}{2^{n-1}} = n \cdot \frac{b_1 + \dots + b_n}{n 2^{n-1}} . $$

So the total influence is $n$ times the share of the edges of the cube with two different values. For the second reading, let $N(x)$ be the number of pivotal coordinates of $f$ at $x$. Then $N(x) = \sum_i 1[f(x) \ne f(x^{\oplus i})]$, and linearity of the mean gives

$$ \mathbf{I}[f] = \mathbb{E}_x[N(x)] . $$

The total influence is the mean number of pivotal coordinates.

@fig:infl-edges shows the majority of three bits. Six of the twelve edges have two values, two in each direction. So $\operatorname{Inf}_i[\mathrm{Maj}_3] = \frac{2}{4} = \frac{1}{2}$ for each $i$, and $\mathbf{I}[\mathrm{Maj}_3] = \frac{3}{2} = 3 \cdot \frac{6}{12}$.

::: example ex:infl-small (AND, a parity and the selector)
For $\mathrm{AND}_n$, the coordinate $i$ is a pivotal coordinate at $x$ exactly when all other coordinates are $-1$. Then $x_i$ by itself decides if all inputs are true. This has probability $2^{-(n-1)}$, so $\operatorname{Inf}_i[\mathrm{AND}_n] = 2^{1-n}$ and $\mathbf{I}[\mathrm{AND}_n] = n 2^{1-n}$. For $n = 3$ each influence is $\frac{1}{4}$.

For the parity $\chi_S$, a change of $x_i$ with $i \in S$ changes the sign of the product at every point. So $\operatorname{Inf}_i[\chi_S] = 1$ for $i \in S$ and $0$ for $i \notin S$, and $\mathbf{I}[\chi_S] = |S|$.

Let $f$ be the selector of @ex:wcub-selector: $f(x) = x_2$ if $x_1 = 1$ and $f(x) = x_3$ if $x_1 = -1$. The bit $x_1$ is a pivotal coordinate when $x_2 \ne x_3$, with probability $\frac{1}{2}$. The bit $x_2$ is a pivotal coordinate when $x_1 = 1$, and $x_3$ when $x_1 = -1$. So all three influences are $\frac{1}{2}$, and $\mathbf{I}[f] = \frac{3}{2}$.
:::

::: example ex:infl-address (Address bits and data bits)
The address function of @exr:wcub-address has two address bits $x_1, x_2$ and four data bits. It returns the data bit with the index $(x_1, x_2)$. A data bit is a pivotal coordinate exactly when the address points to it, with probability $\frac{1}{4}$. An address bit is a pivotal coordinate when the change of this bit moves the address to a data bit with the other value. The two data bits are independent, so this has probability $\frac{1}{2}$. The total influence is $2 \cdot \frac{1}{2} + 4 \cdot \frac{1}{4} = 2$.
:::

::: example ex:infl-majority-five (The majority of five, by edges)
Let $k(x)$ be the number of coordinates $-1$ of $x$. Then $\mathrm{Maj}_5(x) = -1$ exactly when $k(x) \ge 3$. At a point with $k = 2$, each of the three coordinates $1$ is a pivotal coordinate, since a change makes $k = 3$. At a point with $k = 3$, each of the three coordinates $-1$ is a pivotal coordinate. At all other points there is no pivotal coordinate. There are $\binom{5}{2} + \binom{5}{3} = 20$ points with $k = 2$ or $k = 3$, so

$$ \mathbf{I}[\mathrm{Maj}_5] = \mathbb{E}[N] = \frac{20 \cdot 3}{32} = \frac{15}{8} . $$

By symmetry each influence is $\frac{3}{8}$. @sec:infl-derivative finds the same number from the coefficients.
:::

The program in examples/D9/influence counts the edges with two values directly. A point is a number whose bit $j$ is $1$ when $x_{j+1} = -1$, so `x^(1<<i)` is the point $x^{\oplus (i+1)}$. The influence is `c[i]` over $2^n$.

```go file=examples/D9/influence/influence.go region=pivotal
for i := range n {
    for x := range v {
        if v[x] != v[x^(1<<i)] {
            c[i]++
        }
    }
}
```

It finds $\frac{70}{256}$ for each voter of $\mathrm{Maj}_9$ and $\frac{1}{4}$ for each voter of the committees of @sec:infl-opening.

::: check chk:infl-influence

1. Find $\operatorname{Inf}_i[\mathrm{OR}_2]$ and $\mathbf{I}[\mathrm{OR}_2]$.
2. How many edges of $Q_3$ have two values for the parity $x_1 x_2 x_3$?
3. Show that $\operatorname{Inf}_i[-f] = \operatorname{Inf}_i[f]$ and that $\operatorname{Inf}_i[g] = \operatorname{Inf}_i[f]$ for $g(x) = f(-x)$.
:::
