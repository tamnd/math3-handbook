---
title: Quadratic forms in normal vectors
---

A sum of squares in statistics is a [[quadratic-form|quadratic form]] $\mathbf{Y}^{\mathsf T}A\mathbf{Y}$ in the data. The residual sum of squares has $A = I - H$, the sum of squares of a fitted model has $A = H$, and the numerator of the $F$ statistic has $A = H - P_0$. Here $P_0$ is the hat matrix of a smaller model. Chapter 2 found the law of $\mathbf{Z}^{\mathsf T}P\mathbf{Z}$ for a projection $P$ (@thm:sdist-projection-chi-squared). This section shows that projections are the only matrices that give a chi-squared law, finds when two forms are independent, and finds the law when the mean is not zero.

## Which forms are chi-squared

Let $\mathbf{Z}$ be a standard normal vector in $\mathbb{R}^n$, and $A$ a symmetric $n \times n$ matrix. By the spectral theorem (@thm:spectral-real), $A = U\Lambda U^{\mathsf T}$ with $U$ orthogonal and $\Lambda = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$. The vector $\mathbf{W} = U^{\mathsf T}\mathbf{Z}$ is standard normal (@prop:sdist-orthogonal-invariance), so
$$ \mathbf{Z}^{\mathsf T}A\mathbf{Z} = \mathbf{W}^{\mathsf T}\Lambda\mathbf{W} = \sum_{j=1}^n \lambda_j W_j^2 . $$ {#eq:nlm-weighted-sum}
Every quadratic form in a standard normal vector is a weighted sum of independent $\chi^2(1)$ variables, with the eigenvalues of $A$ as the weights. Its mean is $\sum_j \lambda_j = \operatorname{tr} A$, and its variance is $2\sum_j \lambda_j^2$. The [[moment-generating-function|moment generating function]] of $W_j^2$ is $(1 - 2t)^{-1/2}$ for $t < \frac12$ (@prop:sdist-chi-squared-mgf), so for $t$ near 0,
$$ E\,e^{t\mathbf{Z}^{\mathsf T}A\mathbf{Z}} = \prod_{j=1}^n (1 - 2\lambda_j t)^{-1/2} . $$ {#eq:nlm-qf-mgf}

::: theorem thm:nlm-idempotent-chi-squared (Quadratic forms with a chi-squared law)
Let $\mathbf{Z}$ be a standard normal vector in $\mathbb{R}^n$, and $A$ a symmetric $n \times n$ matrix. Then $\mathbf{Z}^{\mathsf T}A\mathbf{Z} \sim \chi^2(r)$ if and only if $A^2 = A$ and $\operatorname{rank} A = r$.
:::

::: proof
Suppose $A^2 = A$ with rank $r$. Each eigenvalue satisfies $\lambda^2 = \lambda$, so it is 0 or 1, and the number of eigenvalues equal to 1 is the rank $r$. By @eq:nlm-weighted-sum, $\mathbf{Z}^{\mathsf T}A\mathbf{Z}$ is a sum of $r$ independent $\chi^2(1)$ variables, which has the law $\chi^2(r)$.

Conversely, suppose $\mathbf{Z}^{\mathsf T}A\mathbf{Z} \sim \chi^2(r)$. The two moment generating functions agree near 0, so by @eq:nlm-qf-mgf, after squaring and inverting,
$$ \prod_{j=1}^n (1 - 2\lambda_j t) = (1 - 2t)^r $$
for all $t$ in an interval around 0. Both sides are polynomials in $t$, and two polynomials that agree on an interval are equal. The right side has the single root $t = \frac12$, of multiplicity $r$, and degree $r$. The left side has a root $\frac{1}{2\lambda_j}$ for each $\lambda_j \ne 0$, and its degree is the number of nonzero $\lambda_j$. So exactly $r$ eigenvalues are nonzero, and each of them is 1. Then $\Lambda^2 = \Lambda$, so $A^2 = U\Lambda^2U^{\mathsf T} = A$, and $\operatorname{rank} A = r$.
:::

::: lean thm:nlm-idempotent-chi-squared
:::

A symmetric matrix with $A^2 = A$ is an orthogonal [[projection-matrix|projection matrix]] (@prop:orth-projection-matrix), so the theorem says: a quadratic form in a standard normal vector is chi-squared exactly when its matrix is a projection. Its degrees of freedom are then the rank, which equals the trace.

@fig:nlm-quadratic-form shows the theorem in a simulation. The mean $\operatorname{tr} A$ does not fix the law by itself. A matrix with the right trace but with eigenvalues other than 0 and 1 gives a different shape.

::: figure fig:nlm-quadratic-form {fig=p2-nlm-quadratic-form width=1}
Histograms of $\mathbf{Z}^{\mathsf T}A\mathbf{Z}$ for 20000 standard normal vectors $\mathbf{Z}$ in $\mathbb{R}^6$ (seed 5), with the $\chi^2(3)$ density. Panel (a): $A$ is the projection onto a random subspace of dimension 3, and the histogram follows the density. Panel (b): $A = \operatorname{diag}(2, 0.5, 0.5, 0, 0, 0)$ has the same trace 3, so the same mean, but the variance is $2(4 + 0.25 + 0.25) = 9$ instead of 6, and the histogram has a longer tail.
:::

## Independent forms

::: proposition prop:nlm-craig (Independent quadratic forms)
Let $\mathbf{Z}$ be a standard normal vector in $\mathbb{R}^n$, and let $A$ and $B$ be symmetric $n \times n$ matrices with $AB = 0$. Then $\mathbf{Z}^{\mathsf T}A\mathbf{Z}$ and $\mathbf{Z}^{\mathsf T}B\mathbf{Z}$ are independent. If $\mathbf{b} \in \mathbb{R}^n$ satisfies $A\mathbf{b} = \mathbf{0}$, then $\mathbf{b}^{\mathsf T}\mathbf{Z}$ and $\mathbf{Z}^{\mathsf T}A\mathbf{Z}$ are independent.
:::

::: proof
Let $L_A$ and $L_B$ be the column spaces of $A$ and $B$, and $P_A$ and $P_B$ the projections onto them. Since $A$ is symmetric, its null space is the orthogonal complement of $L_A$. The condition $AB = 0$ says that every column of $B$ is in the null space of $A$, so $L_B$ is orthogonal to $L_A$. Also $A = P_AAP_A$, because $AP_A = A$ (the columns of $A$ lie in $L_A$) and $P_AA = (AP_A)^{\mathsf T} = A$. So
$$ \mathbf{Z}^{\mathsf T}A\mathbf{Z} = (P_A\mathbf{Z})^{\mathsf T}A(P_A\mathbf{Z}) , \qquad \mathbf{Z}^{\mathsf T}B\mathbf{Z} = (P_B\mathbf{Z})^{\mathsf T}B(P_B\mathbf{Z}) . $$
The first is a function of $P_A\mathbf{Z}$ and the second of $P_B\mathbf{Z}$. These two vectors are independent by @cor:sdist-independent-projections, so the two forms are independent. For the second statement, $A\mathbf{b} = \mathbf{0}$ puts $\mathbf{b}$ in the orthogonal complement of $L_A$, and $\mathbf{b}^{\mathsf T}\mathbf{Z} = \mathbf{b}^{\mathsf T}P\mathbf{Z}$, where $P$ is the projection onto the line of $\mathbf{b}$. The same argument applies.
:::

::: lean prop:nlm-craig
:::

For the linear model, take $A = I - H$ and $B = H$. Then $AB = H - H^2 = 0$, and the proposition gives again the independence of the residual sum of squares and the fit.

## The noncentral chi-squared law

Under an alternative hypothesis, the vectors that enter a test statistic have a mean that is not zero. Let $\mathbf{Y} \sim \mathcal{N}_r(\boldsymbol{\mu}, I_r)$. Choose an orthogonal matrix $Q$ with $Q\boldsymbol{\mu} = \lVert\boldsymbol{\mu}\rVert\mathbf{e}_1$. Then $Q\mathbf{Y} \sim \mathcal{N}_r(\lVert\boldsymbol{\mu}\rVert\mathbf{e}_1, I_r)$ by @prop:sdist-orthogonal-invariance, and $\lVert Q\mathbf{Y} \rVert = \lVert \mathbf{Y} \rVert$. So the law of $\lVert\mathbf{Y}\rVert^2$ depends on $\boldsymbol{\mu}$ only through $\lVert\boldsymbol{\mu}\rVert^2$.

::: definition def:nlm-noncentral-chi-squared (Noncentral chi-squared and F laws)
Let $\mathbf{Y} \sim \mathcal{N}_r(\boldsymbol{\mu}, I_r)$ and $\lambda = \lVert\boldsymbol{\mu}\rVert^2$. The law of $\lVert\mathbf{Y}\rVert^2$ is the **noncentral chi-squared distribution** with $r$ degrees of freedom and the noncentrality $\lambda$, written $\chi^2(r, \lambda)$. If $U \sim \chi^2(q, \lambda)$ and $W \sim \chi^2(m)$ are independent, the law of $\frac{U/q}{W/m}$ is the **noncentral F distribution** $F(q, m, \lambda)$.
:::

::: lean def:nlm-noncentral-chi-squared
:::

For $\lambda = 0$ these are the laws $\chi^2(r)$ and $F(q, m)$ of Chapter 2.

::: proposition prop:nlm-noncentral-mean (Properties of the noncentral chi-squared law)
Let $U \sim \chi^2(r, \lambda)$.

1. $E\,U = r + \lambda$ and $\operatorname{Var}U = 2r + 4\lambda$.
2. $E\,e^{tU} = (1 - 2t)^{-r/2}\exp\big(\frac{\lambda t}{1 - 2t}\big)$ for $t < \frac12$.
3. $U$ has the law of a Poisson mixture: if $J \sim \operatorname{Poisson}(\frac{\lambda}{2})$ and, given $J = j$, $U' \sim \chi^2(r + 2j)$, then $U'$ has the same law as $U$.
4. If $\mathbf{Y} \sim \mathcal{N}_n(\boldsymbol{\mu}, I_n)$ and $A$ is symmetric with $A^2 = A$ and rank $r$, then $\mathbf{Y}^{\mathsf T}A\mathbf{Y} \sim \chi^2(r, \boldsymbol{\mu}^{\mathsf T}A\boldsymbol{\mu})$.
:::

::: proof
*Part 2.* Take $\boldsymbol{\mu} = \sqrt\lambda\,\mathbf{e}_1$. Then $U = (\sqrt\lambda + Z_1)^2 + Z_2^2 + \dots + Z_r^2$ with independent standard normal $Z_j$. Completing the square in the integral gives, for $t < \frac12$,
$$ E\,e^{t(a + Z)^2} = \int_{-\infty}^{\infty} \frac{1}{\sqrt{2\pi}} e^{t(a + z)^2 - z^2/2}\,dz = (1 - 2t)^{-1/2}\exp\Big(\frac{a^2t}{1 - 2t}\Big) . $$
Multiply by $(1 - 2t)^{-(r-1)/2}$ for the other $r - 1$ terms.

*Part 1.* The logarithm of the function in part 2 is $K(t) = -\frac r2\ln(1 - 2t) + \frac{\lambda t}{1 - 2t}$. Then $K'(0) = r + \lambda$ and $K''(0) = 2r + 4\lambda$, and these are the mean and the variance (@thm:mgf-moments).

*Part 3.* The mixture has the generating function
$$ \sum_{j=0}^\infty e^{-\lambda/2}\frac{(\lambda/2)^j}{j!}(1 - 2t)^{-r/2 - j} = (1 - 2t)^{-r/2}\exp\Big(-\frac\lambda2 + \frac{\lambda/2}{1 - 2t}\Big) , $$
and $-\frac\lambda2 + \frac{\lambda/2}{1 - 2t} = \frac{\lambda t}{1 - 2t}$. The two functions agree for $t < \frac12$, so the laws agree by @thm:mgf-uniqueness.

*Part 4.* Write $A = \sum_{j=1}^r \mathbf{u}_j\mathbf{u}_j^{\mathsf T}$ with orthonormal $\mathbf{u}_j$, by @thm:spectral-real. Then $\mathbf{Y}^{\mathsf T}A\mathbf{Y} = \sum_{j=1}^r (\mathbf{u}_j^{\mathsf T}\mathbf{Y})^2$. The vector $(\mathbf{u}_1^{\mathsf T}\mathbf{Y}, \dots, \mathbf{u}_r^{\mathsf T}\mathbf{Y})$ is normal with the covariance $I_r$ and the mean $(\mathbf{u}_j^{\mathsf T}\boldsymbol{\mu})_j$, whose squared length is $\sum_j (\mathbf{u}_j^{\mathsf T}\boldsymbol{\mu})^2 = \boldsymbol{\mu}^{\mathsf T}A\boldsymbol{\mu}$.
:::

::: lean prop:nlm-noncentral-mean
:::

Part 3 gives a way to compute. The distribution function of $\chi^2(r, \lambda)$ is a Poisson average of the central ones, and the function `NoncentralChiSquaredCDF` of `linmodel` sums this series. Part 1 shows that the noncentrality moves the mean to the right by $\lambda$ and widens the law.

::: example ex:nlm-chi-squared-power (The power of a chi-squared test)
Three instruments measure the same quantities with errors of variance 1, and the readings have the means $\boldsymbol{\mu} \in \mathbb{R}^3$. The test of $\boldsymbol{\mu} = \mathbf{0}$ at the level $0.05$ rejects when $\lVert\mathbf{Y}\rVert^2 > \chi^2_{3, 0.05} = 7.815$. Under the alternative, $\lVert\mathbf{Y}\rVert^2 \sim \chi^2(3, \lVert\boldsymbol{\mu}\rVert^2)$, and @fig:nlm-noncentral gives the power: $0.192$ when $\lVert\boldsymbol{\mu}\rVert^2 = 2$, $0.441$ when it is 5, and $0.761$ when it is 10. The power depends on $\boldsymbol{\mu}$ only through its length.
:::

::: figure fig:nlm-noncentral {fig=p2-nlm-noncentral width=1}
The densities of $\chi^2(3, \lambda)$ for $\lambda = 0, 2, 5, 10$, with their means $3 + \lambda$ marked on the axis. The dashed line is the upper 5 percent point $7.815$ of $\chi^2(3)$. The area to its right is $0.05$, $0.192$, $0.441$ and $0.761$.
:::

::: pitfall pit:nlm-noncentrality (Three conventions for the noncentrality)
This book uses $\lambda = \lVert\boldsymbol{\mu}\rVert^2$, so that the mean is $r + \lambda$. Some books and programs call $\frac{\lambda}{2}$ the noncentrality, which is the mean of the Poisson variable $J$ in part 3, and others call $\sqrt\lambda = \lVert\boldsymbol{\mu}\rVert$ by that name. A power computed with the wrong convention is far off. Before you use a table or a library function, check it against the mean $r + \lambda$.
:::

::: check chk:nlm-quadratic-forms
1. Is $Z_1^2 + Z_1Z_2 + Z_2^2$ chi-squared for a standard normal $(Z_1, Z_2)$? Use the eigenvalues of its matrix.
2. Find the mean and the variance of $\chi^2(4, 6)$.
3. Let $\mathbf{Z}$ be standard normal in $\mathbb{R}^n$. Why are $\bar Z$ and $\sum_i (Z_i - \bar Z)^2$ independent, by @prop:nlm-craig?
:::
