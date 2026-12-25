---
title: Bipartite expanders
---

For a set $S$ of positions let $N(S)$ be the set of checks that are joined to at least one position of $S$. If all positions have degree $c$, then $|N(S)| \le c|S|$. We want graphs that come close to this bound for all small sets.

::: definition def:expc-expander (Bipartite expander)
Let $c \ge 1$, $0 < \gamma \le 1$ and $0 < \alpha < 1$. A bipartite graph with $n$ positions, each of degree $c$, is a $(c, \gamma, \alpha)$ **bipartite expander** if
$$ |N(S)| > \alpha c |S| \quad \text{for every nonempty set } S \text{ of at most } \gamma n \text{ positions.} $$ {#eq:expc-expansion}
:::

::: lean def:expc-expander
:::

For a single position this holds, since $|N(S)| = c$. For $\gamma n < 1$ the condition is empty. It cannot hold for large sets, because $|N(S)| \le m$. If $\alpha$ is near 1, almost no two edges from a small set meet.

## Unique neighbours

::: definition def:expc-unique-neighbour (Unique neighbour)
Let $S$ be a set of positions. A **unique neighbour** of $S$ is a check that is joined to exactly one position of $S$.
:::

::: lean def:expc-unique-neighbour
:::

::: theorem thm:expc-unique (Expansion gives unique neighbours)
Let $G$ be a $(c, \gamma, \alpha)$ bipartite expander with $\alpha \ge 1/2$. Then every nonempty set $S$ of at most $\gamma n$ positions has more than $(2\alpha - 1)c|S|$ unique neighbours. In particular, it has at least one.
:::

::: proof
Let $u$ be the number of unique neighbours of $S$ (@fig:expc-expansion shows a set with $u = 6$). The other $|N(S)| - u$ checks of $N(S)$ have at least two edges to $S$. There are $c|S|$ edges at $S$, so
$$ c|S| \ge u + 2(|N(S)| - u) = 2|N(S)| - u . $$
So $u \ge 2|N(S)| - c|S| > (2\alpha - 1)c|S|$ by @eq:expc-expansion. For $\alpha \ge 1/2$ this is at least 0, so $u > 0$.
:::

::: lean thm:expc-unique
:::

::: figure fig:expc-expansion {fig=d5-expc-expansion width=0.72}
Four positions of degree 3 (filled) and their nine neighbours among the checks. Six neighbours are unique (double circles) and three have two edges. The proof counts the 12 edges: $6 + 2 \cdot 3 = 12$.
:::

::: example ex:expc-lines (A graph from points and lines)
The positions are the 169 points $(x, y)$ of the plane $\mathbb{F}_{13}^2$. The checks are the 143 lines $y + ix = b$ with $0 \le i \le 10$ and $b \in \mathbb{F}_{13}$. Join a point to the lines that contain it. Each point lies on one line for each $i$, so $c = 11$, and each line has 13 points.

Two points lie on at most one common line. Add the points of a set $S$ one after the other. The $r$-th point brings at least $11 - (r - 1)$ new lines, so with $s = |S|$
$$ |N(S)| \ge 11s - \frac{s(s - 1)}{2} . $$
This is more than $\frac{3}{4} \cdot 11s$ exactly when $s - 1 < 11/2$, that is, for $s \le 6$. So the graph is an $(11, 6/169, 3/4)$ bipartite expander. A program finds that the 143 checks have rank 133, so the code has dimension 36.
:::

## Search for sets with few neighbours

The loss of a set $S$ is $c|S| - |N(S)|$. To find the exact expansion we need all sets of size $s$ with a large loss. There are $\binom{n}{s}$ sets, but we need not visit all of them. By @exr:expc-peel a set of $r \ge 2$ positions with loss $\ell$ has a position whose removal leaves loss at least $\ell - \lfloor 2\ell/r \rfloor$. So we can build the sets one position at a time.

::: algorithm alg:expc-expansion (All sets with a large loss)
1. input: a graph with all positions of degree $c$, a size $s \ge 1$ and a loss $\ell_s \ge 0$
2. for $r = s, \dots, 2$: $\ell_{r-1} = \ell_r - \lfloor 2\ell_r/r \rfloor$
3. the list has all sets $\{i\}$ if $\ell_1 \le 0$, and it is empty if $\ell_1 > 0$
4. for $r = 2, \dots, s$: replace the list by all sets $S \cup \{i\}$ with $S$ in the list, $i \notin S$ and loss at least $\ell_r$
5. output: the list
:::

In the program `shared[i]` is the number of checks of $i$ in $N(S)$, and `need[r]` is $\ell_r$.

```go file=examples/D5/expander/expander.go region=search
for r := 2; r <= s; r++ {
    var larger [][]int
    seen := map[string]bool{}
    for _, set := range sets {
        near := neighbours(g, set)
        shared := make([]int, len(g.Left)) // how many checks of i are in near
        for j := range near {
            for _, i := range g.Right[j] {
                shared[i]++
            }
        }
        for i := range g.Left {
            if c*(r-1)-len(near)+shared[i] < need[r] || slices.Contains(set, i) {
                continue
            }
            t := append(slices.Clone(set), i)
            slices.Sort(t)
            if k := key(t); !seen[k] {
                seen[k] = true
                larger = append(larger, t)
            }
        }
    }
    sets = larger
}
```

For $G_{1000}$ this search gives the exact least values of $|N(S)|$ for $|S| = 1, \dots, 6$. They are $5, 7, 10, 13, 16$ and $19$. The value 7 comes from a single pair of positions with three common checks. The ratio $|N(S)|/(5|S|)$ is $0.7$ for this pair, so $G_{1000}$ is no expander with $\alpha = 3/4$ and $\gamma n \ge 2$. For larger sets the search takes too long. A greedy search then gives sets with few neighbours, and so only upper bounds for the least ratio (@fig:expc-random).

::: figure fig:expc-random {fig=d5-expc-random width=0.9}
Upper bounds for the least ratio $|N(S)|/(c|S|)$ among the sets of one size, in three random $(c, 2c)$-regular graphs with $n = 1000$. The sets come from a greedy search with all 1000 starts. For $c = 5$ and $|S| \le 6$ the values are exact.
:::

## Random graphs expand

Small sets can have bad luck, as the pair in $G_{1000}$ shows. For large $n$ and $c \ge 5$ this happens with small probability, even for $\alpha = 3/4$.

::: theorem thm:expc-random (Random graphs are expanders) {lean="none: a union bound over all sets of positions in a random bipartite graph with limits; the proof is long"}
Let $c \ge 2$, $\beta > 0$ and $0 < \alpha < 1 - 1/c$. There is a $\gamma \in (0, 1]$ with the following property. Let $m = \lceil \beta n \rceil$, and join each of $n$ positions to $c$ different checks among $m$, uniformly and independently. For $n \to \infty$ the probability that this graph is a $(c, \gamma, \alpha)$ bipartite expander tends to 1.
:::

::: proof
Let $\delta = (1 - \alpha)c - 1$, so $\delta > 0$. Let $n$ be so large that $m \ge c$. We choose $\gamma$ later, with $\alpha c \gamma \le \beta$.

*One size.* Let $1 \le s \le \gamma n$ and $t = \lfloor \alpha c s \rfloor$, so $t \le \beta n \le m$. Let $p_s$ be the probability that some set $S$ of size $s$ has $|N(S)| \le \alpha c s$. Then $N(S)$ lies in some set $T$ of $t$ checks. For $t < c$ this is impossible. For $t \ge c$ fix $S$ and $T$. One position has all its checks in $T$ with probability $\binom{t}{c}/\binom{m}{c} \le (t/m)^c$. So all $s$ positions do with probability at most $(t/m)^{cs}$. The probability that this happens for some pair $(S, T)$ is at most the expected number of such pairs (@eq:dp-count-mean), so
$$ p_s \le \binom{n}{s} \binom{m}{t} \Bigl( \frac{t}{m} \Bigr)^{cs} . $$ {#eq:expc-union}
Since $b^b/b! \le e^b$, we have $\binom{a}{b} \le (ea/b)^b$. Then the right side is at most
$$ \Bigl( \frac{en}{s} \Bigr)^{s} e^{t} \Bigl( \frac{t}{m} \Bigr)^{cs - t} . $$
Here $t \le \alpha c s$, so $cs - t \ge (1 - \alpha)cs$. Also $t/m \le \alpha c s/(\beta n) \le 1$. So
$$ p_s \le \Bigl[ K \Bigl( \frac{s}{n} \Bigr)^{\delta} \Bigr]^{s} , \qquad K = e^{1 + \alpha c} \Bigl( \frac{\alpha c}{\beta} \Bigr)^{(1 - \alpha)c} . $$ {#eq:expc-term}

*All sizes.* Choose $\gamma$ so small that also $K \gamma^{\delta} \le 1/2$. For $s \le \sqrt{n}$ the bracket is at most $\varepsilon_n = K n^{-\delta/2}$. When $\varepsilon_n \le 1/2$, these $p_s$ have a sum of at most $\varepsilon_n + \varepsilon_n^2 + \dots \le 2\varepsilon_n$. For $\sqrt{n} < s \le \gamma n$ we have $p_s \le 2^{-s}$, and these $p_s$ have a sum of at most $2 \cdot 2^{-\sqrt{n}}$. Both bounds tend to 0.
:::

The condition $\alpha < 1 - 1/c$ is needed, at least for regular graphs (@exr:expc-cycles). So $\alpha \ge 3/4$ needs $c \ge 5$, and $\alpha \ge 1/2$ needs $c \ge 3$. The $\gamma$ of the proof is small. For $\beta = 1/2$ and $\alpha = 3/4$ it is about $2.4 \cdot 10^{-5}$ for $c = 10$ and $2.2 \cdot 10^{-4}$ for $c = 20$.

The theorem does not give one particular graph, and no fast test of the property @eq:expc-expansion is part of it. Explicit graphs are known. The next statement is a theorem of M. Capalbo, O. Reingold, S. Vadhan and A. Wigderson, which we do not prove.

::: proposition prop:expc-capalbo (Explicit expanders, stated) {lean="none: the construction of Capalbo, Reingold, Vadhan and Wigderson is not in Mathlib; the book gives no proof"}
Let $0 < \varepsilon < 1$ and $0 < \beta \le 1$. There are $c$ and $\gamma > 0$, and an algorithm that builds, for infinitely many $n$, a $(c, \gamma, 1 - \varepsilon)$ bipartite expander with $n$ positions and at most $\beta n$ checks. Its running time is polynomial in $n$.
:::

This follows from [@capalbo2002, Theorem 7.1], for a constant ratio $n/m$ and a constant $\varepsilon$. Graphs with $\alpha$ near 1 are called lossless expanders.

::: check chk:expc-expanders
1. In @ex:expc-lines let $S$ have 3 points. What do the bound of the example and @thm:expc-unique, which needs $\alpha \ge 1/2$, say about the number of unique neighbours?
2. A graph has $c = 3$, and two positions have the same three checks. For which $\alpha$ can it be a $(3, \gamma, \alpha)$ bipartite expander with $\gamma n \ge 2$?
3. For which $c$ does @thm:expc-random, which needs $\alpha < 1 - 1/c$, give expanders with $\alpha = 0.9$?
:::
