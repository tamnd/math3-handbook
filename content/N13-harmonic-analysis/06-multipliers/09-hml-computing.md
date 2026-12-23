---
title: "Computing"
---

A computer can give a lower bound for a norm in $\mathcal{M}_p$: each function $f$ gives the quotient $\lVert T_m f \rVert_p / \lVert f \rVert_p$. The power method (@alg:hip-norm) finds functions with large quotients. We run it on a grid of the torus with $M^n$ points $x = \frac jM$, where the norm in $L^p$ is that of the mean over the grid. Let $D_p(y)$ be the function $u = c \, |y|^{p-2} y$ with $c > 0$ and $\lVert u \rVert_{p'} = 1$, for $y \ne 0$. It gives equality in Hölder's inequality.

::: algorithm alg:hml-lower-bound (Lower bound for a multiplier norm)
1. input: an even integer $p \ge 2$, numbers $m(k)$ that are $0$ unless $|k_i| \le N$ for all $i$, a grid size $M > pN$, a start $x$ on the grid with $Tx \ne 0$, and the count $s$ of the steps
2. let $T$ be the operator on the grid that multiplies the discrete Fourier transform of $x$ by $m(k)$, $-\frac M2 \le k_i < \frac M2$, and let $T^*$ be the same with $\overline{m(k)}$
3. repeat $s$ times: set $u = D_p(Tx)$ and then $x = D_{p'}(T^* u)$
4. let $D$ be the largest integer with $pD < M$, and let $P = \sum_k c_k e_k$ with the coefficients $c_k$ of the discrete transform of $x$ for $|k_i| \le D$
5. return $\lVert TP \rVert_p / \lVert P \rVert_p$, computed on the grid
:::

```go file=examples/N13/multipliers/multipliers.go region=lower
y := g.Apply(m, x)
for s := 0; s < steps; s++ {
    u := Dual(y, p)
    x = Dual(g.Apply(adj, u), q)
    y = g.Apply(m, x)
}
```

What does the number bound? The quotients in step 3 are lower bounds for the norm of $T$ on the grid, and by @prop:hip-power they never fall. But the norm on the grid is not the norm on the torus, and it can be larger. Steps 4 and 5 repair this.

::: proposition prop:hml-lower-bound (The result is a true lower bound) {lean="none: new; Mathlib has no multipliers on Lp"}
Let $p$ be an even integer, and let $P \ne 0$ be a trigonometric polynomial with frequencies $|k_i| \le D$, where $pD < M$ and $N \le D$. Then the means of $|P|^p$ and $|\tilde T_m P|^p$ over the grid are their integrals over $\mathbb{T}^n$. So the result of @alg:hml-lower-bound is at most the norm of $\tilde T_m$ on $L^p(\mathbb{T}^n)$. If the $m(k)$ are the values of a function $m \in \mathcal{M}_p(\mathbb{R}^n)$ that is continuous at the points of $\mathbb{Z}^n$, then it is at most $\lVert m \rVert_{\mathcal{M}_p(\mathbb{R}^n)}$.
:::

::: proof
Since $p$ is even, $|P|^p = (P \overline P)^{p/2}$ is a trigonometric polynomial, and its frequencies satisfy $|k_i| \le pD < M$. The mean of $e_k$ over the grid is $1$ if all $k_i$ are divisible by $M$, and $0$ else. In our range only $k = 0$ is divisible by $M$. So the mean of $|P|^p$ over the grid is its coefficient at $0$, which is its integral. The same holds for $\tilde T_m P$. The last claim is @thm:hml-transference.
:::

We take $n = 2$, $p = 4$, and the sums over the square $|k_i| \le N$ and over the disc $|k| \le N$. The table has the results after $20$ steps, with $M = 16N$ and $D = 4N - 1$.

| $N$ | last quotient, square | result, square | last quotient, disc | result, disc |
| --- | --- | --- | --- | --- |
| $2$ | $1.2301$ | $1.2009$ | $1.2025$ | $1.1971$ |
| $4$ | $1.3198$ | $1.3062$ | $1.3409$ | $1.3336$ |
| $8$ | $1.4041$ | $1.3889$ | $1.4883$ | $1.4790$ |

The last quotient of step 3 is a lower bound for the norm on the grid only. For the square all results are below $N_4^2 = \cot^2 \frac\pi8 = 5.8284$ by @cor:hml-square-sums. For the disc let $m$ be the indicator function of $|\xi|^2 < N^2 + \frac12$, which is continuous at the integers. By rule 4 the norm of this $m$ in $\mathcal{M}_4(\mathbb{R}^2)$ does not depend on $N$. So all results for the disc are lower bounds of one and the same number, the norm for the unit disc. @fig:hml-lower-bound shows that they still grow at $N = 32$. Up to rounding errors, the table shows only that this number is at least $1.479$. Fefferman proved that it is infinite [@fefferman1971], and Chapter 12 contains his proof.

::: figure fig:hml-lower-bound {fig=n13-hml-lower-bound width=0.7}
The results of @alg:hml-lower-bound for $p = 4$ in the plane, for the partial sums over the disc and over the square, against $N$ on a logarithmic scale. The values for the disc rise by about the same amount each time $N$ is doubled.
:::

::: pitfall
A lower bound that grows is not a proof that a norm is infinite. The method can also stop at a value far below the norm, since the quotient can have many local maxima. For upper bounds we need theorems.
:::

::: check chk:hml-computing
1. Why must $p$ be even in @prop:hml-lower-bound? Where is $pD < M$ used?
2. Let $p = 2$. Which number does the power method find, and for which starts does it fail?
3. How many operations does one step need in dimension $n$, with the fast Fourier transform?
:::
