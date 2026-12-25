---
title: Solutions
---

## Check yourself

::: answer chk:aps-opening
1. $\Sigma = \frac12 \cdot 4 e_1 e_1^{\mathsf T} = 2 e_1 e_1^{\mathsf T}$. The mean is $e_1$, so the covariance matrix is $e_1 e_1^{\mathsf T}$.
2. At most $k$, since the range of $\Sigma$ is spanned by the $k$ values.
3. By @ex:aps-two-measurements the first vector needs $\lvert \beta \rvert < \lvert \alpha \rvert$. In the same way the second one needs $\lvert \alpha \rvert < \lvert \beta \rvert$.
:::

::: answer chk:aps-covariance
1. The number $\log 9$ comes from the $9^n$ points of the net. A factor $2$ of the constant $8$ comes from the passage from the net to the sphere.
2. A random sign has the $\psi_2$ norm $1/\sqrt{\log 2}$, and $X$ is isotropic. So the proof of @prop:rvd-product gives $K = \frac{4}{\sqrt{3 \log 2}} \le 2.78$.
3. Use $X$ in the place of $Z$. Then $\mathbb{E} \lVert \Sigma_N - \Sigma \rVert \le C K^2 (\sqrt{n/N} + n/N)$, with no factor $\lVert \Sigma \rVert$. So the error is not measured against $\Sigma$.
:::

::: answer chk:aps-general
1. @thm:aps-covariance, since the $\psi_2$ norm of $X$ has a bound that does not depend on $n$. It has no logarithm.
2. Here $XX^{\mathsf T} = vv^{\mathsf T} = \Sigma$, so the error is $0$. The bound has $K = 1$ and $r = 1$, and it is positive.
3. @cor:mci-expectation needs summands with the mean $0$. Also $\mathbb{E} Y^2 = \mathbb{E} (XX^{\mathsf T})^2 - \Sigma^2$ uses $\mathbb{E} XX^{\mathsf T} = \Sigma$.
:::

::: answer chk:aps-components
1. If $v_N$ is an eigenvector, so is $-v_N$. No rule selects one of them.
2. Then $\Sigma = I$ and $\gamma = 0$. Every unit vector is a first eigenvector of $\Sigma$, so $v_N$ estimates nothing.
3. Here $r \le k$. By Step 1 of its proof @eq:aps-covariance holds with $k$ in the place of $n$ too. The number $r$ can be much smaller than $k$, but its bound has $K^4$ in the place of $K^2$.
:::

::: answer chk:aps-recovery
1. $D_x = \{ h : h \le 0 \}$. One measurement $b = \alpha x$ with $\alpha \ne 0$ is enough, since its kernel is $\{0\}$.
2. @thm:gcp-escape is a statement for closed sets. If the kernel misses the larger cone, it misses $D_x$ too.
3. It says $w(T)^2 \le \frac54 n$. Every subset of the sphere has $w(T)^2 \le n$, and $n$ measurements determine $x$ without any program.
:::

::: answer chk:aps-isometry
1. The difference of two $s$-sparse vectors can have $2s$ nonzero coordinates, and $A$ must not send it to $0$. The proof also compares $h$ in $J$ with the next blocks.
2. The rows of $A_J$ are isotropic because two entries of a row have the covariance $0$, and @prop:rvd-product needs independent coordinates.
3. No. More than $m$ columns are linearly dependent, so there is a $2s$-sparse $x \ne 0$ with $Ax = 0$.
:::

::: answer chk:aps-noise
1. The bound is $C w(T)/\sqrt m$. In fact $\ker A = \{0\}$ almost surely, and $\Delta_A(T) = 0$.
2. For $m \le n/2$ the kernel contains a unit vector, so $\Delta_A(T) = 2$. The bound is of the order $\sqrt{n/m}$. It has the right order only if $m$ is a fixed part of $n$.
3. We know only $x \in T$. Then all points of $T$ in $x + \ker A$ agree with the data, and the term $w(T)/\sqrt m$ bounds their distances.
:::

::: answer chk:aps-low-rank
1. $n$, $\sqrt n$ and $1$.
2. For $D = \{ a e_1 : a \ge 0 \}$ we have $\Pi_D g = (g_1)_+ e_1$, and the mean of the square is $\frac12$.
3. No. The bound is $3r^2$ for $n_1 = n_2 = r$, and $r^2$ measurements determine every matrix.
:::

::: answer chk:aps-computing
1. In the first step $x = 0$ and $y = P(0) = 0$. It returns $0$, the right answer.
2. $x = 0$ and $y = P(0) = \frac{3}{10} (3, 1) = (0.9, 0.3)$, which is also the new $z$.
3. No, if it stopped with a small $\lvert y - x \rvert$. By @eq:aps-stopping $\lVert y \rVert_1$ is then nearly the least value, and the vector of the experiment is not the only point with such a small norm.
:::

## Exercises

::: solution exr:aps-halves
The trace is $2 - 2^{1-n}$ and the norm is $1$, so $r = 2 - 2^{1-n} < 2$. For every $n$ the bound is at most $C K^4 \big( \sqrt{2/N} + 2/N \big)$.
:::

::: solution exr:aps-accuracy
A ten times smaller error needs a hundred times more points, $N = 1{,}000{,}000$.
:::

::: solution exr:aps-corner
By @eq:aps-cone-l1 $D_x$ is the half-plane $h_1 + h_2 \le 0$. The kernel of a $1 \times 2$ matrix contains a line through $0$, and each such line has nonzero points in a half-plane that is bounded by a line through $0$. So no such matrix recovers $(1, 1)$.
:::

::: solution exr:aps-dependent
There is $h \ne 0$ with $Ah = 0$ and at most $2s$ nonzero coordinates. Write $h = p - q$ with $s$-sparse vectors $p$ and $q$, for example so that $p$ and $-q$ are two parts of $h$ with disjoint supports. Then $Ap = Aq$ and $p \ne q$, so no method can tell $p$ from $q$. If $m < 2s$, then any $2s$ columns are dependent.
:::

::: solution exr:aps-unknown-mean
1. Put $Y_i = X_i - \mu$ and $\bar Y = \bar X - \mu$. Then $\frac1N \sum_i (Y_i - \bar Y)(Y_i - \bar Y)^{\mathsf T} = \frac1N \sum_i Y_i Y_i^{\mathsf T} - \bar Y \bar Y^{\mathsf T}$, because $\frac1N \sum_i Y_i = \bar Y$.
2. The norm of $\bar Y \bar Y^{\mathsf T}$ is $\lvert \bar Y \rvert^2$, with the mean $\frac1N \mathbb{E} \lvert Y_1 \rvert^2 = \frac1N \operatorname{tr} \Sigma \le \frac nN \lVert \Sigma \rVert$. The first matrix of part 1 is $\Sigma_N$ for $X - \mu$. If $\Sigma \ne 0$, then $K \ge 1$, so the new term is at most the second term of @eq:aps-covariance with $C = 1$. Hence $C + 1$ is enough.
3. $\mathbb{E} \bar Y \bar Y^{\mathsf T} = \frac1N \Sigma$, so $\mathbb{E} \hat\Sigma = \frac{N-1}N \Sigma$. The factor is $\frac1{N-1}$, for $N \ge 2$.
:::

::: solution exr:aps-kernel
*A solution exists.* The set of the $z$ with $Az = Ax$ and $f(z) \le f(x)$ contains $x$. It is closed, since $f$ is continuous, and bounded, since $f(z) \ge c \lvert z \rvert$ with some $c > 0$. So $f$ has a least value on it, and this is the least value on $x + \ker A$.

*Uniqueness.* Let $z \ne x$ be another solution, and let $h = z - x$. Then $Ah = 0$ and $f(x + h) \le f(x)$, so $h \in \ker A \cap D_x$ and $h \ne 0$. For the other direction let $h \ne 0$ be in $\ker A \cap D_x$. There is $\tau > 0$ with $f(x + \tau h) \le f(x)$. The point $x + \tau h$ satisfies $Az = Ax$, and it is not $x$. So $x$ is not the only solution.
:::

::: solution exr:aps-supports
From $\delta \le 1$ we get $m \ge s$. Let $\tau = \sqrt{2s \log(en/s)} + u$. For a set $J$ of $s$ columns @thm:gcp-gaussian-matrix says that the singular values of $\frac1{\sqrt m} A_J$ lie between $1 - \delta$ and $1 + \delta$, up to a probability of $2 e^{-\tau^2/2}$. Here $\tau^2 \ge 2s \log(en/s) + u^2$. There are at most $(en/s)^s$ sets $J$, so the union bound gives
$$ 2 \Big( \frac{en}s \Big)^s e^{-\tau^2/2} \le 2 e^{-u^2/2} . $$

For $n = 1{,}000$ and $s = 30$ the bracket is $21.92 + u$, and $\delta = \frac16$ needs $m \ge 36 \, (21.92 + u)^2$. This is more than $17{,}000$ for $u = 0$, where the probability says nothing, and more than $22{,}000$ for $u = 3$.
:::

::: solution exr:aps-few-samples
1. By @cor:man-weyl the smallest eigenvalue of $\Sigma_N$ is at least $\lambda_n - \lVert \Sigma_N - \Sigma \rVert > 0$. So $\Sigma_N$ has the rank $n$. Its rank is at most $N$, so $N \ge n$.
2. The matrix $S = \Sigma^{-1/2} \Sigma_N \Sigma^{-1/2}$ has a rank of at most $N < n$. So $Sx = 0$ for a unit vector $x$, and $\lvert (S - I) x \rvert = 1$.
:::

::: solution exr:aps-components
Use @thm:rmn-davis-kahan with $S = \Sigma$, $T = \Sigma_N$ and $k = 1$. The distance of $\lambda_1$ to the other eigenvalues is $\lambda_1 - \lambda_2 = \gamma$, and the second bound of @eq:rmn-davis-kahan is @eq:aps-components. The right side does not depend on the choice of $v_N$. The largest left side is a random variable, by the argument with a subsequence as at the start of the proof of @thm:aps-section. Take the mean and use @eq:aps-covariance.

In the example $S - \Sigma = \operatorname{diag}(-\gamma, \gamma)$ has the norm $\gamma$. The first eigenvectors are $\pm e_1$ and $\pm e_2$, at the distance $\sqrt2$. So an error of the size of the gap can turn the first component by a right angle.
:::

::: solution exr:aps-width
1. The density of $\lvert g_1 \rvert$ is $\frac2{\sqrt{2\pi}} e^{-u^2/2}$ for $u > 0$. Put $u = \tau + v$ and use $(\tau + v)^2 = \tau^2 + 2\tau v + v^2$.
2. With $q = \tau^2/2 \ge 0$ we have $1 - \frac sn = 1 - e^{-q} \le \min(1, q) \le \sqrt q$. The function $a e^{-a}$ has the maximum $\frac1e$ at $a = 1$; put $a = \tau v$.
3. By $e^{-\tau^2/2} = \frac sn$ and parts 1 and 2
$$ (n - s) \, \mathbb{E} ( \lvert g_1 \rvert - \tau )_+^2 \le s \cdot \frac{\tau}{\sqrt2} \cdot \frac2{\sqrt{2\pi}} \int_0^\infty v^2 e^{-\tau v - v^2/2} \, dv \le \frac s{e \sqrt\pi} \int_0^\infty v e^{-v^2/2} \, dv = \frac s{e \sqrt\pi} < \frac s4 . $$
Also $s(1 + \tau^2) = s + 2s \log(n/s)$. The sum is less than the right side of @eq:aps-descent-width.
:::

::: solution exr:aps-lower
1. The vector $x = X_1/\lvert X_1 \rvert$ is independent of $X_2, \ldots, X_N$. So
$$ \mathbb{E} L \ge \mathbb{E} \langle (\Sigma_N - I) x, x \rangle = \frac1N \mathbb{E} \lvert X_1 \rvert^2 + \frac1N \sum_{i=2}^N \mathbb{E} \langle X_i, x \rangle^2 - 1 = \frac{n + (N - 1)}N - 1 = \frac{n-1}N . $$
2. Let $z_j \in \mathbb{R}^N$ be the vector of the $j$-th coordinates of the sample. The $z_j$ are independent standard Gaussian vectors, and the first column of $\Sigma_N - I$ has the entries $\frac1N \langle z_1, z_j \rangle$ for $j \ge 2$. For a fixed $z_1$ these are $\frac1N \lvert z_1 \rvert$ times the coordinates of a standard Gaussian vector in $\mathbb{R}^{n-1}$. So $\mathbb{E} L \ge \frac1N a_N a_{n-1}$, and $a_k \ge \sqrt{2k/\pi}$ as in the proof of @thm:aps-section.
3. Let $W = \sum_i (X_i^2 - 1)$. The summands have the second moment $2$ and the fourth moment $60$. So $\mathbb{E} W^2 = 2N$ and $\mathbb{E} W^4 = 60N + 12N(N - 1) \le 60N^2$. Hölder's inequality gives $\mathbb{E} W^2 \le (\mathbb{E} \lvert W \rvert)^{2/3} (\mathbb{E} W^4)^{1/3}$. Hence
$$ \mathbb{E} L = \frac1N \mathbb{E} \lvert W \rvert \ge \frac{(2N)^{3/2}}{N \sqrt{60} \, N} \ge \frac{0.36}{\sqrt N} . $$

*The proposition.* For $n \ge 2$ we have $n - 1 \ge \frac n2$. The mean of the two bounds gives $\mathbb{E} L \ge \frac{n}{4N} + 0.22 \sqrt{n/N}$. For $n = 1$ we have $\frac1N \le \frac1{\sqrt N}$, and part 3 gives the claim with $0.18$. So $c = 0.18$ is enough.
:::

::: solution exr:aps-low-rank
1. Let $Y = UV^{\mathsf T} + W$. For $p \in \mathbb{R}^{n_2}$ the vectors $UV^{\mathsf T} p$ and $Wp = W(I - VV^{\mathsf T}) p$ are orthogonal. So $\lvert Yp \rvert^2 \le \lvert V^{\mathsf T} p \rvert^2 + \lvert (I - VV^{\mathsf T}) p \rvert^2 = \lvert p \rvert^2$, and $\lVert Y \rVert \le 1$. From $U^{\mathsf T} W = 0$ we get $\langle W, X \rangle = 0$ and $\langle Y, X \rangle = \sum_k \sigma_k = \lVert X \rVert_*$. If $\lVert X + \tau H \rVert_* \le \lVert X \rVert_*$ with $\tau > 0$, then by @eq:aps-nuclear
$$ \lVert X \rVert_* \ge \langle Y, X + \tau H \rangle = \lVert X \rVert_* + \tau \langle Y, H \rangle . $$
So $\langle Y, H \rangle \le 0$, and this also holds for limits of such $H$.
2. The map $G \mapsto G_\perp$ is the orthogonal projection on the space of the matrices $W$ with $U^{\mathsf T} W = 0$ and $WV = 0$. This space has the dimension $(n_1 - r)(n_2 - r)$. The two orthogonal parts of a standard Gaussian vector are independent, and $G_1$ is standard Gaussian in a space of the dimension $n_1 n_2 - (n_1 - r)(n_2 - r) = r(n_1 + n_2 - r)$.
3. By part 1 $\langle Z, H \rangle \le 0$ for $H \in T$: take $W = G_\perp/\tau$ if $\tau > 0$, and $Z = 0$ if $\tau = 0$. So $\langle G, H \rangle \le \langle G - Z, H \rangle \le \lVert G_1 - \tau UV^{\mathsf T} \rVert_F$. Since $G_1$ has the mean $0$ and is independent of $\tau$,
$$ w(T)^2 \le \mathbb{E} \lVert G_1 \rVert_F^2 + \mathbb{E} \tau^2 \lVert UV^{\mathsf T} \rVert_F^2 = r (n_1 + n_2 - r) + r \, \mathbb{E} \tau^2 . $$
If $r = n_1$ or $r = n_2$, then $\tau = 0$. Otherwise $\tau$ is the norm of an $(n_1 - r) \times (n_2 - r)$ Gaussian matrix, a $1$-Lipschitz function. By @thm:gcp-gaussian-matrix and @thm:lsi-poincare
$$ \mathbb{E} \tau^2 \le \big( \sqrt{n_1 - r} + \sqrt{n_2 - r} \big)^2 + 1 \le 2 (n_1 + n_2 - 2r) + 1 . $$
The sum is at most $r \, (3(n_1 + n_2) - 5r + 1)$, and $1 \le 2r$ gives @eq:aps-low-rank.
:::

::: solution exr:aps-coupons
Let $M$ be the number of the $j$ with $N_j = 0$. From $\log(1 - \frac1n) \ge -\frac1{n-1}$ and $N \le \frac12 n \log n$
$$ \mathbb{E} M = n \Big( 1 - \frac1n \Big)^N \ge n \exp\Big( - \frac{n \log n}{2(n-1)} \Big) = n^{\frac{n-2}{2(n-1)}} \ge 10^{4/9} > 2.78 , $$
since the exponent and the base grow with $n$. The variance of $M$ is at most the mean (@ex:rmn-coupon). By Chebyshev's inequality $\mathbb{P}(M = 0) \le 1/\mathbb{E} M \le 0.36$. If $M \ge 1$, the error is at least $1$. So the mean of the error is at least $0.64$.
:::

::: solution exr:aps-noise
Let $a = a_m$ and $w = w(T)$. If $\rho = 0$, then $w = 0$ and $\eta = 0$, so $T$ is one point and $x = z$. Let $\rho > 0$. If $V$ is empty, then $\lvert x - z \rvert < \rho$ for all $x, z \in T$. If $V$ is not empty, then $w(V) \le 2w/\rho$ as in the proof of @thm:aps-section.

The function $F(A) = \min_{v \in V} \lvert Av \rvert$ is $1$-Lipschitz on $\mathbb{R}^{mn}$, and $\mathbb{E} F(A) \ge a - 2w/\rho$ by @eq:gcp-escape-mean. By @thm:lsi-herbst, with a probability of at least $1 - e^{-a^2/8}$,
$$ F(A) > \mathbb{E} F(A) - \frac a2 \ge \frac a2 - \frac{2w}\rho = \frac{a\rho - 4w}{2\rho} = \frac{2 \eta \sqrt m}\rho . $$
Let $A$ satisfy this, and let $x$, $z$ and $b$ be as in the corollary, with $h = x - z$. Then $\lvert Ah \rvert \le 2\eta \sqrt m$. If $\lvert h \rvert \ge \rho$, then $\lvert Ah \rvert \ge \rho F(A) > 2\eta \sqrt m$, which is false. So $\lvert h \rvert < \rho$.

From $a \ge \sqrt{2m/\pi}$ we get $\rho \le 4 \sqrt{\frac\pi2} \, \big( \frac w{\sqrt m} + \eta \big)$, where the factor is less than $5.02$, and $a^2/8 \ge \frac m{4\pi} \ge \frac m{13}$.
:::

::: solution exr:aps-one-bit
Let $\gamma_i = \langle A_i, x \rangle$. These are independent $N(0, 1)$ variables, and the $A_i'$ are independent of all $\gamma_i$.

1. $b_i A_i = \lvert \gamma_i \rvert x + b_i A_i'$ almost surely. The mean is $\sqrt{2/\pi} \, x + \mathbb{E} b_i \, \mathbb{E} A_i' = \sqrt{2/\pi} \, x$.
2. $0 \le \langle z, \hat x - x \rangle = \langle z - x, \hat x - x \rangle + \langle x, \hat x - x \rangle$. The last term is $-\frac12 \lvert \hat x - x \rvert^2$, because both points are unit vectors.
3. For fixed values of the $\gamma_i$ the $b_i$ are fixed signs, and the vectors $b_i A_i'$ are independent standard Gaussian vectors in $x^\perp$. So is their sum divided by $\sqrt m$.
4. Let $g'$ be the vector of part 3, and $\xi = \sqrt{\frac\pi2} \frac1m \sum_i \lvert \gamma_i \rvert - 1$. Then $z - x = \xi x + \sqrt{\frac\pi{2m}} \, g'$. The variance of $\xi$ is $\frac\pi{2m} (1 - \frac2\pi)$, so $\mathbb{E} \lvert \xi \rvert \le \sqrt{(\frac\pi2 - 1)/m}$. Also $\lvert \langle x, \hat x - x \rangle \rvert = \frac12 \lvert \hat x - x \rvert^2 \le \lvert \hat x - x \rvert \le \Delta(T) \le \sqrt{2\pi} \, w(T)$. The variable $\sup_{p \in T} \langle g', p - x \rangle = \sup_{p \in T} \langle g', p \rangle$ has as its mean the width of the projection of $T$ on $x^\perp$, which is at most $w(T)$ (@prop:gcp-width). By part 2 the mean is at most
$$ 2 \Big( \sqrt{\tfrac\pi2 - 1} \cdot \sqrt{2\pi} + \sqrt{\tfrac\pi2} \Big) \frac{w(T)}{\sqrt m} \le \frac{6.3 \, w(T)}{\sqrt m} . $$
:::

::: solution exr:aps-four-moments
1. $u^2 - \psi(u)$ is $0$ for $\lvert u \rvert \le R$ and at most $u^2 \le u^4/R^2$ otherwise. So $\mathbb{E} \psi(\langle X, x \rangle) \ge 1 - L/R^2$. The slope of $\psi$ is at most $2R$.
2. Let $X_i'$ be the copy. By Jensen's inequality $\mathbb{E} D \le \frac1N \mathbb{E} \sup_x \sum_i ( \psi(\langle X_i', x \rangle) - \psi(\langle X_i, x \rangle) )$. The summands are independent and symmetric, so we can give them independent random signs $\varepsilon_i$. The supremum splits into two with the same mean, and $\mathbb{E} D \le \frac2N \mathbb{E} \sup_x \sum_i \varepsilon_i \psi(\langle X_i, x \rangle)$. Now $g_i$ has the law of $\varepsilon_i \lvert g_i' \rvert$ with an independent $N(0, 1)$ variable $g_i'$, and $\mathbb{E} \lvert g_i' \rvert = \sqrt{2/\pi}$. Jensen's inequality for the $g_i'$ gives the factor $\sqrt{\pi/2}$.
3. Fix the sample. For two unit vectors $x$ and $y$ the squared distance of the process is $\sum_i ( \psi(\langle X_i, x \rangle) - \psi(\langle X_i, y \rangle) )^2 \le 4R^2 \sum_i \langle X_i, x - y \rangle^2$. The right side belongs to the process $2R \sum_i g_i \langle X_i, x \rangle$, whose supremum is $2R \, \lvert \sum_i g_i X_i \rvert$. By @thm:gcp-sudakov-fernique and $\mathbb{E} \lvert \sum_i g_i X_i \rvert^2 = Nn$
$$ \mathbb{E} D \le \frac2N \sqrt{\frac\pi2} \cdot 2R \sqrt{Nn} = 4R \sqrt{\frac{\pi n}{2N}} . $$
Since $u^2 \ge \psi(u)$, $\lambda_{\min}(\Sigma_N) \ge 1 - \frac L{R^2} - D$. For $R = 2\sqrt L$ the mean is at least $\frac34 - 8 \sqrt{\frac{\pi L n}{2N}}$. This is at least $\frac12$ for $N \ge 512 \pi L n$, and $512 \pi < 1{,}609$.
:::

::: solution exr:aps-table
The test of the package has these counts, with a new seed for each pair $(s, m)$ and at most $1{,}000$ steps.

| $m$ | $10$ | $20$ | $30$ | $40$ | $50$ | $60$ | $70$ | $80$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $s = 5$ | $0$ | $2$ | $16$ | $20$ | $20$ | $20$ | $20$ | $20$ |
| $s = 10$ | $0$ | $0$ | $0$ | $11$ | $19$ | $20$ | $20$ | $20$ |
| $s = 20$ | $0$ | $0$ | $0$ | $0$ | $0$ | $3$ | $16$ | $20$ |

For $m = 90$ to $120$ all counts are $20$. The first $m$ with at least $10$ successes is $30$, $40$ and $70$, and the first $m$ with $20$ successes is $40$, $60$ and $80$. The formula gives $43.1$, $72.4$ and $117.1$. In these runs all vectors were found with fewer measurements than the formula. The change is near the best bounds $24.6$, $40.8$ and $65.8$ of @eq:aps-width-tau.
:::

::: solution exr:aps-lean-unique
Use the hypothesis for $h = z - x$. Its image is $Az - Ax = 0$, and `simpa` turns $x_i + (z_i - x_i)$ into $z_i$.

```lean
example {m n : ℕ} (A : Matrix (Fin m) (Fin n) ℝ) (x : Fin n → ℝ)
    (hx : ∀ h : Fin n → ℝ, A.mulVec h = 0 → h ≠ 0 →
      ∑ i, |x i| < ∑ i, |x i + h i|)
    (z : Fin n → ℝ) (hz : A.mulVec z = A.mulVec x) (hne : z ≠ x) :
    ∑ i, |x i| < ∑ i, |z i| := by
  have h := hx (z - x) (by rw [Matrix.mulVec_sub, hz, sub_self])
    (sub_ne_zero.2 hne)
  simpa using h
```
:::
