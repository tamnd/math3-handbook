---
title: Lanczos in floating point
---

The three-term recurrence orthogonalizes each new vector against two vectors only, and the others are orthogonal to it in exact arithmetic. In floating point this fails. Lanczos knew it, and for twenty years the method was thought unreliable. Paige's thesis [@paige1971] showed that the loss of orthogonality follows a precise law, and that the method is still useful. Throughout this section $\varepsilon_{\mathrm{mach}} = 2^{-52}$ is the machine epsilon.

## The loss of orthogonality

@fig:arn-orthogonality runs plain Lanczos on $A = \operatorname{diag}(1, \dots, 100)$ from the vector of ones. The loss of orthogonality $\max_{i \le k} \lvert v_i^{\mathsf T} v_{k + 1} \rvert$ starts near $10^{-16}$, passes $10^{-8}$ at $k = 62$ and passes $10^{-2}$ at $k = 78$. With full reorthogonalization it stays below $10^{-15}$. The loss is not a slow drift of rounding errors. It starts when the largest Ritz value has converged, and it points along its Ritz vector.

::: figure fig:arn-orthogonality {fig=c3-arn-orthogonality width=0.85}
Plain Lanczos in floating point for $A = \operatorname{diag}(1, \dots, 100)$ from the vector of ones, $k = 10, \dots, 80$, on a log scale. The residual $\beta_k \lvert s_{k1} \rvert$ of the largest Ritz pair $(\theta_1, y_1)$ falls, and the component $\lvert y_1^{\mathsf T} v_{k + 1} \rvert$ of the next Lanczos vector along $y_1$ rises as its mirror image, with the loss of orthogonality $\max_{i \le k} \lvert v_i^{\mathsf T} v_{k + 1} \rvert$ close behind (dashed). The flat dashed line at the bottom is the loss with full reorthogonalization. The program checks that the product of the residual and the component stays between $10^{-16}$ and $6 \cdot 10^{-16}$, and that with full reorthogonalization the loss stays below $10^{-15}$.
:::

## Paige's theorem

Paige analysed the computed quantities. The constant $c$ below grows slowly with $n$ and $k$, and we ignore terms of order $\varepsilon_{\mathrm{mach}}^{2}$.

::: theorem thm:arn-paige (Paige)
Let the Lanczos process of @def:arn-lanczos run $k$ steps in floating point, and let $\alpha_j$, $\beta_j$, $v_j$ and $T_k$ be the computed numbers, vectors and matrix. Then

1. $A V_k = V_k T_k + \beta_k v_{k + 1} e_k^{\mathsf T} + F_k$ with $\lVert F_k \rVert \le c \, \varepsilon_{\mathrm{mach}} \lVert A \rVert$;
2. $\bigl\lvert \lVert v_j \rVert - 1 \bigr\rvert \le c \, \varepsilon_{\mathrm{mach}}$ and $\beta_j \lvert v_j^{\mathsf T} v_{j + 1} \rvert \le c \, \varepsilon_{\mathrm{mach}} \lVert A \rVert$ for each $j \le k$;
3. if $T_k s_i = \theta_i s_i$ with $\lVert s_i \rVert = 1$, $s_{ki} = e_k^{\mathsf T} s_i$ and $y_i = V_k s_i$, then
$$ \beta_k \, s_{ki} \; y_i^{\mathsf T} v_{k + 1} = -\gamma_{ii} , \qquad \lvert \gamma_{ii} \rvert \le c \, \varepsilon_{\mathrm{mach}} \lVert A \rVert . $$ {#eq:arn-paige}
:::

Parts 1 and 2 come from a rounding error analysis of each step, in the style of Chapter 2. Part 2 is local orthogonality: each vector is orthogonal to the one before it, to rounding. We prove the identity behind part 3 from parts 1 and 2.

::: proof
Write $T = T_k$, $V = V_k$, and $V^{\mathsf T} V = I + E + R + R^{\mathsf T}$, with $E$ diagonal and $R$ strictly upper triangular. By part 2, $\lvert e_{jj} \rvert \le 3 c \, \varepsilon_{\mathrm{mach}}$, and the entries $r_{j, j + 1} = v_j^{\mathsf T} v_{j + 1}$ satisfy $\beta_j \lvert r_{j, j + 1} \rvert \le c \, \varepsilon_{\mathrm{mach}} \lVert A \rVert$. Multiply part 1 on the left by $V^{\mathsf T}$. The matrix $V^{\mathsf T} A V$ is symmetric, so it equals its transpose, and
$$ T V^{\mathsf T} V - V^{\mathsf T} V T = \beta_k \bigl( V^{\mathsf T} v_{k + 1} e_k^{\mathsf T} - e_k v_{k + 1}^{\mathsf T} V \bigr) + V^{\mathsf T} F_k - F_k^{\mathsf T} V . $$
Let $X = T R - R T$. By @exr:arn-paige-identity, $X$ is upper triangular with the diagonal entries $x_{jj} = \beta_{j - 1} r_{j - 1, j} - \beta_j r_{j, j + 1}$, and $T R^{\mathsf T} - R^{\mathsf T} T = -X^{\mathsf T}$. So the left side is $X - X^{\mathsf T} + (T E - E T)$, and its strictly upper triangular part is that of $X + T E - E T$.

On the right side, $V^{\mathsf T} v_{k + 1} e_k^{\mathsf T}$ is zero outside column $k$, so it is upper triangular, and $e_k v_{k + 1}^{\mathsf T} V$ is lower triangular. Compare the strictly upper triangular parts of the two sides. They show that
$$ X = \beta_k V^{\mathsf T} v_{k + 1} e_k^{\mathsf T} + G , $$
where $G$ is upper triangular. Its part above the diagonal is that of $V^{\mathsf T} F_k - F_k^{\mathsf T} V - T E + E T$, and its diagonal holds the numbers $x_{jj}$ less $\beta_k v_k^{\mathsf T} v_{k + 1}$ at position $k$. Paige also showed that the entries of $T$ are at most a modest multiple of $\lVert A \rVert$. So by parts 1 and 2, every entry of $G$ is at most a multiple of $\varepsilon_{\mathrm{mach}} \lVert A \rVert$.

Now $T$ is symmetric and $T s_i = \theta_i s_i$, so
$$ s_i^{\mathsf T} X s_i = (T s_i)^{\mathsf T} R s_i - s_i^{\mathsf T} R (T s_i) = \theta_i s_i^{\mathsf T} R s_i - \theta_i s_i^{\mathsf T} R s_i = 0 . $$
Multiply the equation for $X$ by $s_i^{\mathsf T}$ on the left and by $s_i$ on the right. This gives $0 = \beta_k (y_i^{\mathsf T} v_{k + 1}) s_{ki} + s_i^{\mathsf T} G s_i$, which is @eq:arn-paige with $\gamma_{ii} = s_i^{\mathsf T} G s_i$.
:::

By @prop:arn-residual, $\beta_k \lvert s_{ki} \rvert$ is the residual of the Ritz pair $(\theta_i, y_i)$, up to rounding. So @eq:arn-paige says that the residual times the component of $v_{k + 1}$ along $y_i$ is of the order of $\varepsilon_{\mathrm{mach}} \lVert A \rVert$. While no Ritz pair has converged, all residuals are large and the new vector stays nearly orthogonal to every Ritz vector. As soon as a residual becomes small, the new vector gains a component along that Ritz vector. In @fig:arn-orthogonality the product stays between $10^{-16}$ and $6 \cdot 10^{-16}$ for every $k$, below $\varepsilon_{\mathrm{mach}} \lVert A \rVert = 2.2 \cdot 10^{-14}$. Loss of orthogonality goes with convergence.

## Ghost eigenvalues

When $v_{k + 1}$ has a large component along a converged Ritz vector $y_1 \approx u_1$, the process works as if it had a new start vector with a component along $u_1$, and it finds $\lambda_1$ again. A Ritz value that converges to an eigenvalue for which an earlier Ritz value has already converged is a **ghost eigenvalue**. In exact arithmetic it cannot occur, since the Ritz values of a symmetric tridiagonal matrix with positive $\beta_j$ are distinct.

@fig:arn-ghosts shows the ghosts for the diagonal matrix of Strakoš of order 30, with the entries
$$ \lambda_i = 0.1 + \frac{i - 1}{29} (100 - 0.1) \, 0.9^{30 - i} , \qquad i = 1, \dots, 30 . $$
Its eigenvalues are dense near 0.1 and far apart near 100: the four largest are 65.39, 75.44, 86.91 and 100. In exact arithmetic the process stops at $k = 30$ with $\beta_{30} = 0$. In floating point $\beta_{30}$ is not zero and the process goes on. At $k = 30$ two Ritz values lie within $10^{-8}$ of 100, at $k = 50$ three, at $k = 60$ four and at $k = 80$ five.

::: figure fig:arn-ghosts {fig=c3-arn-ghosts width=0.85}
The Ritz values above 60 of plain Lanczos in floating point for the diagonal matrix of Strakoš with $n = 30$ from the vector of ones, for $k = 1, \dots, 80$. The lines are the eigenvalues 65.39, 75.44, 86.91 and 100. Copies of each converged eigenvalue appear one after another. At $k = 80$ the four largest eigenvalues have 4, 4, 5 and 5 copies within $10^{-8}$, written at the right.
:::

The ghosts do not make the eigenvalues wrong. Paige [@paige1980] proved that a Ritz value with a small $\beta_k \lvert s_{ki} \rvert$ lies close to an eigenvalue of $A$, even after the loss of orthogonality. Greenbaum showed that the computed $T_k$ are the matrices of exact Lanczos for a larger matrix whose eigenvalues lie in small intervals around those of $A$ [@greenbaum1997]. But the ghosts waste steps, and they hide the multiplicity: we cannot tell a ghost from a true double eigenvalue from the Ritz values without more work.

## Reorthogonalization

There are three remedies. They differ in what they keep orthogonal and in what they cost.

- Full reorthogonalization orthogonalizes $w$ against all earlier vectors, as the Arnoldi process does. One pass of Gram-Schmidt may leave a loss of order $\varepsilon_{\mathrm{mach}}$ times a growth factor, and two passes are enough to reach rounding level. This keeps $\lVert V_k^{\mathsf T} V_k - I \rVert$ near $\varepsilon_{\mathrm{mach}}$, at the cost $2 n k^{2}$ flops and the storage of $V_k$ of @sec:arn-arnoldi.
- **Selective reorthogonalization**, due to Parlett and Scott [@parlettscott1979], orthogonalizes $w$ only against the Ritz vectors that have converged, those with $\beta_k \lvert s_{ki} \rvert \le \sqrt{\varepsilon_{\mathrm{mach}}} \lVert T_k \rVert$. By @eq:arn-paige these are the only directions in which the new vector can lose orthogonality. The Ritz vectors are formed only when they converge.
- Partial reorthogonalization, due to Simon [@simon1984], estimates the inner products $v_i^{\mathsf T} v_{k + 1}$ by a recurrence derived from part 1 of @thm:arn-paige. When an estimate passes $\sqrt{\varepsilon_{\mathrm{mach}}}$, it orthogonalizes against the earlier Lanczos vectors. Simon proved that this semi-orthogonality, a loss of at most $\sqrt{\varepsilon_{\mathrm{mach}}}$, is enough: $T_k$ is then the matrix of $A$ on $\mathcal{K}_k$ to rounding, and the Ritz values are as accurate as with full reorthogonalization.

The Go function `Lanczos` has the modes `None`, `Full` and `Selective`. The test `TestDiagHundred` runs 99 steps on $\operatorname{diag}(1, \dots, 100)$ from the vector of ones. With `None` the largest entry of $V^{\mathsf T} V - I$ exceeds 0.1, with `Full` it is below $10^{-13}$, and with `Selective` it is below $10^{-6}$ after a few orthogonalizations against Ritz vectors. @exr:arn-compute-laplacian compares the modes on the 5-point matrix.

::: check chk:arn-finite
1. After $k$ steps a Ritz pair has the residual $10^{-10}$, and $\lVert A \rVert = 8$. About how large can the component of $v_{k + 1}$ along its Ritz vector be, by @eq:arn-paige with $c = 1$?
2. Why can a ghost eigenvalue not occur in exact arithmetic?
3. Why does selective reorthogonalization need fewer vectors than full reorthogonalization?
:::
