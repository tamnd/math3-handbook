---
title: Computing
---

## The norm of a transform

Let $f$ be a step function on the line with the break points $x_0 < \dots < x_m$ and the jump $s_j$ at $x_j$. As in @eq:hhs-antiderivative, with $L(t) = t \log |t|$,
$$ Hf(x) = \frac1\pi \sum_{j=0}^m s_j \log |x - x_j| = F'(x) , \qquad F(x) = \frac1\pi \sum_{j=0}^m s_j \, L(x - x_j) . $$ {#eq:hhs-step-transform}
If $\int f = 0$, then $F(x) \to 0$ for $x \to \pm\infty$. So we need only the points where $Hf$ changes its sign.

::: algorithm alg:hhs-hilbert-l1 (The norm of $Hf$ in $L^1$)
Input: the break points $x_j$ and the jumps $s_j$ of a step function $f$ with $\int f = 0$, and a number $K$.

1. Compute the sign of $Hf$ at $K$ points in each interval $(x_{j-1}, x_j)$, and at $K$ points on each side of $[x_0, x_m]$ with growing distances.
2. If the signs at two neighboring points differ, find a zero $z$ of $Hf$ between them by bisection.
3. Let $z_1 < \dots < z_r$ be these zeros. The result is $|F(z_1)| + \sum_{i=2}^r |F(z_i) - F(z_{i-1})| + |F(z_r)|$.
:::

```go file=examples/N13/hardy/hardy.go region=hilbert-l1
sum, before := 0.0, 0.0
for _, z := range f.Zeros(cells) {
    value := f.Primitive(z)
    sum += math.Abs(value - before)
    before = value
}
return sum + math.Abs(before)
```

The first and the last term are the exact integrals over the two tails. The result is wrong if two sign changes lie between neighboring points, so we compare the results for $K$ and $2K$. For $f_N$ the program gives the numbers of Section 8.1, and for $N \ge 100$ it is within $10^{-4}$ of $\frac4\pi (\log N + 1 + \log 2)$.

## Atoms of a table

For a table the proof of @lem:hhs-dyadic is a finite algorithm.

::: algorithm alg:hhs-atoms (Dyadic atoms of a table)
Input: the values of $f$ on $2^m$ equal cells of $Q = [0, 1)$, with the mean $0$.

1. Compute the means $f_R$ over all dyadic intervals $R$ as in @alg:hbm-seminorm. Let $2^K \ge \max |f|$ and $g_K = f$.
2. For $k = K - 1, K - 2, \dots$ find the maximal $R$ such that $|f_R| > 2^k$, or $|f_{R'}| > 2^k$ for one half $R'$ of $R$. Let $g_k = f_R$ on each such $R$, and $g_k = f$ elsewhere.
3. On each $R$ of step 2 the piece $(g_{k+1} - g_k) 1_R$ is $c$ times an atom, where $c$ is $|R|$ times the largest modulus of the piece.
4. Stop when $g_k = 0$.
:::

The algorithm stops at the latest when $2^k$ is smaller than all $|f_R| \ne 0$. In the tests with random tables the sum of the coefficients is less than $4$ times $\int_Q M_Q f \, dx$. The bound of @lem:hhs-dyadic is $12$.

::: example ex:hhs-table (One high cell)
Let $f = 2^m - 1$ on the first of $2^m$ cells and $f = -1$ on the others. Then $\lVert f \rVert_1 = 2 - 2^{1-m} < 2$ for all $m$. The program finds $m$ atoms, each with the coefficient $1$, on the intervals $[0, 2^{-i})$ with $0 \le i < m$. This is the sum @eq:hhs-telescoping on another scale.
:::

::: check chk:hhs-computing
1. Compute by hand the pieces of @alg:hhs-atoms for the table $3, -1, -1, -1$.
2. What happens in @alg:hhs-atoms if the mean of the table is not $0$?
3. How does $F$ in @eq:hhs-step-transform behave at infinity if $\int f \ne 0$?
:::
