---
title: Computing
---

## Densities of step functions

The sum @eq:glim-step-density has $k^{v(H)}$ terms. We can do better if we sum over one vertex after the other and store partial sums. Let $H$ have the vertices $1, \dots, h$. For each $v$ let $S_v$ be the set of the vertices $u < v$ that have a neighbor in $\{v, v+1, \dots, h\}$. If the blocks of $1, \dots, v-1$ are fixed, then the sum over the blocks of $v, \dots, h$ depends only on the blocks of the vertices in $S_v$.

::: algorithm alg:glim-density (Homomorphism density of a step function)
Input: a graph $H$ with the vertices $1, \dots, h$, and a step function with the lengths $\alpha_1, \dots, \alpha_k$ and the values $w_{ij}$. Compute $\Sigma(1)$, where $\Sigma(v)$ is defined for given blocks $\theta(1), \dots, \theta(v - 1)$:

1. If $v = h + 1$, then $\Sigma(v) = 1$.
2. If $\Sigma(v)$ is stored for the present blocks of the vertices in $S_v$, take the stored value.
3. Otherwise let $\Sigma(v)$ be the sum of $\alpha_i \prod_u w_{\theta(u) i} \cdot \Sigma(v + 1)$ over all $i$, where $u$ runs over the neighbors $u < v$ of $v$, and $\Sigma(v+1)$ is computed with $\theta(v) = i$. Leave out the terms in which the product is 0. Store the result.

The result is $t(H, W) = \Sigma(1)$.
:::

By induction from $v = h + 1$ down to $1$, the number $\Sigma(v)$ is the sum over all $\theta(v), \dots, \theta(h)$ of the product of the factors that contain one of these blocks. So the algorithm is correct. If all sets $S_v$ have at most $s$ elements, there are at most $k^s$ stored values for each $v$, and the time is at most a constant that depends on $H$ times $k^{s+1}$. For a cycle in its natural order $s = 2$, so a cycle in a graph with $k$ vertices needs about $k^3$ steps, for each length. This is the function `Density`:

```go file=examples/D7/limits/limits.go region=density
var sum func(v int) float64
sum = func(v int) float64 { // the sum over the blocks of v, v+1, ..., for given blocks of 0, ..., v-1
    if v == len(h.N) {
        return 1
    }
    key := 0
    for _, u := range act[v] {
        key = key*k + at[u]
    }
    if s := memo[v][key]; !math.IsNaN(s) {
        return s
    }
    s := 0.0
    for i := range k {
        p := w.Len[i]
        for _, u := range h.N[v] {
            p *= w.V[at[u]][i]
        }
        if p != 0 {
            at[v] = i
            s += p * sum(v+1)
        }
    }
    memo[v][key] = s
    return s
}
```

Here `h.N[v]` lists the neighbors of $v$ that come before $v$, `act[v]` is $S_v$, and `at[u]` is $\theta(u)$. The tests compare the result with a count of all maps in blow-ups of small graphs, and check the bound @eq:glim-sidorenko for random step functions.

## Samples and the cut norm

By @eq:glim-cut-steps the cut norm of a step function with $k$ blocks is a maximum over $4^k$ pairs of sets. For fixed $J$ the best $I$ is easy to find: take all rows with a positive sum over $J$, or all rows with a negative sum. So $2^k$ steps are enough, and `CutNorm` does this for small $k$. For large $k$ we use a *local search*. `CutSearch` starts with a random set $J$, takes the best $I$ for $J$, then the best $J$ for $I$, and so on, until the sum no longer grows. It does this for both signs and for several random starts, and keeps the largest value. Each value belongs to a pair of sets, so the result is a lower bound for the cut norm. It is not a proof that the cut norm is small.

We take samples $G$ from $W(x, y) = xy$ with the points $x_1, \dots, x_n$ and compare $W_G$ with the step function $M$ of the values $x_i x_j$, with 0 on the diagonal, as in the proof of @thm:glim-sampling. The table is the output of a test with the seed 1.

| $n$ | $t(K_2, G)$ | $t(K_3, G)$ | $t(C_4, G)$ | search for $\lVert W_G - M \rVert_\square$ | $\lVert W_G - M \rVert_1$ |
| --- | --- | --- | --- | --- | --- |
| 20 | 0.3550 | 0.0570 | 0.0311 | 0.0600 | 0.3797 |
| 80 | 0.2425 | 0.0300 | 0.0109 | 0.0264 | 0.2800 |
| 320 | 0.2433 | 0.0343 | 0.0115 | 0.0123 | 0.2737 |
| limit | 0.2500 | 0.0370 | 0.0123 | 0 | 0.2778 |

The densities go to $\frac{1}{4}$, $\frac{1}{27}$ and $\frac{1}{81}$. The value of the search falls by about one half when $n$ grows by the factor 4. The $L^1$ norm does not fall. Its limit is $\int 2 W (1 - W) = 2 \left( \frac{1}{4} - \frac{1}{9} \right) = \frac{5}{18}$, because an entry with the probability $w$ has the mean distance $2 w (1 - w)$ from $w$.

::: check chk:glim-computing
1. Number the vertices of the 6-cycle $1, 2, \dots, 6$ in their order on the cycle, or let the vertices of one side come first. How large are the sets $S_v$ in the two cases?
2. Let $U$ be the step function with two blocks of length $\frac{1}{2}$ and the values $u_{11} = u_{22} = 1$ and $u_{12} = u_{21} = -1$. What does the local search find if it starts with $J = \{1, 2\}$? What does it find for $J = \{1\}$?
3. What is the expected value of $t(K_2, \mathbb{G}(20, W))$ for $W(x, y) = xy$?
:::
