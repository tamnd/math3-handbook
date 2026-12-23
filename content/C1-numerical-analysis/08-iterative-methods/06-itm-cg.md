---
title: Conjugate gradients
---

In $n$ dimensions conjugate gradients need at most $n$ steps in exact arithmetic, and Hestenes and Stiefel presented the method in 1952 as a direct method [@hestenes1952]. For large sparse systems what matters is that the error is often small long before step $n$.

## The method

Volume A2 introduced the [[conjugate-gradient|conjugate gradient method]] (@eq:nla-cg). It starts from $x_0 = 0$, $r_0 = p_0 = b$, and moves along directions $p_k$ that are A-orthogonal: $p_j^{\mathsf T} A p_k = 0$ for $j \ne k$. Each step is a line search @eq:itm-line-search along $p_k$, and the new direction is the new residual plus a multiple of the old direction. In Go, for an operator $A$ given as a function:

```go file=examples/C1/iterative/iterative.go region=cg
for k := 1; k <= maxSteps && res[k-1] > tol; k++ {
    A(p, ap)
    alpha := rr / dot(p, ap)
    for i := range x {
        x[i] += alpha * p[i]
        r[i] -= alpha * ap[i]
    }
    rrNew := dot(r, r)
    beta := rrNew / rr
    for i := range p {
        p[i] = r[i] + beta*p[i] // the next direction, A-orthogonal to the earlier ones
    }
    rr = rrNew
    res = append(res, math.Sqrt(rr)/nb)
}
```

A step costs one product with $A$, two inner products and three updates of the form $y \leftarrow y + \alpha x$. For the model problem this is about $6n + 4n + 6n = 16n$ flops, twice the cost of an SOR step, and the method stores four vectors.

The main fact from Volume A2 is @thm:nla-cg-optimal: $x_k$ is the point of the [[krylov-subspace|Krylov subspace]] $\mathcal{K}_k(A, b) = \operatorname{span}\{b, Ab, \dots, A^{k - 1} b\}$ with the smallest A-norm error. A point of $\mathcal{K}_k$ is $q(A) b$ for a polynomial $q$ of degree less than $k$, and its error is
$$ x^{*} - q(A) b = x^{*} - q(A) A x^{*} = p(A) x^{*} , \qquad p(t) = 1 - t q(t) . $$
The polynomials $p$ that arise in this way are exactly the polynomials of degree at most $k$ with $p(0) = 1$. Call this set $\mathcal{P}_k$.

::: proposition prop:itm-cg-polynomial (Conjugate gradients and polynomials) {lean="none: the proof needs the optimality of conjugate gradients in the Krylov space, and it is long"}
Let $A$ be symmetric positive definite with eigenvalues $\lambda_1, \dots, \lambda_n$, and $e_k = x^{*} - x_k$ the error of conjugate gradients, with $e_0 = x^{*}$. Then
$$ \lVert e_k \rVert_A = \min_{p \in \mathcal{P}_k} \lVert p(A) e_0 \rVert_A \le \Bigl( \min_{p \in \mathcal{P}_k} \max_{i} \lvert p(\lambda_i) \rvert \Bigr) \lVert e_0 \rVert_A . $$ {#eq:itm-cg-minmax}
:::

::: proof
The equality is @thm:nla-cg-optimal with the description of the errors above. For the inequality, write $e_0 = \sum_i c_i q_i$ in orthonormal eigenvectors. Then $p(A) e_0 = \sum_i c_i p(\lambda_i) q_i$, and
$$ \lVert p(A) e_0 \rVert_A^{2} = \sum_i \lambda_i c_i^{2} p(\lambda_i)^{2} \le \max_i p(\lambda_i)^{2} \sum_i \lambda_i c_i^{2} = \max_i p(\lambda_i)^{2} \, \lVert e_0 \rVert_A^{2} . $$
:::

So conjugate gradients are as good as the best polynomial with $p(0) = 1$ that is small on the eigenvalues. The first consequence is the finite end.

::: corollary cor:itm-cg-distinct (Few distinct eigenvalues) {lean="none: the proof needs the polynomial bound of conjugate gradients, which this library has not stated yet"}
If $A$ has only $d$ distinct eigenvalues $\mu_1, \dots, \mu_d$, then conjugate gradients give $x_d = x^{*}$ in exact arithmetic.
:::

::: proof
The polynomial $p(t) = \prod_{j = 1}^{d} (1 - t/\mu_j)$ has degree $d$, $p(0) = 1$ and $p(\mu_j) = 0$ for all $j$. By @eq:itm-cg-minmax, $\lVert e_d \rVert_A = 0$.
:::

Example: the identity plus a matrix of rank $r$, $A = I + B$ with $B$ symmetric positive semidefinite of rank $r$, has at most $r + 1$ distinct eigenvalues. Conjugate gradients solve such a system in at most $r + 1$ steps, whatever $n$ is.

Non-example: conjugate gradients are not a method for symmetric matrices that are not positive definite. For $A = \operatorname{diag}(1, -1)$ and $b = (1, 1)$, the first step needs $p_0^{\mathsf T} A p_0 = 1 - 1 = 0$ in the denominator, and the method breaks down. For such systems one uses methods like MINRES, which minimize the residual instead [@saad2003].

## The Chebyshev bound

If we know only the smallest and largest eigenvalues, the best choice in @eq:itm-cg-minmax is a shifted Chebyshev polynomial, the polynomial of Chapter 4 that is smallest on an interval.

::: theorem thm:itm-cg-chebyshev (Conjugate gradient error bound) {lean="none: the proof needs the polynomial bound of conjugate gradients and the size of the Chebyshev polynomials outside the interval, and it is long"}
Let $A$ be symmetric positive definite with the condition number $\kappa = \lambda_n/\lambda_1 > 1$. Then
$$ \lVert e_k \rVert_A \le 2 \left( \frac{\sqrt{\kappa} - 1}{\sqrt{\kappa} + 1} \right)^{k} \lVert e_0 \rVert_A . $$ {#eq:itm-cg-bound}
:::

::: proof
Let $T_k$ be the Chebyshev polynomial of degree $k$ (@def:bap-chebyshev-t). The map $t \mapsto s(t) = (\lambda_n + \lambda_1 - 2t)/(\lambda_n - \lambda_1)$ takes $[\lambda_1, \lambda_n]$ onto $[-1, 1]$ and takes $0$ to
$$ \sigma = \frac{\lambda_n + \lambda_1}{\lambda_n - \lambda_1} = \frac{\kappa + 1}{\kappa - 1} > 1 . $$
So $p(t) = T_k(s(t)) / T_k(\sigma)$ lies in $\mathcal{P}_k$, and $\lvert p(\lambda_i) \rvert \le 1/T_k(\sigma)$ for all $i$, because $\lvert T_k \rvert \le 1$ on $[-1, 1]$. By @eq:bap-chebyshev-outside, $T_k(\sigma) \ge \frac{1}{2} (\sigma + \sqrt{\sigma^{2} - 1})^{k}$. Now
$$ \sigma^{2} - 1 = \frac{4\kappa}{(\kappa - 1)^{2}} , \qquad \sigma + \sqrt{\sigma^{2} - 1} = \frac{\kappa + 1 + 2\sqrt{\kappa}}{\kappa - 1} = \frac{(\sqrt{\kappa} + 1)^{2}}{(\sqrt{\kappa} + 1)(\sqrt{\kappa} - 1)} = \frac{\sqrt{\kappa} + 1}{\sqrt{\kappa} - 1} . $$
So $\max_i \lvert p(\lambda_i) \rvert \le 2 \bigl( (\sqrt{\kappa} - 1)/(\sqrt{\kappa} + 1) \bigr)^{k}$, and @eq:itm-cg-minmax gives the bound.
:::

Compare with steepest descent. There the factor per step is $(\kappa - 1)/(\kappa + 1) \approx 1 - 2/\kappa$. Here it is $(\sqrt{\kappa} - 1)/(\sqrt{\kappa} + 1) \approx 1 - 2/\sqrt{\kappa}$. To reduce the A-norm error by the factor $\varepsilon$, the bound needs about
$$ k \approx \frac{\sqrt{\kappa}}{2} \ln \frac{2}{\varepsilon} $$ {#eq:itm-cg-steps}
steps. For $\kappa = 10^{4}$ and $\varepsilon = 10^{-8}$ this is about 960 steps, against about $10^{5}$ for steepest descent.

For the model problem, $\kappa \approx 4/(\pi^{2} h^{2})$, so $\sqrt{\kappa} \approx 2/(\pi h)$ and $k \approx \ln(2/\varepsilon) / (\pi h)$. The count grows like $h^{-1}$, as for SOR with the best $\omega$, but with no parameter. For $m = 16, 32, 64, 128$ the Go code needs 28, 59, 119 and 239 steps to reduce the residual by $10^{8}$. The count doubles when $h$ is halved, as the bound says, but it is about three times smaller.

The bound uses only $\lambda_1$ and $\lambda_n$, and it is the worst case over all spectra in $[\lambda_1, \lambda_n]$. @fig:itm-cg-bound shows two spectra with $\kappa = 1{,}000$. When the eigenvalues crowd at the ends of the interval like the Chebyshev points, the error follows the bound closely. When they are spread evenly, the error first follows the bound and then falls faster. In effect the method has removed the extreme eigenvalues, and the rest has a smaller condition number. This is [superlinear convergence]{.idx}.

::: figure fig:itm-cg-bound {fig=c1-itm-cg-bound width=0.85}
The relative A-norm error of conjugate gradients for two diagonal matrices of order 500 with $\kappa = 1{,}000$ and $b$ the vector of ones, against the bound @eq:itm-cg-bound (dashed). For eigenvalues that crowd at both ends of $[1, 1{,}000]$ like Chebyshev points (accent), the error stays close to the bound. For evenly spread eigenvalues (black), it reaches $10^{-8}$ more than 30 steps before the bound does.
:::

## Clusters and outliers

The polynomial view says more than the bound. Suppose most eigenvalues lie in a small interval $[a, b]$, and a few large ones, $\mu_1, \dots, \mu_r$, lie outside. Take a polynomial that vanishes at the outliers and is a Chebyshev polynomial on $[a, b]$:
$$ p(t) = \prod_{j = 1}^{r} \Bigl( 1 - \frac{t}{\mu_j} \Bigr) \cdot \frac{T_{k - r}(s(t))}{T_{k - r}(s(0))} , $$
with $s$ the map of $[a, b]$ onto $[-1, 1]$. On $[a, b]$ the first factor has absolute value at most 1, since $0 < t < \mu_j$. So after $r$ steps the bound behaves as if the condition number were $b/a$ (@exr:itm-cg-cluster). A few outliers cost a few steps each. @fig:itm-clusters shows this. Both matrices have $\kappa = 100$. With the spectrum spread over $[1, 100]$, conjugate gradients need about 80 steps for eight digits. With 390 eigenvalues in $[1, 1.2]$ and ten outliers up to 100, they need fewer than 20.

::: figure fig:itm-clusters {fig=c1-itm-clusters width=0.85}
Conjugate gradients on two diagonal matrices of order 400 with $\kappa = 100$. Black: eigenvalues spread evenly over $[1, 100]$. Accent: 390 eigenvalues in $[1, 1.2]$ and 10 outliers between 5 and 100. The clustered matrix needs about ten steps to deal with the outliers and then converges as if $\kappa$ were 1.2.
:::

This is the reason for the next section. If we can change the system so that its eigenvalues cluster, conjugate gradients become fast.

::: pitfall pit:itm-cg-rounding
In floating point the residuals lose their orthogonality after some steps, and the method does not end at step $n$. For matrices with large $\kappa$ and well separated large eigenvalues, the computed method can need many more steps than the exact one, because it finds the same outlying eigenvalue several times. A careful analysis shows that the computed method behaves like the exact method on a larger matrix whose eigenvalues lie in tiny clusters around those of $A$ [@greenbaum1997; @meurantstrakos2006]. So the bound @eq:itm-cg-bound still holds in practice, up to a delay, but @cor:itm-cg-distinct does not.
:::

::: pitfall pit:itm-cg-stopping
The A-norm error, which the theory controls, is not available during the run. The code stops when $\lVert r_k \rVert_2 / \lVert b \rVert_2$ is small. Since $\lVert e_k \rVert_2 \le \lVert A^{-1} \rVert_2 \lVert r_k \rVert_2$, a small residual gives a relative error up to $\kappa$ times larger. The residual can also rise for some steps while the A-norm error falls.
:::

::: check chk:itm-cg
1. A symmetric positive definite matrix has the eigenvalues 1, 1, 2, 2, 2 and 5. In how many steps do conjugate gradients end in exact arithmetic?
2. Use @eq:itm-cg-steps to estimate the steps for $\kappa = 100$ and $\varepsilon = 10^{-6}$.
3. Why is the bound @eq:itm-cg-bound useless for a matrix with $\kappa = 10^{12}$ but only three distinct eigenvalues?
:::
