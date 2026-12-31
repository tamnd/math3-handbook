---
title: Scaling points
---

A [[primal-dual-interior-point-method|primal-dual method]] moves $x$ and $s$ at the same time. It needs a metric that treats them alike. On the central path, $s = - \varphi'(x)/t$, and $-\varphi'$ is the gradient of a barrier, not a linear map. A good metric is a single positive definite map that carries $x$ to $s$. For the three main cones such a map exists, and it is the Hessian of the barrier at one point.

The conjugate barrier is $\varphi_*(s) = \sup \{ - \langle s, x \rangle - \varphi(x) : x \in \operatorname{int} K \}$ on $\operatorname{int} K^*$ (@thm:scbr-conjugate). For $\varphi(X) = - \log \det X$ on $\mathbb{S}^n_+$ the supremum is at $X = S^{-1}$, so $\varphi_*(S) = - \log \det S - n$.

::: definition def:pfol-self-scaled (Self-scaled barrier) {lean="none: self-concordant barriers are not in Mathlib"}
A $\nu$-log-homogeneous self-concordant barrier $\varphi$ for a proper cone $K$ is a **self-scaled barrier** if, for every $w \in \operatorname{int} K$, the map $\varphi''(w)$ sends $\operatorname{int} K$ into $\operatorname{int} K^*$, and
$$ \varphi_*(\varphi''(w) x) = \varphi(x) - 2 \varphi(w) - \nu \qquad \text{for all } x \in \operatorname{int} K . $$
:::

This is the form in the survey of Nemirovski and Todd [@nemirovskitodd2008], who attribute the notion to Nesterov and refer to the papers of Nesterov and Todd for details [@nesterovtodd1997; @nesterovtodd1998]. For $\varphi(X) = - \log \det X$ the Hessian is $\varphi''(W)[X] = W^{-1} X W^{-1}$, which maps positive definite matrices to positive definite matrices, and
$$ \varphi_*(W^{-1} X W^{-1}) = - \log \det X + 2 \log \det W - n = \varphi(X) - 2 \varphi(W) - n . $$
So $- \log \det$ is self-scaled with $\nu = n$, and so is $- \sum_i \log x_i$ on $\mathbb{R}^n_+$, its restriction to diagonal matrices. The barrier $- \log(x_0^2 - \lvert \bar x \rvert^2)$ of the Lorentz cone is self-scaled too [@nemirovskitodd2008]. These three cones are [[symmetric-cone|symmetric cones]] (@def:cprg-symmetric-cone), and @thm:cprg-classification lists all symmetric cones.

::: theorem thm:pfol-scaling-point (Scaling points) {lean="none: the scaling point of two matrices is not in Mathlib"}
For positive definite $X$ and $S$ in $\mathbb{S}^n$ there is a unique positive definite $W$ with $W S W = X$, that is, $\varphi''(W)[X] = S$ for $\varphi = - \log \det$. It is
$$ W = S^{-1/2} \big( S^{1/2} X S^{1/2} \big)^{1/2} S^{-1/2} = X^{1/2} \big( X^{1/2} S X^{1/2} \big)^{-1/2} X^{1/2} . $$ {#eq:pfol-scaling-point}
For diagonal $X$ and $S$ this is $w_i = \sqrt{x_i / s_i}$.
:::

::: proof
For positive definite $W$ put $P = S^{1/2} W S^{1/2}$, which is positive definite. Then $W S W = X$ holds if and only if $P^2 = S^{1/2} X S^{1/2}$. A positive definite matrix has a unique positive definite square root (@thm:spec-square-root). So $P = (S^{1/2} X S^{1/2})^{1/2}$, and $W = S^{-1/2} P S^{-1/2}$ is the unique solution. The second formula is also positive definite, and with $R = X^{1/2} S X^{1/2}$ it gives $W S W = X^{1/2} R^{-1/2} R R^{-1/2} X^{1/2} = X$. By uniqueness the two formulas agree.
:::

For every self-scaled barrier a unique $w \in \operatorname{int} K$ with $\varphi''(w) x = s$ exists for all $x \in \operatorname{int} K$ and $s \in \operatorname{int} K^*$ [@nemirovskitodd2008, Theorem 3.2]. We call $w$ the scaling point of $x$ and $s$.

::: example ex:pfol-scaling (A scaling point)
Take $X = \left( \begin{smallmatrix} 6 & 4 \\ 4 & 3 \end{smallmatrix} \right)$ and $S = \operatorname{Diag}(1, 2)$. Then $W = \left( \begin{smallmatrix} 2 & 1 \\ 1 & 1 \end{smallmatrix} \right)$, since $W S = \left( \begin{smallmatrix} 2 & 2 \\ 1 & 2 \end{smallmatrix} \right)$ and $W S W = X$. The matrix $X S$ has trace $12$ and determinant $4$, so its eigenvalues are $6 \pm 4 \sqrt2$. The scaled matrix $V = W^{-1/2} X W^{-1/2} = W^{1/2} S W^{1/2}$ has $V^2$ similar to $X S$, so its eigenvalues are $2 \pm \sqrt2$, and $\mu = \operatorname{tr}(X S)/2 = 6$.
:::

## The Nesterov-Todd direction

Take a semidefinite program in the form (P) of @sec:pfol-primal-dual: minimize $\langle C, X \rangle$ subject to $\langle A_i, X \rangle = b_i$ and $X \succeq 0$, with dual slack $S = C - \sum_i y_i A_i$. Let $X$ and $S$ be strictly feasible, with $\mu = \langle X, S \rangle / n$, and let $W$ be their scaling point. For $0 < \sigma < 1$, the **Nesterov-Todd direction** $(\Delta X, \Delta y, \Delta S)$ solves
$$ \langle A_i, \Delta X \rangle = 0 , \qquad \Delta S = - \sum_i \Delta y_i A_i , \qquad \Delta X + W \Delta S W = \sigma \mu S^{-1} - X . $$ {#eq:pfol-nt}
On the path $X = S^{-1}/t$ and $W = X^{1/2} S^{-1/2}$, and the last equation is a linearization of $X S = \sigma \mu I$ in which $W$ replaces both $X$ and $S^{-1}$. Substitute $\Delta S$ in the last equation and apply each $A_i$: the matrix $(\langle A_i, W A_j W \rangle)_{i, j}$ gives $\Delta y$. It is positive definite when the $A_i$ are linearly independent. We measure the distance to the path by the proximity $\lVert X^{1/2} S X^{1/2} - \mu I \rVert_F / \mu$, which is $0$ exactly on the path.

::: lemma lem:pfol-real-eigenvalues (Matrices with real eigenvalues) {lean="none: this bound for real eigenvalues is not formalized"}
Let $M$ be a real $n \times n$ matrix with real eigenvalues $\lambda_1, \dots, \lambda_n$, let $H(M) = (M + M^{\mathsf{T}})/2$, and let $\mu \in \mathbb{R}$. Then $\sum_i (\lambda_i - \mu)^2 \le \lVert H(M) - \mu I \rVert_F^2$, and $\lambda_i \ge \lambda_{\min}(H(M))$ for each $i$.
:::

::: proof
A real eigenvalue has a real unit eigenvector $q_1$. In an orthonormal basis that starts with $q_1$, the matrix $M$ has first column $\lambda_1 e_1$, and the lower right block has the other eigenvalues. Induction gives an orthogonal $Q$ with $M = Q T Q^{\mathsf{T}}$, where $T$ is upper triangular with diagonal $\lambda_1, \dots, \lambda_n$. Then $H(M) - \mu I = Q (H(T) - \mu I) Q^{\mathsf{T}}$, whose squared Frobenius norm is at least the sum of the squared diagonal entries $(\lambda_i - \mu)^2$. Also $\lambda_i = e_i^{\mathsf{T}} H(T) e_i \ge \lambda_{\min}(H(T)) = \lambda_{\min}(H(M))$.
:::

::: theorem thm:pfol-nesterov-todd (Short steps along the Nesterov-Todd direction) {lean="none: the Nesterov-Todd direction is not in Mathlib"}
Let $X$ and $S$ be strictly feasible with proximity at most $\beta = 1/4$, and let $\sigma = 1 - 1/(4 \sqrt{n})$. Then $X^+ = X + \Delta X$ and $S^+ = S + \Delta S$ are positive definite, $\mu^+ = \sigma \mu$, and the proximity of $(X^+, S^+)$ is at most $1/4$. So $k \ge 4 \sqrt{n} \log(n \mu_0 / \varepsilon)$ steps give a duality gap $n \mu_k \le \varepsilon$.
:::

::: proof
Scale by $W$. Put $V = W^{-1/2} X W^{-1/2} = W^{1/2} S W^{1/2}$, $\Delta \tilde X = W^{-1/2} \Delta X W^{-1/2}$ and $\Delta \tilde S = W^{1/2} \Delta S W^{1/2}$. Multiply the last equation of @eq:pfol-nt by $W^{-1/2}$ on both sides. Since $W^{-1/2} S^{-1} W^{-1/2} = V^{-1}$, it becomes
$$ \Delta \tilde X + \Delta \tilde S = D , \qquad D = \sigma \mu V^{-1} - V . $$
Also $\langle \Delta \tilde X, \Delta \tilde S \rangle = \langle \Delta X, \Delta S \rangle = 0$, since $\Delta X$ lies in the kernel of $A$ and $\Delta S$ in the range of $A^*$.

The matrices $X^{1/2} S X^{1/2}$, $X S$ and $V^2$ are similar. So the eigenvalues $\lambda_i$ of $V^2$ satisfy $\sum_i \lambda_i = n \mu$ and $\sum_i (\lambda_i - \mu)^2 \le \beta^2 \mu^2$, hence $\lambda_i \ge (1 - \beta) \mu$. With $1 - \sigma = \delta/\sqrt{n}$ and $\delta = 1/4$,
$$ \lVert D \rVert_F^2 = \sum_i \frac{(\sigma \mu - \lambda_i)^2}{\lambda_i} \le \frac{\sum_i (\lambda_i - \mu)^2 + n (1 - \sigma)^2 \mu^2}{(1 - \beta) \mu} \le \frac{(\beta^2 + \delta^2) \mu}{1 - \beta} = \frac{\mu}{6} , $$
where the cross term vanishes since $\sum_i (\lambda_i - \mu) = 0$. By orthogonality $\lVert \Delta \tilde X \rVert_F^2 + \lVert \Delta \tilde S \rVert_F^2 = \lVert D \rVert_F^2$, so $\lVert \Delta \tilde X \Delta \tilde S \rVert_F \le \lVert \Delta \tilde X \rVert_F \lVert \Delta \tilde S \rVert_F \le \mu/12$.

For $0 \le \alpha \le 1$ put $M(\alpha) = (V + \alpha \Delta \tilde X)(V + \alpha \Delta \tilde S)$. Since $H(\Delta \tilde X V) = H(V \Delta \tilde X)$ and $H(V D) = \sigma \mu I - V^2$,
$$ H(M(\alpha)) = (1 - \alpha) V^2 + \alpha \sigma \mu I + \alpha^2 H(\Delta \tilde X \Delta \tilde S) , $$
so $\lambda_{\min}(H(M(\alpha))) \ge \min(1 - \beta, \sigma) \mu - \mu/12 \ge 3\mu/4 - \mu/12 > 0$. While both factors of $M(\alpha)$ are positive definite, $M(\alpha)$ is similar to a symmetric matrix, so its eigenvalues are real and, by @lem:pfol-real-eigenvalues, at least $2\mu/3$. If a factor became singular at a first $\alpha^*$, then $\det M(\alpha^*) = 0$, but the eigenvalues of $M(\alpha^*)$ are limits of eigenvalues that are at least $2\mu/3$. So both factors stay positive definite up to $\alpha = 1$, and so do $X^+ = W^{1/2} (V + \Delta \tilde X) W^{1/2}$ and $S^+ = W^{-1/2} (V + \Delta \tilde S) W^{-1/2}$.

The matrix $X^+ S^+$ is similar to $M = M(1)$. Since $\operatorname{tr}(\Delta \tilde X \Delta \tilde S) = 0$, we get $n \mu^+ = \operatorname{tr} M = \operatorname{tr} H(M) = n \sigma \mu$. By @lem:pfol-real-eigenvalues the proximity of $(X^+, S^+)$ times $\mu^+$ is at most $\lVert H(M) - \sigma \mu I \rVert_F \le \lVert \Delta \tilde X \Delta \tilde S \rVert_F \le \mu/12$. Since $\sigma \ge 3/4$, this is less than $\sigma \mu / 4$. For the count, $\log(1/\sigma) \ge 1 - \sigma = 1/(4 \sqrt{n})$, so $\sigma^k n \mu_0 \le \varepsilon$ when $k \ge 4 \sqrt{n} \log(n \mu_0 / \varepsilon)$.
:::

For the correlation matrices the constraints are $x_{ii} = 1$, so $A_i = e_i e_i^{\mathsf{T}}$ and $\Delta S = - \operatorname{Diag}(\Delta y)$. The diagonal of $\Delta X = R + W \operatorname{Diag}(\Delta y) W$ must vanish, where $R = \sigma \mu S^{-1} - X$. So $\Delta y$ solves a system with the matrix of entries $w_{ij}^2$.

```go file=examples/C17/pathfollowing/primaldual.go region=nt-step
w := ScalingPoint(p.X, p.S)
sinv := Apply(p.S, func(v float64) float64 { return 1 / v })
mu := p.Mu()
r := Zeros(n) // R = sigma mu S^{-1} - X
for i := range r {
    for j := range r {
        r[i][j] = sigma*mu*sinv[i][j] - p.X[i][j]
    }
}
h, rhs := Zeros(n), make(Vec, n) // (W o W) dy = -diag R
for i := range h {
    rhs[i] = -r[i][i]
    for j := range h {
        h[i][j] = w[i][j] * w[i][j]
    }
}
dy, err := Solve(h, rhs)
if err != nil {
    return PD{}, err
}
```

On the program of @ex:pfol-sdp-path the method starts with proximity exactly $1/4$ and $\mu = 5.65685$. After $40$ steps $\mu = 0.00236$, which is $\sigma^{40} \mu_0$ with $\sigma = 1 - 1/(4\sqrt2)$, and $x_{12} = 0.99882$. On the program of @fig:pfol-elliptope, $120$ steps give $\mu = 1.04 \cdot 10^{-7}$ and the entries $(-0.25, -0.25, -0.875)$ to the digits shown.

::: check chk:pfol-scaling
(a) Find the scaling point of $x = (1, 4)$ and $s = (4, 1)$ in $\mathbb{R}^2_+$. (b) Check that $W$ of @ex:pfol-scaling is positive definite. (c) In the proof of @thm:pfol-nesterov-todd, which step uses $\langle \Delta X, \Delta S \rangle = 0$ twice?
:::
