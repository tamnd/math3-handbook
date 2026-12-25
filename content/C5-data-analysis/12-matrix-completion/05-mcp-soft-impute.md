---
title: Soft-impute
---

Data are noisy, and the digits are only close to low rank. So we do not ask $Z$ to agree with the samples. We trade the fit against the nuclear norm, as the lasso trades the fit against the 1-norm.

## The method

For $\lambda > 0$ let
$$ f(Z) = \tfrac12 \lVert P_\Omega(Y - Z) \rVert_F^2 + \lambda \lVert Z \rVert_* . $$ {#eq:mcp-objective}
It is convex, and it has a minimizer because $f(Z) \ge \lambda \lVert Z \rVert_*$ grows without bound. Write $f^*$ for its least value.

::: definition def:mcp-soft-impute (Soft-impute)
Let $Y \in \mathbb{R}^{m \times n}$, $\Omega$ a set of positions and $\lambda > 0$. **Soft-impute** starts from a matrix $Z_0$ and repeats
$$ Z_{k+1} = \mathcal{D}_\lambda \big( P_\Omega(Y) + P_{\Omega^\perp}(Z_k) \big) . $$
:::

::: lean def:mcp-soft-impute
:::

Each step fills the hidden entries with the current guess and thresholds the singular values of the full matrix. At $Z = 0$ the first step is $\mathcal{D}_\lambda(P_\Omega(Y))$, which is $0$ when $\lambda \ge \lambda_{\max} = \lVert P_\Omega(Y) \rVert_2$. So $0$ is a fixed point, and the minimizer, for all larger penalties.

::: theorem thm:mcp-soft-impute (Soft-impute decreases the objective) {lean="none: this library has the descent only under a hypothesis on thresholding that it does not prove yet"}
Let $(Z_k)$ be the iterates of soft-impute from any $Z_0$. Then:

1. $f(Z_{k+1}) \le f(Z_k) - \frac12 \lVert Z_{k+1} - Z_k \rVert_F^2$ for each $k$;
2. $\sum_{k \ge 0} \lVert Z_{k+1} - Z_k \rVert_F^2 \le 2 (f(Z_0) - f^*)$;
3. a fixed point of the step minimizes $f$, and so does each limit point of $(Z_k)$, which exist.
:::

::: proof
*Part 1.* Put $A_k = P_\Omega(Y) + P_{\Omega^\perp}(Z_k)$ and $Q_k(Z) = \frac12 \lVert A_k - Z \rVert_F^2 + \lambda \lVert Z \rVert_*$. The two parts of $A_k - Z$ live on $\Omega$ and off $\Omega$, so
$$ Q_k(Z) = f(Z) + \tfrac12 \lVert P_{\Omega^\perp}(Z_k - Z) \rVert_F^2 \ge f(Z) , \qquad Q_k(Z_k) = f(Z_k) . $$
By @thm:mcp-svt, $Z_{k+1}$ minimizes $Q_k$, and by @prop:prox-characterization $G = A_k - Z_{k+1} \in \lambda \partial \lVert Z_{k+1} \rVert_*$. So $\lambda \lVert Z \rVert_* \ge \lambda \lVert Z_{k+1} \rVert_* + \langle G, Z - Z_{k+1} \rangle$, while $\frac12 \lVert A_k - Z \rVert_F^2 = \frac12 \lVert G \rVert_F^2 - \langle G, Z - Z_{k+1} \rangle + \frac12 \lVert Z - Z_{k+1} \rVert_F^2$. Adding gives $Q_k(Z) \ge Q_k(Z_{k+1}) + \frac12 \lVert Z - Z_{k+1} \rVert_F^2$. At $Z = Z_k$,
$$ f(Z_k) = Q_k(Z_k) \ge Q_k(Z_{k+1}) + \tfrac12 \lVert Z_k - Z_{k+1} \rVert_F^2 \ge f(Z_{k+1}) + \tfrac12 \lVert Z_k - Z_{k+1} \rVert_F^2 . $$

*Part 2.* Add part 1 over $k = 0, \dots, K - 1$ and use $f(Z_K) \ge f^*$.

*Part 3.* $Z$ is a fixed point when $Z = \mathcal{D}_\lambda(P_\Omega(Y) + P_{\Omega^\perp}(Z))$. By @thm:mcp-svt and @prop:prox-characterization this holds if and only if $P_\Omega(Y - Z) \in \lambda \partial \lVert Z \rVert_*$. The gradient of the first term of $f$ is $-P_\Omega(Y - Z)$, so this says $0 \in \partial f(Z)$ by @prop:cvxf-subdifferential-rules, and $Z$ minimizes $f$ by @prop:cvxf-optimality-subgradient. By part 1, $\lambda \lVert Z_k \rVert_* \le f(Z_0)$, so the iterates are bounded and have limit points. Let $Z_{k_j} \to \bar Z$. The step $T$ is continuous, since $\mathcal{D}_\lambda$ is firmly nonexpansive by @thm:prox-firmly-nonexpansive. By part 2, $Z_{k_j + 1} - Z_{k_j} \to 0$, so $T(\bar Z) = \lim T(Z_{k_j}) = \lim Z_{k_j + 1} = \bar Z$, a fixed point.
:::

## A path of penalties

The best $\lambda$ is not known in advance. We solve for a decreasing sequence of penalties and start each run from the solution of the previous one. A solution at a large $\lambda$ has low rank, so the early runs are cheap.

::: algorithm alg:mcp-soft-impute (Soft-impute along a path)
Input: $Y$ and the mask of $\Omega$, penalties $\lambda_1 > \dots > \lambda_L$, a tolerance $\varepsilon$ and a step limit $K$.
1. $Z \leftarrow 0$
2. for $l = 1, \dots, L$: repeat $Z' \leftarrow \mathcal{D}_{\lambda_l}(P_\Omega(Y) + P_{\Omega^\perp}(Z))$, then $Z \leftarrow Z'$, until $\lVert Z' - Z \rVert_F^2 \le \varepsilon \lVert Z \rVert_F^2$ for the old $Z$ or $K$ steps
3. return the solutions $Z_{\lambda_1}, \dots, Z_{\lambda_L}$
:::

The function `SoftImpute` of the package `complete` runs step 2 for one penalty. Its loop reads:

```go file=examples/C5/complete/complete.go region=mcp-soft-impute
Zn, k, nuc := SVT(Fill(Y, M, Z), lam)
res.Objs = append(res.Objs, Objective(Y, M, Zn, lam, nuc))
d, z := 0.0, 0.0
for i, row := range Zn {
    for j, v := range row {
        d += (v - Z[i][j]) * (v - Z[i][j])
        z += Z[i][j] * Z[i][j]
    }
}
Z = Zn
res.Steps, res.Rank = it, k
if d <= tol*z {
    break
}
```

`Fill` forms $P_\Omega(Y) + P_{\Omega^\perp}(Z)$, and `Path` runs the penalties $\lambda_j = \lambda_{\max} \, 0.7^j$ for $j = 1, \dots, 14$ with $\varepsilon = 10^{-9}$ and $K = 2000$.

## The digits

We centre the digits of @sec:mcp-opening at $f = \frac12$ by the means of the observed entries of each column and complete $Y$, the centred matrix. Then $\lambda_{\max} = 308.75$. @fig:mcp-soft-impute runs soft-impute from $Z_0 = 0$ at $\lambda_7 = 25.43$. The first value is $f(Z_1) = 152889.3$, the least value is $f^* = 142162.45$, and the solution has rank 48. The objective falls at each step, as part 1 says, and the gap falls below $10^{-2}$ after 100 steps.

::: figure fig:mcp-soft-impute {fig=c5-mcp-soft-impute width=0.85}
The gap $f(Z_k) - f^*$ of soft-impute from $Z_0 = 0$ on the centred digits at $f = \frac12$ and $\lambda_7 = 25.43$, on a log scale.
:::

Along the path all 14 runs together take 257 steps, and the warm starts make most runs short. @fig:mcp-path shows the root mean square error in grey levels. At $\lambda_1 = 216.13$ the solution has rank 4 and the error 4.014 on the hidden entries, against 4.332 for the column means. At $\lambda_3 = 105.90$ it has rank 16 and the error 3.412. At $\lambda_{14} = 2.09$ it has rank 57, the error 3.171 on the hidden entries and 0.066 on the observed ones. The small penalties fit the samples almost exactly but gain little on the hidden entries, because the digits are not of low rank.

::: figure fig:mcp-path {fig=c5-mcp-path width=0.85}
The root mean square error of soft-impute on the hidden and on the observed entries of the digits at $f = \frac12$ along the path, against $\lambda$ on a log scale. The dashed line is the column means.
:::

A simulated matrix behaves differently. Let $M = A B^{\mathsf T}$ of size $200 \times 200$ and rank 5, with $A$ and $B$ of standard normal entries drawn with the seed 5, and observe it with the mask of seed 6 at $q = 0.4$. This keeps 16015 entries, eight times the $5 \cdot 395 = 1975$ degrees of freedom. Along the path $\lambda_{\max} 0.7^j$, with $\varepsilon = 10^{-12}$, the relative error of the whole matrix is $1.0 \times 10^{-2}$ at $j = 14$ and $3.7 \times 10^{-5}$ at $j = 30$. As $\lambda \to 0$ the solutions approach a solution of @eq:mcp-nuclear-min, and the small error says that here this solution is $M$.

::: check chk:mcp-soft-impute
1. Show that $Z = 0$ is a fixed point of soft-impute when $\lambda \ge \lVert P_\Omega(Y) \rVert_2$.
2. Why does part 2 of @thm:mcp-soft-impute imply that $\lVert Z_{k+1} - Z_k \rVert_F \to 0$?
3. Why does the error on the observed entries go to 0 as $\lambda \to 0$ while the error on the hidden entries does not?
:::
