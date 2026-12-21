---
title: The Urysohn lemma
---

A normal space gives one open set at a time: by part 2 of @prop:sax-regular-nbhd, a closed set $F$ inside an open set $W$ has an open $V$ with $F \subseteq V \subseteq \overline{V} \subseteq W$. We use this step for each dyadic rational in turn.

::: theorem thm:ury-urysohn (The Urysohn lemma)
Let $A$ and $B$ be disjoint closed sets of a normal space $X$. Then there is a continuous $f \colon X \to [0, 1]$ with $f = 0$ on $A$ and $f = 1$ on $B$.
:::

::: proof
Let $D_n$ be the set of the numbers $k/2^n$ with $0 \le k \le 2^n$, and $D$ the union of the $D_n$. We choose open sets $U_r$ for $r \in D_0$, then for $r \in D_1$, and so on, with
$$ A \subseteq U_0, \qquad U_1 = X \setminus B, \qquad \overline{U_r} \subseteq U_s \quad \text{for } r < s . $$
For $D_0 = \{ 0, 1 \}$, put $U_1 = X \setminus B$. It is open and contains the closed set $A$, so the step above gives an open $U_0$ with $A \subseteq U_0 \subseteq \overline{U_0} \subseteq U_1$.

Suppose that the sets for $D_{n-1}$ are chosen. A new point of $D_n$ has the form $r = (2k + 1)/2^n$, and it lies between the two neighbours $r^- = k/2^{n-1}$ and $r^+ = (k + 1)/2^{n-1}$ in $D_{n-1}$. The closed set $\overline{U_{r^-}}$ lies in the open set $U_{r^+}$, so the step gives an open $U_r$ with
$$ \overline{U_{r^-}} \subseteq U_r \subseteq \overline{U_r} \subseteq U_{r^+} . $$
Now $\overline{U_r} \subseteq U_s$ holds for each two neighbours $r < s$ in $D_n$. For any $r < s$ in $D_n$, let $r'$ be the neighbour of $r$ on the right. Then $\overline{U_r} \subseteq U_{r'}$, and $U_{r'} \subseteq U_s$ since the sets grow along $D_n$. So the condition holds for all pairs in $D_n$.

The sets $(U_r)_{r \in D}$ satisfy the conditions of @lem:ury-family, so the function $f$ of the lemma is continuous. On $A \subseteq U_0$ we have $f \le 0$, so $f = 0$. A point of $B$ is not in $U_1$, so $f \ge 1$ there, and $f = 1$.
:::

::: lean thm:ury-urysohn
:::

The proof makes a choice at each step, countably many choices in all. @fig:ury-dyadic shows the sets after the first step and after the third, for two discs of the plane.

::: figure fig:ury-dyadic {fig=g1-ury-dyadic width=0.95}
The open sets $U_r$ of the proof for two discs $A$ and $B$. (a) After the first step: $U_0$ round $A$, $U_{1/2}$ the half plane on the left, and $U_1 = X \setminus B$. (b) After the third step: the nine sets for the denominator $8$, with the sets of the last step dashed. Each curve bounds a set that contains the closure of the set inside it. For the picture the sets are level sets of the metric function of @sec:ury-metric.
:::

A function given by the Urysohn lemma is a *Urysohn function* for $A$ and $B$. It is far from unique. When $X$ is a metric space, the function of @prop:mcont-urysohn is one, and @fig:ury-surface shows its graph over the plane. We cannot always ask for $f^{-1}(0) = A$ exactly: if it holds, then $A$ is the intersection of the open sets $f^{-1}([0, 1/n))$, and a closed set need not be a countable intersection of open sets.

::: figure fig:ury-surface {fig=g1-ury-surface width=0.9}
The graph of the Urysohn function $d(x, A)/(d(x, A) + d(x, B))$ for the two discs of @fig:ury-dyadic, as a surface over the plane. It is flat at height $0$ over $A$ and at height $1$ over $B$. The three curves on it lie over the edges of $U_{1/4}$, $U_{1/2}$ and $U_{3/4}$ of @fig:ury-dyadic.
:::

The lemma has a converse, so the existence of Urysohn functions is another form of normality.

::: proposition prop:ury-converse (Functions give normality)
Let $X$ be a $T_1$ space in which any two disjoint closed sets $A$ and $B$ have a continuous $f \colon X \to [0, 1]$ with $f = 0$ on $A$ and $f = 1$ on $B$. Then $X$ is normal.
:::

::: lean prop:ury-converse
:::

The proof is short, and @exr:ury-converse-proof asks for it.

## The construction on a grid

The proof can be run on a computer if the space is a grid of pixels. Two pixels are neighbours when they differ by at most $1$ in each coordinate. The closure of a set adds the neighbours of its pixels, and $P$ is well inside $Q$ when the closure of $P$ lies in $Q$. This is the grid form of $\overline{U_r} \subseteq U_s$. For the step of normality, the program takes the pixels nearer to $P$ than to the complement of $Q$, which is the set $\{ g < \tfrac12 \}$ of @cor:mcont-closed-sets on a grid.

::: algorithm alg:ury-dyadic (The dyadic construction on a grid)
1. given sets $A$ and $B$ of pixels and a depth $n$
2. $U_0 \gets$ the closure of $A$; $U_{2^n} \gets$ the complement of $B$
3. for $k = 1$ to $n$, with $s = 2^{n-k}$
4. | for each odd multiple $i$ of $s$ below $2^n$
5. | | $U_i \gets$ the pixels nearer to $U_{i-s}$ than to the complement of $U_{i+s}$
6. | | if $U_{i-s}$ is not well inside $U_i$, or $U_i$ is not well inside $U_{i+s}$: fail
7. return $f(x) = i/2^n$ for the least $i$ with $x \in U_i$, or $f(x) = 1$ if there is none
:::

Here $U_i$ stands for the set of the dyadic rational $i/2^n$. The loop of the Go package is:

```go file=examples/G1/urysohn/urysohn.go region=dyadic
for k := 1; k <= n; k++ {
    step := m >> k // the new sets have odd multiples of step
    for i := step; i < m; i += 2 * step {
        u[i], ok = g.Between(u[i-step], u[i+step])
        if !ok {
            return nil, nil, fmt.Errorf("depth %d is too fine for the grid", k)
        }
    }
}
```

The output has a grid form of continuity. If $x \in U_i$ and $y$ is a neighbour of $x$, then $y \in \overline{U_i} \subseteq U_{i+1}$. So two neighbours differ by at most one step $1/2^n$, and the tests of the package check this. @fig:ury-opening shows the result at depth $3$. On this grid the construction works up to depth $4$ and fails at depth $5$, when the gap between two sets becomes too narrow for a set between them. In a normal space this never happens, since normality gives room for a new set at every step.

::: check chk:ury-lemma
1. In the proof, which sets are chosen at the second step, for $D_2$?
2. Let $X = [0, 3]$, $A = [0, 1]$ and $B = [2, 3]$. Give open sets $U_r$, $r \in D$, that satisfy the conditions of the proof, and the function they define.
3. On a finite grid, why must @alg:ury-dyadic fail when $n$ is large?
:::
