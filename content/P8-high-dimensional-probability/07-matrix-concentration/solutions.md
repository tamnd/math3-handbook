---
title: Solutions
---

## Check yourself

::: answer chk:mci-opening
1. $f(A) = Q \operatorname{diag}(\lambda_i^2) Q^{\mathsf T} = Q \operatorname{diag}(\lambda_i) Q^{\mathsf T} \, Q \operatorname{diag}(\lambda_i) Q^{\mathsf T} = AA$, because $Q^{\mathsf T} Q = I$.
2. For $\lambda < 0$ the function $e^{\lambda x}$ is decreasing. The event $\lambda_{\max}(S) \ge t$ is then $e^{\lambda \lambda_{\max}(S)} \le e^{\lambda t}$, and Markov's inequality says nothing about such an event.
3. All eigenvalues of $e^S$ must be equal, so $S = cI$ with a number $c$.
:::

::: answer chk:mci-order
1. $A = \operatorname{diag}(1, 0)$ and $B = \operatorname{diag}(0, 1)$. The matrix $B - A$ has the eigenvalues $1$ and $-1$.
2. The first inequality is true by @prop:mci-trace-monotone, because $x^3$ is increasing on $\mathbb{R}$. The second one is false for $A = -I$ and $B = 0$. It is true if $A \succeq 0$.
3. Both hold for every symmetric $A$, by part 3 of @lem:mci-order-rules for $x \le \lVert A \rVert$ on the eigenvalues and $1 + x \le e^x$.
:::

::: answer chk:mci-golden-thompson
1. Yes. It is the trace of $e^{A/2} e^B e^{A/2}$, which is positive definite.
2. For symmetric $U$ and $V$ the transpose of $UV - VU$ is $VU - UV$. So $0 \le \lVert UV - VU \rVert_F^2 = \operatorname{tr}\big( (VU - UV)(UV - VU) \big) = 2 \operatorname{tr}(U^2 V^2) - 2 \operatorname{tr}\big( (UV)^2 \big)$.
3. In the step from $k$ to $k - 1$. It writes $Z^{2q}$ as $(Z^2)^{2r}$ with $r = q/2$, and this must end at $q = 1$.
:::

::: answer chk:mci-ahlswede-winter
1. Both sides are $n$.
2. The entries of $\sum_i X_i$ on the diagonal are sums of independent numbers. So $\mathbb{E} \operatorname{tr} \exp(\sum_i X_i) = \sum_j \prod_i \mathbb{E} e^{(X_i)_{jj}} = \operatorname{tr} \exp\big( \sum_i \log \mathbb{E} e^{X_i} \big)$, and this is an equality.
3. If they are not, the matrix $\mathbb{E} e^{X_i}$ is not defined.
:::

::: answer chk:mci-lieb
1. $D(a \Vert b) = a \log \frac ab - a + b$. The function $\tau h + a - D(\tau \Vert a) = \tau h - \tau \log \frac{\tau}{a} + \tau$ of $\tau > 0$ has the derivative $h - \log \frac \tau a$. So its maximum is at $\tau = a e^h$, with the value $a e^h = e^{h + \log a}$.
2. $f(A) = \operatorname{tr} A$, a linear function.
3. No. For $n = 1$ it is $e^{h + a}$, which is strictly convex in $a$. The logarithm in @thm:mci-lieb is needed.
:::

::: answer chk:mci-bernstein
1. $\sigma^2 = N \lVert \mathbb{E} X_1^2 \rVert$. After the division by $N$ the bound is $\sqrt{2 \lVert \mathbb{E} X_1^2 \rVert \log(2n)/N} + \frac{M \log(2n)}{3N}$.
2. For these $t$ the exponent is at least $-\frac{t^2}{2\sigma^2} \ge -\log(2n)$, so the bound is at least $1$.
3. Then $\mu_+ = 0$. The event $\lambda_{\max}(S) \ge 0$ has the probability $1$, and the bound is $n$.
:::

::: answer chk:mci-logarithm
1. $r(I) = n$. For a projection of rank $k \ge 1$ it is $k$. For the third matrix it is $1 + \frac12 + \frac14 + \frac18 = 1.875$.
2. What stays is the matrix $D$. So $\sigma$ falls from $\sqrt n$ to $1$, and the mean of the norm from the order $\sqrt n$ to the order $\sqrt{\log n}$. The ratio of the two grows from a constant to $\sqrt{2 \log n}$.
3. In both cases $\lVert V \rVert = \sigma^2$, so the exponents are equal. For $\sigma^2 I$ the factor is $8n$, which is worse than $2n$. For $\sum_i \mathbb{E} X_i^2$ it is better than $2n$ if the effective rank is less than $n/4$, but the bound holds only for $t \ge \sigma + \frac M3$.
:::

::: answer chk:mci-uses
1. The entries of $A - \mathbb{E} A$ outside the diagonal are $\pm \frac12$, so $M = \frac12$ and $\sigma^2 = \frac{n-1}{4}$. The mean is $\frac12 (J - I)$, where $J$ has all entries $1$, and its norm is $\frac{n-1}{2}$.
2. $P$ is the mean of $N$ independent matrices with the mean $BC$. The error of such a mean depends on the variance of one term and on $N$, not on the number of possible values. The lengths of the $K$ terms are in the probabilities $p_k$ and in $\lVert B \rVert_F$ and $\lVert C \rVert_F$.
3. $Y = A$ and $\hat A = A$, so the error is $0$. The bound is positive, because the proof replaces $\frac1q - 1$ by $\frac1q$.
:::

::: answer chk:mci-computing
1. Here $\theta = 0$, $\tau = 1$ and $\phi = \frac \pi4$. The vectors $Re_1 = (1, -1)/\sqrt2$ and $Re_2 = (1, 1)/\sqrt2$ are eigenvectors, and $R^{\mathsf T} A R = \operatorname{diag}(1, 3)$.
2. The sum of the squares is $0$, so the loop does not start. The algorithm returns $\operatorname{diag}(f(a_{11}), \ldots, f(a_{nn}))$.
3. The factor $1 - \frac{2}{n(n-1)}$ is $0$. So one rotation is enough.
:::

## Exercises

::: solution exr:mci-signs
All $A_i^2 = e_i e_i^{\mathsf T}$, so $\sigma^2 = \lVert I \rVert = 1$. The matrix $S$ is diagonal with the entries $\pm 1$, so $\lVert S \rVert = 1$. The first bound is $\sqrt{2 \log(2n)}$. In the second one $M = 1$, and it is larger by $\frac13 \log(2n)$. Both have a logarithm that this example does not need.
:::

::: solution exr:mci-projection
The eigenvalues of $P$ are $1$, with multiplicity $k$, and $0$, with multiplicity $n - k$. On both numbers $e^{sx} = 1 + (e^s - 1)x$, so @eq:mci-function gives $e^{sP} = I + (e^s - 1)P$. The trace is $n - k + k e^s$. In the same way $\log(1 + ax) = x \log(1 + a)$ for $x \in \{0, 1\}$, so $\log(I + aP) = \log(1 + a) \, P$.
:::

::: solution exr:mci-congruence
Yes. A positive semidefinite matrix is symmetric, so $CAC = CAC^{\mathsf T}$, and part 1 of @lem:mci-order-rules applies. The proof uses only that $C$ is symmetric.
:::

::: solution exr:mci-number
For $n = 100$ we have $\log 200 = 5.298$. The bound is $\sqrt{10.597} + 1.766 = 3.255 + 1.766 = 5.021$. For $n = 10^6$ it is $5.387 + 4.836 = 10.223$. The dimension grows by the factor $10^4$ and the bound by about $2$.
:::

::: solution exr:mci-trace-monotone
Let $\alpha_1 \ge \cdots \ge \alpha_n$ and $\beta_1 \ge \cdots \ge \beta_n$ be the eigenvalues of $A$ and $B$. By part 2 of @lem:mci-order-rules $\alpha_k \le \beta_k$ for each $k$. So $\operatorname{tr} f(A) = \sum_k f(\alpha_k) \le \sum_k f(\beta_k) = \operatorname{tr} f(B)$.
:::

::: solution exr:mci-inverse
Put $z = A^{-1} x$. Then $\langle x, y \rangle = \langle Az, y \rangle$, and
$$ 2 \langle x, y \rangle - \langle y, Ay \rangle = \langle z, Az \rangle - \langle y - z, A(y - z) \rangle \le \langle z, Az \rangle = \langle x, A^{-1} x \rangle , $$
with equality for $y = z$. If $A \preceq B$, then $B$ is positive definite, and for each $y$ the expression for $B$ is at most the one for $A$. So the maximum for $B$ is at most the maximum for $A$, that is, $\langle x, B^{-1} x \rangle \le \langle x, A^{-1} x \rangle$.
:::

::: solution exr:mci-rectangular
The square of $X^\ast$ is
$$ (X^\ast)^2 = \begin{bmatrix} XX^{\mathsf T} & 0 \\ 0 & X^{\mathsf T} X \end{bmatrix} , $$
so $\lVert X^\ast \rVert = \lVert X \rVert$. If $(u, v)$ is an eigenvector of $X^\ast$ for the eigenvalue $\mu$, then $(u, -v)$ is one for $-\mu$. So the eigenvalues lie symmetrically around $0$, and $\lambda_{\max}(X^\ast) = \lVert X^\ast \rVert = \lVert X \rVert$.

The matrices $X_i^\ast$ are independent, symmetric and of the order $m + n$. They have the mean $0$ and norms of at most $M$. The matrix $\sum_i \mathbb{E} (X_i^\ast)^2$ has the diagonal blocks $\sum_i \mathbb{E} X_i X_i^{\mathsf T}$ and $\sum_i \mathbb{E} X_i^{\mathsf T} X_i$, so its norm is $\sigma^2$. The sum of the $X_i^\ast$ is $S^\ast$, and $\lVert S \rVert = \lambda_{\max}(S^\ast)$. So @eq:mci-bernstein-one and the bound for $\mathbb{E} \lambda_{\max}$ in @cor:mci-expectation, both in the dimension $m + n$, give the claim.
:::

::: solution exr:mci-expectation
1. If $\sigma = 0$, then $S = 0$ almost surely. Let $\sigma > 0$, so $M > 0$. If $n = 1$, then $\mathbb{E} \lambda_{\max}(S) = \mathbb{E} S = 0$, which is the bound. Let $n \ge 2$ and $L = \log n > 0$. Jensen's inequality (@prop:lsp-jensen) for the convex function $e^{\lambda x}$ and @eq:mci-bernstein-moment give
$$ e^{\lambda \mathbb{E} \lambda_{\max}(S)} \le \mathbb{E} e^{\lambda \lambda_{\max}(S)} \le \mathbb{E} \operatorname{tr} e^{\lambda S} \le n e^{g \sigma^2} . $$
Take logarithms and divide by $\lambda$. For $\frac1\lambda = \frac M3 + \frac{\sigma}{\sqrt{2L}}$ we have $\lambda < \frac3M$ and $1 - \frac{\lambda M}{3} = \frac{\lambda \sigma}{\sqrt{2L}}$. So
$$ \frac L\lambda + \frac{\lambda \sigma^2}{2(1 - \lambda M/3)} = \frac{ML}{3} + \frac{\sigma \sqrt{2L}}{2} + \frac{\sigma \sqrt{2L}}{2} = \sigma \sqrt{2L} + \frac M3 L . $$

2. Let $\tilde X_i$ be the matrix of the order $2n$ with the blocks $X_i$ and $-X_i$ on the diagonal. These matrices are independent with mean $0$, their norms are at most $M$, and $\sum_i \mathbb{E} \tilde X_i^2$ has two equal blocks, so $\sigma$ does not change. The largest eigenvalue of their sum is $\max(\lambda_{\max}(S), \lambda_{\max}(-S)) = \lVert S \rVert$. Now part 1 in the dimension $2n$ is @eq:mci-expectation.
:::

::: solution exr:mci-commuting
1. If $Ax = \alpha x$, then $A(Bx) = BAx = \alpha Bx$. So $B$ maps each eigenspace of $A$ to itself, and it is symmetric there. By the spectral theorem (@thm:spectral-real) each eigenspace of $A$ has an orthonormal basis of eigenvectors of $B$. Together they form an orthonormal basis $u_1, \ldots, u_n$ with $Au_i = \alpha_i u_i$ and $Bu_i = \beta_i u_i$. Both $e^{A+B}$ and $e^A e^B$ map $u_i$ to $e^{\alpha_i + \beta_i} u_i$.
2. The matrix $e^A e^B$ is now symmetric, so $e^A e^B = (e^A e^B)^{\mathsf T} = e^B e^A$. The matrix $A = \log e^A$ is a polynomial in $e^A$, and $B$ is a polynomial in $e^B$. So $A$ and $B$ commute.
:::

::: solution exr:mci-three
Write $A = sa$, $B = sb$ and $C = sc$. Then $a^2 = b^2 = c^2 = I$, and $a + b + c = 0$. So $e^A = (\cosh s) I + (\sinh s) a$, and in the same way for $b$ and $c$. All three matrices have the trace $0$ and the determinant $-1$. The products have the traces $\operatorname{tr}(ab) = \operatorname{tr}(ac) = \operatorname{tr}(bc) = -1$, by a computation of the entries on the diagonal.

The matrix $abc$ is orthogonal with the determinant $-1$, so it is a reflection with the eigenvalues $1$ and $-1$, and its trace is $0$. The product of the three exponentials has the trace
$$ 2 \cosh^3 s + \cosh s \sinh^2 s \, (-1 - 1 - 1) = \cosh s \, (2 \cosh^2 s - 3 \sinh^2 s) = \cosh s \, (2 - \sinh^2 s) . $$

Since $A + B + C = 0$, the other trace is $2$. Put $y = \cosh s \ge 1$. We need $\lvert y(3 - y^2) \rvert < 2$. We have $2 - y(3 - y^2) = (y - 1)^2 (y + 2) > 0$ for $y > 1$, and $2 + y(3 - y^2) = (2 - y)(y + 1)^2 > 0$ for $y < 2$. So the answer is $1 < \cosh s < 2$, that is, $0 < \lvert s \rvert < \log(2 + \sqrt3) = 1.317$. The value $s = 1.146$ is in this range.
:::

::: solution exr:mci-variational
Let $P = e^{H + \log A}$, so $\log P = H + \log A$. For a positive definite $T$
$$ D(T \Vert P) = \operatorname{tr}(T \log T - TH - T \log A - T + P) . $$
So
$$ \operatorname{tr}(TH) + \operatorname{tr} A - D(T \Vert A) = \operatorname{tr}(TH - T \log T + T \log A + T) = \operatorname{tr} P - D(T \Vert P) . $$
By @thm:mci-joint-convexity this is at most $\operatorname{tr} P$, with equality only for $T = P$.
:::

::: solution exr:mci-root
Let $B$ be positive definite first. By part 1 of @lem:mci-order-rules $B^{-1/2} A B^{-1/2} \preceq I$. For $K = A^{1/2} B^{-1/2}$ this says $K^{\mathsf T} K \preceq I$, so $\lVert K \rVert \le 1$. The matrix $D = B^{-1/4} A^{1/2} B^{-1/4}$ is symmetric, and $B^{1/4} D B^{-1/4} = A^{1/2} B^{-1/2} = K$. So $D$ has the eigenvalues of $K$. An eigenvalue has an absolute value of at most $\lVert K \rVert \le 1$, so $D \preceq I$. Part 1 of the lemma with $C = B^{1/4}$ gives $A^{1/2} \preceq B^{1/2}$.

In general $A \preceq B + \eta I$ for $\eta > 0$, and this matrix is positive definite. So $A^{1/2} \preceq (B + \eta I)^{1/2}$. The right side has the eigenvectors of $B$ and the eigenvalues $\sqrt{\beta_i + \eta}$, so it tends to $B^{1/2}$ as $\eta \to 0$. The order is kept in the limit, because the quadratic forms converge.
:::

::: solution exr:mci-coupons
1. Let $I_j$ be $1$ if the coupon $j$ does not occur, and $0$ otherwise, so $Z = \sum_j I_j$. For $j \ne k$
$$ \mathbb{E} I_j I_k = \Big( 1 - \frac2n \Big)^N \le \Big( 1 - \frac1n \Big)^{2N} = \mathbb{E} I_j \, \mathbb{E} I_k . $$
So the covariances are at most $0$, and $\operatorname{Var} Z \le \sum_j \operatorname{Var} I_j \le \mathbb{E} Z$. For $n \ge 2$ we have $\log(1 - \frac1n) \ge -\frac1n - \frac{1}{n^2}$. So
$$ \mathbb{E} Z = n \Big( 1 - \frac1n \Big)^N \ge n \exp\Big( - (1 - \eta) \Big( 1 + \frac1n \Big) \log n \Big) = n^{\eta - (1 - \eta)/n} \to \infty . $$
By Chebyshev's inequality (@thm:chebyshev-inequality) $\mathbb{P}(Z = 0) \le \operatorname{Var} Z/(\mathbb{E} Z)^2 \le 1/\mathbb{E} Z \to 0$.

2. Suppose that the second line holds with a constant $C$ in the place of $n$. Take $\delta = \frac12$ and $N = \lfloor \frac12 n \log n \rfloor$. Then $\mu_-/M = N/n \to \infty$, and the base $e^{-1/2}/(1/2)^{1/2} = 0.858$ is less than $1$. So $\mathbb{P}(\lambda_{\min}(S) \le \frac{N}{2n}) \to 0$. But by part 1 with $\eta = \frac12$ the probability of $\lambda_{\min}(S) = 0$ tends to $1$. This is a contradiction.
:::

::: solution exr:mci-khinchin
Let $\lambda > 0$. For signs, $\mathbb{E} e^{\lambda \varepsilon_i A_i} = \cosh(\lambda A_i) \preceq e^{\lambda^2 A_i^2/2}$ by part 3 of @lem:mci-order-rules, because $\cosh x \le e^{x^2/2}$. For $g_i$ with the law $N(0, 1)$ we have $\mathbb{E} e^{\lambda g_i x} = e^{\lambda^2 x^2/2}$ for each eigenvalue $x$ of $A_i$, so $\mathbb{E} e^{\lambda g_i A_i} = e^{\lambda^2 A_i^2/2}$. In both cases the entries are integrable, and by @thm:mci-log-monotone the logarithm of the mean is $\preceq \frac{\lambda^2}{2} A_i^2$. Let $S$ be the sum. Then @thm:mci-master and @prop:mci-trace-monotone give
$$ \mathbb{E} \operatorname{tr} e^{\lambda S} \le \operatorname{tr} \exp\Big( \frac{\lambda^2}{2} \sum_i A_i^2 \Big) \le n e^{\lambda^2 \sigma^2/2} . $$

*The tail.* For $t > 0$ take $\lambda = t/\sigma^2$ in @prop:mci-laplace. This gives $\mathbb{P}(\lambda_{\max}(S) \ge t) \le n e^{-t^2/(2\sigma^2)}$. The matrix $-S$ has the same law as $S$, and the union bound gives the factor $2n$. For $t = 0$ the bound is $2n \ge 1$.

*The mean.* Replace $A_i$ by the matrix with the blocks $A_i$ and $-A_i$ on the diagonal, of the order $2n$. This does not change $\sigma$, and the largest eigenvalue of the new sum is $\lVert S \rVert$. As in @exr:mci-expectation, Jensen's inequality gives $\mathbb{E} \lVert S \rVert \le \frac{\log(2n)}{\lambda} + \frac{\lambda \sigma^2}{2}$. For $\lambda = \sqrt{2 \log(2n)}/\sigma$ this is $\sigma \sqrt{2 \log(2n)}$.
:::

::: solution exr:mci-lower
Let $v_i = A_i x$ and $s = \sum_i \lvert v_i \rvert^2$. Then $\lvert Sx \rvert^2 = \sum_{i,j} \varepsilon_i \varepsilon_j \langle v_i, v_j \rangle = s + 2 \sum_{i<j} \varepsilon_i \varepsilon_j \langle v_i, v_j \rangle$. The products $\varepsilon_i \varepsilon_j$ for different pairs $i < j$ have the mean $0$, the square $1$, and the mean $0$ of the product of two of them. So $\mathbb{E} \lvert Sx \rvert^2 = s$ and
$$ \mathbb{E} \lvert Sx \rvert^4 = s^2 + 4 \sum_{i<j} \langle v_i, v_j \rangle^2 \le s^2 + 2 \sum_{i \ne j} \lvert v_i \rvert^2 \lvert v_j \rvert^2 \le 3s^2 . $$

For a random variable $Y \ge 0$ Hölder's inequality (@thm:lsp-holder) with the exponents $\frac32$ and $3$ gives $\mathbb{E} Y^2 = \mathbb{E} Y^{2/3} Y^{4/3} \le (\mathbb{E} Y)^{2/3} (\mathbb{E} Y^4)^{1/3}$. With $Y = \lvert Sx \rvert$ this is $s \le (\mathbb{E} Y)^{2/3} (3s^2)^{1/3}$, so $\mathbb{E} \lvert Sx \rvert \ge \sqrt{s/3}$. Let $x$ be a unit eigenvector of $\sum_i A_i^2$ for its largest eigenvalue $\sigma^2$. Then $s = \sum_i \langle x, A_i^2 x \rangle = \sigma^2$, and $\mathbb{E} \lVert S \rVert \ge \mathbb{E} \lvert Sx \rvert \ge \sigma/\sqrt3$.
:::

::: solution exr:mci-schatten
1. For $q = 1$ both sides are $2 \operatorname{tr} A^2$. Let $q \ge 3$. A telescoping sum gives $W^q - Z^q = \sum_{j=0}^{q-1} W^j (W - Z) Z^{q-1-j} = 2 \sum_j W^j A Z^{q-1-j}$. Let $w_k$, $u_k$ be the eigenvalues and orthonormal eigenvectors of $W$, and $z_l$, $v_l$ those of $Z$. Then
$$ \operatorname{tr}(A W^j A Z^{q-1-j}) = \sum_{k,l} w_k^j \, z_l^{q-1-j} \, \langle u_k, A v_l \rangle^2 . $$
By the inequality of the weighted means $\lvert w \rvert^j \lvert z \rvert^{q-1-j} \le \frac{j}{q-1} \lvert w \rvert^{q-1} + \frac{q-1-j}{q-1} \lvert z \rvert^{q-1}$. The sum of the first weights over $j$ is $\frac q2$, and so is the sum of the second ones. Since $q - 1$ is even, we may omit the absolute values, and
$$ \operatorname{tr}\big( A(W^q - Z^q) \big) \le 2 \cdot \frac q2 \sum_{k,l} (w_k^{q-1} + z_l^{q-1}) \langle u_k, A v_l \rangle^2 = q \operatorname{tr}\big( A^2 (W^{q-1} + Z^{q-1}) \big) . $$

2. Let $q = 2p - 1$. Then $\operatorname{tr} S^{2p} = \sum_i \varepsilon_i \operatorname{tr}(A_i S^q)$. Fix $i$ and all other signs, and let $W$ and $Z$ be the values of $S$ for $\varepsilon_i = 1$ and $\varepsilon_i = -1$. So $W - Z = 2A_i$, and by part 1 the mean over $\varepsilon_i$ is
$$ \frac12 \operatorname{tr}\big( A_i (W^q - Z^q) \big) \le q \cdot \frac12 \operatorname{tr}\big( A_i^2 (W^{q-1} + Z^{q-1}) \big) , $$
which is $q$ times the mean of $\operatorname{tr}(A_i^2 S^{q-1})$ over $\varepsilon_i$. Take the mean over the other signs, and add over $i$.

3. Let $V$ and $T$ be positive semidefinite, with the eigenvalues $\nu_k$ and $\tau_l$ and with orthonormal eigenvectors $x_k$ and $y_l$. The weights $c_{kl} = \langle x_k, y_l \rangle^2$ have the sum $1$ over $k$ and over $l$. For $p > 1$ and $p' = \frac{p}{p-1}$, @thm:lsp-holder on the finite set of the pairs $(k, l)$ with these weights gives
$$ \operatorname{tr}(VT) = \sum_{k,l} c_{kl} \nu_k \tau_l \le \Big( \sum_{k,l} c_{kl} \nu_k^p \Big)^{1/p} \Big( \sum_{k,l} c_{kl} \tau_l^{p'} \Big)^{1/p'} = (\operatorname{tr} V^p)^{1/p} (\operatorname{tr} T^{p'})^{1/p'} . $$
For $p = 1$ part 2 is the claim. For $p > 1$ take $T = S^{2p-2}$, so $T^{p'} = S^{2p}$. With $m = \mathbb{E} \operatorname{tr} S^{2p}$ and Jensen's inequality for the concave function $x^{1/p'}$ part 2 gives $m \le (2p - 1) (\operatorname{tr} V^p)^{1/p} m^{1/p'}$. If $m > 0$, divide by $m^{1/p'}$ and take the power $p$. If $m = 0$, there is nothing to prove.

4. Since $\lVert S \rVert^{2p} \le \operatorname{tr} S^{2p}$ and $\operatorname{tr} V^p \le n \sigma^{2p}$, we get $\mathbb{E} \lVert S \rVert \le m^{1/(2p)} \le \sqrt{2p - 1} \; n^{1/(2p)} \sigma$. For $p = \max(1, \lceil \log n \rceil)$ we have $n^{1/(2p)} \le \sqrt e$ and $2p - 1 \le 1 + 2 \log n$. So $\mathbb{E} \lVert S \rVert \le \sqrt{e(1 + 2 \log n)} \, \sigma$.

Buchholz proved that $(2p - 1)^p$ can be replaced by $(2p - 1)!! = 1 \cdot 3 \cdots (2p - 1)$, for Gaussian variables [@buchholz2001] and for signs [@buchholz2005]. No smaller constant holds for all $N$. Take $n = 1$ and $A_i = N^{-1/2}$. As $N \to \infty$, the left side tends to the moment of order $2p$ of an $N(0, 1)$ variable, which is $(2p - 1)!!$.
:::

::: solution exr:mci-families
The test of the package takes $100$ draws. For the Toeplitz family $\sigma = 3.317, 4.796, 6.856$, and for the full family $\sigma = \sqrt n$.

| $n$ | diagonal | Toeplitz | full | bound $\sqrt{2 \log(2n)}$ |
| --- | --- | --- | --- | --- |
| $8$ | $1$ | $1.56$ | $1.63$ | $2.35$ |
| $16$ | $1$ | $1.67$ | $1.78$ | $2.63$ |
| $32$ | $1$ | $1.80$ | $1.85$ | $2.88$ |

For the diagonal family the norm is $\sigma$ in every draw. So this family needs no logarithm for signs, though it needs one for Gaussian variables (@ex:mci-gaussian-diagonal). For the full family the ratio is bounded, by the proof of @ex:mci-gaussian-full with signs. The numbers for the Toeplitz family are close to those of the full family, and they cannot tell us if the ratio for the Toeplitz family is bounded for large $n$. It is not. The mean of the norm is of the order $\sqrt{n \log n}$ by a theorem of Mark Meckes [@meckes2007], and $\sigma \le \sqrt{2n}$.
:::

::: solution exr:mci-lean-congruence
The order says that $B - A$ is positive semidefinite. Mathlib has the congruence with $C$ on the left and the conjugate transpose on the right. For a real symmetric matrix this is $C$ again.

```lean
open scoped MatrixOrder

example {n : Type*} [Fintype n] (A B C : Matrix n n ℝ) (hC : C.IsSymm) (h : A ≤ B) :
    C * A * C ≤ C * B * C := by
  rw [Matrix.le_iff] at h ⊢
  have h1 := h.mul_mul_conjTranspose_same C
  rw [Matrix.conjTranspose_eq_transpose_of_trivial, hC.eq] at h1
  rwa [Matrix.mul_sub, Matrix.sub_mul] at h1
```
:::
