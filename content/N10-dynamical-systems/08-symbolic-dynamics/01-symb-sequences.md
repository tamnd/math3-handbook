---
title: Sequence spaces
---

The names of the points in the opening example are infinite sequences of symbols. This section makes the set of all such sequences into a metric space. Two sequences are close when they agree in a long first block, and the space turns out to be a copy of the Cantor set.

## Sequences of symbols

Fix an integer $N \ge 2$ and the alphabet $\{ 0, 1, \ldots, N - 1 \}$. A word of length $n$ is a finite string $w = w_0 w_1 \ldots w_{n-1}$ of symbols, and a sequence is an infinite string $s = s_0 s_1 s_2 \ldots$, indexed from $0$. Let $\delta(a, b)$ be $0$ when $a = b$ and $1$ otherwise.

::: definition def:symb-sequence-space (The sequence space)
The sequence space $\Sigma_N$ is the set of all sequences $s = s_0 s_1 s_2 \ldots$ with $s_i \in \{ 0, 1, \ldots, N - 1 \}$, with the distance
$$ d(s, t) = \sum_{i = 0}^{\infty} \frac{\delta(s_i, t_i)}{2^i} . $$ {#eq:symb-metric}
:::

The series converges, and $0 \le d(s, t) \le 2$. As a set, $\Sigma_2$ is the Cantor cube $\{ 0, 1 \}^{\mathbb{N}}$ of @def:tych-cantor-cube. The distance @eq:symb-metric is twice the product metric @eq:cpt-product-metric of N3, built on the discrete metric $\delta$ of each factor, with the indices moved by one. So it is a metric, and a sequence of points of $\Sigma_N$ converges exactly when each coordinate converges, that is, when each coordinate is eventually constant. For example, the points $t^{(k)} = 0^k 1 1 1 \ldots$, with $k$ zeros in front, converge to $000\ldots$, since $d(t^{(k)}, 000\ldots) = 2^{1 - k}$.

The metric counts the first disagreement most. If $s$ and $t$ first differ at the place $n$, then
$$ \frac{1}{2^n} \le d(s, t) \le \sum_{i \ge n} \frac{1}{2^i} = \frac{1}{2^{n-1}} . $$
So the first place where two sequences differ fixes their distance up to a factor of $2$.

## Cylinders

The sets of sequences that begin with a given word play the part of the intervals of the line.

::: definition def:symb-cylinder (Cylinder)
Let $w = w_0 \ldots w_{n-1}$ be a word of length $n \ge 1$. The **cylinder set** of $w$ is
$$ [w] = \{ s \in \Sigma_N : s_i = w_i \text{ for } 0 \le i < n \} . $$
:::

The cylinders of length $n$ cut $\Sigma_N$ into $N^n$ disjoint pieces, and each of them is cut into $N$ cylinders of length $n + 1$. For $s \in \Sigma_N$, write $[s_0 \ldots s_{n-1}]$ for the cylinder of length $n$ that contains $s$.

::: proposition prop:symb-cylinders (Cylinders and balls)
Let $s, t \in \Sigma_N$ and $n \ge 1$.

1. If $s_i = t_i$ for all $i < n$, then $d(s, t) \le 2^{-(n-1)}$. If $d(s, t) < 2^{-(n-1)}$, then $s_i = t_i$ for all $i < n$.
2. The open ball of radius $2^{-(n-1)}$ about $s$ lies in the cylinder $[s_0 \ldots s_{n-1}]$, and the cylinder lies in the closed ball of the same radius.
3. Every cylinder is open and closed, and the cylinders form a base of the topology of $\Sigma_N$.
:::

::: proof
Part 1 is the estimate above: if the first difference is at the place $m < n$, then $d(s, t) \ge 2^{-m} \ge 2^{-(n-1)}$. Part 2 restates part 1. For part 3, a point $t \in [w]$ with $w$ of length $n$ has the ball of radius $2^{-(n-1)}$ about it inside $[w]$, by part 2, so $[w]$ is open. Its complement is the union of the other cylinders of length $n$, which are open, so $[w]$ is closed. Every open ball about $s$ contains a cylinder $[s_0 \ldots s_{n-1}]$ with $n$ large, by part 2, so the cylinders form a base.
:::

@fig:symb-cylinders draws the cylinders of $\Sigma_2$ as pieces of the Cantor set, through the map of @thm:tych-cantor-cube.

::: figure fig:symb-cylinders {fig=n10-symb-cylinders panels=1 width=0.8}
The cylinders of $\Sigma_2$ of the lengths $n = 1, 2, 3, 4$, drawn as their images under $h(s) = \sum_k 2 s_k 3^{-(k+1)}$. The cylinder $[w]$ goes to the part of the Cantor set in the interval of length $3^{-n}$ whose ternary digits are $2w$. The cylinders that contain the sequence $s = 01101001\ldots$ are drawn in the accent; they are nested, one in each row. Two sequences in the same cylinder of length $n$ are at the distance at most $2^{-(n-1)}$ for @eq:symb-metric.
:::

## The sequence space is a Cantor set

A point of a metric space is isolated if some ball about it contains no other point. A space is totally disconnected if its only connected subsets are the empty set and the single points.

::: proposition prop:symb-cantor (The sequence space)
The space $\Sigma_N$ is compact, it has no isolated points, and it is totally disconnected. The map
$$ h(s) = \sum_{k = 0}^{\infty} \frac{2 s_k}{3^{k+1}} $$
is a homeomorphism from $\Sigma_2$ onto the Cantor set $C$, and it maps each cylinder $[w]$ onto $C \cap I_w$, where $I_w$ is the interval of @prop:cpt-cantor-digits with the digits $2 w_0, \ldots, 2 w_{n-1}$.
:::

::: proof
Each factor $\{ 0, \ldots, N - 1 \}$ is finite, so compact, and $\Sigma_N$ is compact by @thm:cpt-countable-product, since its metric is twice the product metric. Let $s \in \Sigma_N$ and $n \ge 0$, and let $t$ differ from $s$ only at the place $n$. Then $d(s, t) = 2^{-n}$, so every ball about $s$ contains other points, and $s$ is not isolated.

Let $s \ne t$, and let $n$ be a place where they differ. The cylinder $U = [s_0 \ldots s_n]$ is open and closed by @prop:symb-cylinders, it contains $s$ and not $t$. A set $Y$ that contains $s$ and $t$ is the union of the disjoint sets $Y \cap U$ and $Y \setminus U$, both open in $Y$ and both nonempty. So $Y$ is not connected, and $\Sigma_N$ is totally disconnected.

The statement about $h$ is @thm:tych-cantor-cube, together with @prop:cpt-cantor-digits: the sequences in $[w]$ go to the numbers of $C$ whose first $n$ ternary digits are $2 w_0, \ldots, 2 w_{n-1}$.
:::

By the same argument with the digits $0, 2, \ldots, 2N - 2$ in base $2N - 1$, the space $\Sigma_N$ is homeomorphic to a subset of $[0, 1]$ built like the Cantor set, by keeping $N$ equal intervals out of $2N - 1$ at each stage. A theorem of Brouwer says that every compact metric space that is totally disconnected and has no isolated points is homeomorphic to the Cantor set. So every $\Sigma_N$ is a copy of $C$. For $N = 4$ a direct homeomorphism writes each symbol in two binary digits (@exr:symb-distance).

::: check chk:symb-sequences
1. Find $d(s, t)$ for $s = 0101\,0000\ldots$ and $t = 0110\,0000\ldots$ in $\Sigma_2$, both $0$ from the place $4$ on.
2. Which cylinder of length $3$ contains the ball of radius $\frac14$ about $s = 1011\ldots$?
3. Show that the set of the sequences with $s_0 = s_1$ is open and closed in $\Sigma_2$.
:::
