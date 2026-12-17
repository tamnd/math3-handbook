---
title: Solutions
---

## Check yourself

::: answer chk:cond-opening
1. For $\delta = 1$, $\kappa_\infty(A) = (2 + 1)^2/1 = 9$. The right side $b = (2, 3)$ gives $x = (1, 1)$, and $b = (2, 4)$ gives $x = (0, 2)$.
2. $(2 + \delta)^2 \le 10 \delta$ means $\delta^2 - 6\delta + 4 \le 0$, so $3 - \sqrt5 \le \delta \le 3 + \sqrt5$, about $0.76 \le \delta \le 5.24$.
3. The stored data have relative errors up to $u \approx 1.1 \cdot 10^{-16}$, and $\kappa_\infty(A) u \approx 1.1 \cdot 10^{-4}$. So a method can promise about 4 correct digits, and no method can promise more.
:::

::: answer chk:cond-vector-norms
1. $\lVert x \rVert_1 = 5$, $\lVert x \rVert_2 = 3$, $\lVert x \rVert_4 = 33^{1/4} \approx 2.397$ and $\lVert x \rVert_\infty = 2$.
2. For the 1-norm, $y = (1, -1, 1)$: $\lVert y \rVert_\infty = 1$ and $y^{\mathsf T} x = 5$. For the $\infty$-norm, $y = (0, -1, 0)$ or $y = (0, 0, 1)$, or any $(0, -t, 1 - t)$ with $0 \le t \le 1$: $\lVert y \rVert_1 = 1$ and $y^{\mathsf T} x = 2$.
3. The norm depends only on $|x_1|$ and $|x_2|$, so it is absolute. Its unit ball is the diamond with the corners $(\pm\frac12, 0)$ and $(0, \pm 1)$, and the largest value of $|y_1 x_1 + y_2 x_2|$ on it is at a corner. So the dual norm is $\max(|y_1|/2, |y_2|)$.
:::

::: answer chk:cond-matrix-norms
1. $\lVert A \rVert_1 = 4$, $\lVert A \rVert_\infty = 3$ and $\lVert A \rVert_F = \sqrt{14}$. The matrix $A^{\mathsf T} A$ has the rows $(4, -2)$ and $(-2, 10)$, so $\lVert A \rVert_2^2 = 7 + \sqrt{13} \approx 10.6 \le 12$.
2. By @lem:cond-rank-one, with the dual of the 1-norm being the $\infty$-norm, $\lVert ab^{\mathsf T} \rVert_1 = \lVert a \rVert_1 \lVert b \rVert_\infty = 3 \cdot 3 = 9$.
3. $\lVert A \rVert_{S_1} = 7$, $\lVert A \rVert_{S_2} = 5$ and $\lVert A \rVert_{S_\infty} = 4$.
:::

::: answer chk:cond-problems
1. $A^{-1}$ has the rows $(-2, 1)$ and $(\frac32, -\frac12)$. So $\lVert A \rVert_1 = 6$, $\lVert A^{-1} \rVert_1 = \frac72$ and $\kappa_1(A) = 21$, the same as $\kappa_\infty(A)$.
2. $\lVert A^{-1} \rVert_\infty = 10^6$. At $b = (1, 0)$, $A^{-1} b = (1, 0)$ and the condition number is $10^6 \cdot 1/1 = 10^6$. At $b = (0, 1)$, $A^{-1} b = (0, 10^6)$ and it is $10^6 \cdot 1/10^6 = 1$.
3. $\varepsilon \kappa(A) = 10^{-4}$, so the second bound gives $2 \cdot 10^{-4}/(1 - 10^{-4}) \approx 2.0002 \cdot 10^{-4}$.
:::

::: answer chk:cond-distance
1. The smallest singular value is $0.01$, so the distance is $0.01$, and $\operatorname{diag}(3, 0)$ is a nearest singular matrix.
2. $A^{-1}$ has the rows $(2, -1)$ and $(-1, 1)$, so $\lVert A^{-1} \rVert_\infty = 3$ and $\operatorname{dist}_\infty(A) = \frac13$.
3. No. The relative distance to a singular matrix is $10^{-20}$, far below $u \approx 1.1 \cdot 10^{-16}$. Rounding the entries can already make the stored matrix singular or not, so the data do not decide the question.
:::

::: answer chk:cond-componentwise
1. $|A^{-1}| \, |A| = I$, so $\operatorname{cond}(A) = 1$, while $\kappa_\infty(A) = 10^8$. A diagonal system is solved with full accuracy entry by entry.
2. $|A^{-1}| \, |A|$ has the rows $(5, 8)$ and $(3, 5)$, so $|A^{-1}| \, |A| \, |x| = (5, 3)$ and $\operatorname{cond}(A, x) = 5$.
3. The row sums of $|A|$ are 3 and 7, so $D = \operatorname{diag}(\frac13, \frac17)$. Then $\lVert DA \rVert_\infty = 1$, and $(DA)^{-1} = A^{-1} D^{-1}$ has the rows $(-6, 7)$ and $(\frac92, -\frac72)$, with $\lVert (DA)^{-1} \rVert_\infty = 13$.
:::

::: answer chk:cond-pictures
1. $x = H_2^{-1}(1, 0) = (4, -6)$ and $x = H_2^{-1}(1, 1) = (-2, 6)$.
2. $\kappa_\infty(H_8) u \approx 3.8 \cdot 10^{-6}$, so the rule of thumb promises about 5 correct digits. The test `TestHilbertSolve` of the package `norms` finds the error $4.2 \cdot 10^{-7}$, a little better.
3. $V$ has the rows $(1, 0)$ and $(1, 1)$, and $V^{-1}$ has the rows $(1, 0)$ and $(-1, 1)$. So $\kappa_\infty(V) = 2 \cdot 2 = 4$.
:::

## Exercises

::: solution exr:cond-norms-by-hand
1. $\lVert x \rVert_1 = 11$, $\lVert x \rVert_2 = \sqrt{49} = 7$ and $\lVert x \rVert_\infty = 6$.
2. For the 1-norm, $y = (1, -1, 1)$, with $\lVert y \rVert_\infty = 1$ and $y^{\mathsf T} x = 11$. For the 2-norm, $y = x/7$, with $y^{\mathsf T} x = 49/7 = 7$. For the $\infty$-norm, $y = (0, -1, 0)$, with $\lVert y \rVert_1 = 1$ and $y^{\mathsf T} x = 6$.
3. For the 1-norm, $y^{\mathsf T} x = \sum_i y_i x_i = \sum_i |x_i|$ with $|y_i| \le 1$ forces $y_i = \operatorname{sign} x_i$ wherever $x_i \ne 0$, and here no entry is 0. For the $\infty$-norm, $|y^{\mathsf T} x| \le 6 \sum_i |y_i|$, with equality only if $y$ is zero where $|x_i| < 6$, so $y = (0, -1, 0)$. For the 2-norm, equality in the Cauchy-Schwarz inequality forces $y$ to be a multiple of $x$. With $x = (0, -6, 3)$, every $y = (s, -1, 1)$ with $|s| \le 1$ is a dual vector for the 1-norm. With $x = (2, -6, 6)$, every $y = (0, -t, 1 - t)$ with $0 \le t \le 1$ is a dual vector for the $\infty$-norm.
:::

::: solution exr:cond-kappa-by-hand
1. $\det A = 1$ and $A^{-1}$ has the rows $(1, -1)$ and $(-1, 2)$. All four norms $\lVert A \rVert_1$, $\lVert A \rVert_\infty$, $\lVert A^{-1} \rVert_1$ and $\lVert A^{-1} \rVert_\infty$ are 3, so $\kappa_1(A) = \kappa_\infty(A) = 9$.
2. The eigenvalues are the roots of $\lambda^2 - 3\lambda + 1$, that is $(3 \pm \sqrt5)/2$. For a symmetric positive definite matrix they are the singular values, so $\kappa_2(A) = (3 + \sqrt5)/(3 - \sqrt5) = (3 + \sqrt5)^2/4 = (7 + 3\sqrt5)/2 \approx 6.854$.
3. @eq:cond-two-norm-bound gives $\lVert A \rVert_2 \le \sqrt{3 \cdot 3} = 3$ and the same for $A^{-1}$, so $\kappa_2(A) \le 9 = \kappa_\infty(A)$. The test `TestExerciseNumbers` checks these numbers.
:::

::: solution exr:cond-skeel-by-hand
1. $|A^{-1}| \, |A|$ has the rows $(3, 2)$ and $(4, 3)$, so $\operatorname{cond}(A) = 7 < 9 = \kappa_\infty(A)$.
2. For $x = (1, 0)$, $|A^{-1}| \, |A| \, |x| = (3, 4)$ and $\operatorname{cond}(A, x) = 4$. For $x = (1, -1)$, $|x| = (1, 1)$ gives $(5, 7)$ and $\operatorname{cond}(A, x) = 7$.
3. The row sums of $|A|$ are 3 and 2, so $D = \operatorname{diag}(\frac13, \frac12)$. Then $DA$ has the rows $(\frac23, \frac13)$ and $(\frac12, \frac12)$, with $\lVert DA \rVert_\infty = 1$, and $(DA)^{-1} = A^{-1} D^{-1}$ has the rows $(3, -2)$ and $(-3, 4)$, with norm 7.
:::

::: solution exr:cond-distance-by-hand
1. $\lVert A^{-1} \rVert_\infty = 3$, so $\operatorname{dist}(A) = \frac13$.
2. Take $w = (-1, 1)$, with $\lVert w \rVert_\infty = 1$. Then $x = A^{-1} w = (-2, 3)$ has $\lVert x \rVert_\infty = 3 = \lVert A^{-1} \rVert_\infty$. A dual vector of $x$ is $y = (0, 1)$. So $\Delta A = -w y^{\mathsf T}/3$ has the rows $(0, \frac13)$ and $(0, -\frac13)$, and $A + \Delta A$ has the rows $(2, \frac43)$ and $(1, \frac23)$. Its determinant is $\frac43 - \frac43 = 0$, and $(A + \Delta A) x = 0$.
3. In the 2-norm the distance is the smallest singular value $(3 - \sqrt5)/2 \approx 0.382$. It is a little larger than $\frac13$, and the two distances differ at most by the factor $\sqrt2$ by @eq:cond-two-norm-bound.
:::

::: solution exr:cond-norm-equivalence
1. $\lVert x \rVert_1^2 = \sum_{i, j} |x_i| \, |x_j| \ge \sum_i |x_i|^2 = \lVert x \rVert_2^2$, with equality when at most one entry is not 0. By the Cauchy-Schwarz inequality, $\sum_i 1 \cdot |x_i| \le \sqrt n \, \lVert x \rVert_2$, with equality when all $|x_i|$ are equal.
2. $\lVert Ax \rVert_1 \le \sqrt n \, \lVert Ax \rVert_2 \le \sqrt n \, \lVert A \rVert_2 \lVert x \rVert_2 \le \sqrt n \, \lVert A \rVert_2 \lVert x \rVert_1$ gives the upper bound. $\lVert Ax \rVert_2 \le \lVert Ax \rVert_1 \le \lVert A \rVert_1 \lVert x \rVert_1 \le \sqrt n \, \lVert A \rVert_1 \lVert x \rVert_2$ gives the lower bound.
3. Apply part 2 to $A$ and to $A^{-1}$ and multiply: $\kappa_2(A)/n \le \kappa_1(A) \le n \kappa_2(A)$. @eq:cond-two-norm-bound with $m = n$ gives $\kappa_\infty(A)/n \le \kappa_2(A) \le n \kappa_\infty(A)$ in the same way. Together, $\kappa_1(A)$ and $\kappa_\infty(A)$ differ at most by the factor $n^2$.
:::

::: solution exr:cond-weighted-dual
1. $\lVert Wx \rVert_p = 0$ gives $Wx = 0$, so $x = 0$, since $W$ is invertible. Homogeneity and the triangle inequality come from those of the $p$-norm, because $W$ is linear.
2. $|y^* x| = |(W^{-*} y)^* (Wx)| \le \lVert W^{-*} y \rVert_q \lVert Wx \rVert_p$ by @thm:cond-holder, so $\lVert y \rVert_{W, D} \le \lVert W^{-*} y \rVert_q$. The theorem with $p$ and $q$ exchanged gives a vector $z \ne 0$ with $|(W^{-*} y)^* z| = \lVert W^{-*} y \rVert_q \lVert z \rVert_p$, and $x = W^{-1} z$ reaches the bound.
3. The norm is $\lVert Wx \rVert_\infty$ with $W$ the matrix with rows $(1, 1)$ and $(1, -1)$. Since $W^{\mathsf T} = W$ and $W^2 = 2I$, $W^{-*} = W/2$, and the dual norm is $(|y_1 + y_2| + |y_1 - y_2|)/2 = \max(|y_1|, |y_2|)$. This is clear, since $\max(|x_1 + x_2|, |x_1 - x_2|) = |x_1| + |x_2|$: the norm is the 1-norm, and its dual is the $\infty$-norm.
:::

::: solution exr:cond-dual-one-inf
1. $|y^* x| \le \sum_i |y_i| \, |x_i| \le \max_i |y_i| \, \lVert x \rVert_1$, so the dual norm is at most $\lVert y \rVert_\infty$. If $|y_k|$ is the largest, then $x = e_k$ gives $|y^* x| = |y_k|$ and $\lVert x \rVert_1 = 1$.
2. $|y^* x| \le \lVert x \rVert_\infty \sum_i |y_i|$. The vector with $x_i = y_i/|y_i|$, and $x_i = 0$ where $y_i = 0$, has $\lVert x \rVert_\infty = 1$ for $y \ne 0$ and $y^* x = \sum_i \bar y_i y_i/|y_i| = \lVert y \rVert_1$.
3. Take the 1-norm on both spaces in @lem:cond-rank-one. The dual of the 1-norm is the $\infty$-norm by part 1, so $\lVert ab^* \rVert_1 = \lVert a \rVert_1 \lVert b \rVert_\infty$.
:::

::: solution exr:cond-frobenius
1. Every operator norm has $\lVert I \rVert = \max_{x \ne 0} \lVert x \rVert/\lVert x \rVert = 1$, while $\lVert I \rVert_F = \sqrt n > 1$ for $n \ge 2$.
2. By the Cauchy-Schwarz inequality, $|(AB)_{ij}|^2 = |\sum_k a_{ik} b_{kj}|^2 \le \sum_k |a_{ik}|^2 \sum_k |b_{kj}|^2$. Sum over $i$ and $j$: $\lVert AB \rVert_F^2 \le \lVert A \rVert_F^2 \lVert B \rVert_F^2$.
3. Let $b_j$ be the columns of $B$. Then $\lVert AB \rVert_F^2 = \sum_j \lVert A b_j \rVert_2^2 \le \lVert A \rVert_2^2 \sum_j \lVert b_j \rVert_2^2 = \lVert A \rVert_2^2 \lVert B \rVert_F^2$. Since $\lVert A \rVert_2 \le \lVert A \rVert_F$ by @eq:cond-two-frobenius, this is sharper than part 2.
:::

::: solution exr:cond-kappa-two
1. $\lVert A \rVert_2 = \sigma_1$ by @thm:norm-sigma. From $A = U \Sigma V^*$, $A^{-1} = V \Sigma^{-1} U^*$ has the singular values $1/\sigma_i$, so $\lVert A^{-1} \rVert_2 = 1/\sigma_n$. The matrix $UAV$ has the same singular values as $A$.
2. $A^* A = V \Sigma^2 V^*$ is an SVD with the singular values $\sigma_i^2$, so $\kappa_2(A^* A) = \sigma_1^2/\sigma_n^2$.
3. $\sigma_1^2$ and $\sigma_2^2$ are the roots of $t^2 - 30t + 4$, that is $15 \pm \sqrt{221}$. So $\sigma_1 \approx 5.4650$, $\sigma_2 \approx 0.36597$, $\kappa_2(A) \approx 14.933$ and $\kappa_2(A^* A) = (15 + \sqrt{221})^2/4 \approx 222.996$. The test `TestExerciseNumbers` checks them.
:::

::: solution exr:cond-schatten-two
1. $\sum_i \sigma_i^2 = \operatorname{tr}(A^* A) = \lVert A \rVert_F^2$ gives $p = 2$. $\lVert A \rVert_{S_\infty} = \sigma_1 = \lVert A \rVert_2$ by @thm:norm-sigma. The Ky Fan $\nu$-norm sums all singular values, as $\lVert A \rVert_{S_1}$ does.
2. $(\sigma_1 + \sigma_2)^2 = \sigma_1^2 + \sigma_2^2 + 2 \sigma_1 \sigma_2$, and $\sigma_1 \sigma_2 = |\det \Sigma| = |\det A|$, since $|\det U| = |\det V| = 1$.
3. $\lVert A \rVert_F^2 = 30$ and $|\det A| = 2$, so $\lVert A \rVert_{S_1} = \sqrt{34} \approx 5.831$, $\lVert A \rVert_{S_2} = \sqrt{30} \approx 5.477$ and $\lVert A \rVert_{S_\infty} \approx 5.465$. The order holds, as in @fig:cond-schatten.
:::

::: solution exr:cond-column-scaling
1. $(A D_t)^{-1} = D_t^{-1} A^{-1}$, so $|(A D_t)^{-1}| \, |A D_t| = D_t^{-1} M D_t$ with $M = |A^{-1}| \, |A|$, the matrix with the rows $(3, 2)$ and $(4, 3)$ of @exr:cond-skeel-by-hand. The rows of $D_t^{-1} M D_t$ are $(3, 2t)$ and $(4/t, 3)$, with the sums $3 + 2t$ and $3 + 4/t$.
2. The first sum tends to infinity as $t \to \infty$ and the second as $t \to 0$. The first grows and the second falls, so the largest of the two is smallest where they are equal, at $2t = 4/t$, that is $t = \sqrt2$, with the value $3 + 2\sqrt2$.
3. With $x = D_t z$, the system $A D_t z = b$ has the solution $z = D_t^{-1} x$, the vector $x$ in the new units. Then $\operatorname{cond}(A D_t, z)$ is $\lVert D_t^{-1} |A^{-1}| \, |A| \, |x| \rVert_\infty / \lVert D_t^{-1} x \rVert_\infty$, a bound on the error measured with the weights of the new units. The test `TestExerciseNumbers` checks the formula of part 1.
:::

::: solution exr:cond-residual
1. $A(\hat x - x) = -r$, so $\lVert \hat x - x \rVert \le \lVert A^{-1} \rVert \, \lVert r \rVert$. Divide by $\lVert x \rVert \ge \lVert b \rVert / \lVert A \rVert$.
2. $A \hat x = (2, 2)$, so $r = (0, \delta)$ and $\lVert r \rVert_\infty / \lVert b \rVert_\infty = \delta/(2 + \delta)$. The solution is $x = (1, 1)$, so the relative error is $\lVert (1, -1) \rVert_\infty / 1 = 1$. The bound of part 1 is $\kappa_\infty(A) \delta/(2 + \delta) = 2 + \delta$, so it is nearly sharp here.
3. A small residual says that $\hat x$ solves a nearby problem: it measures a backward error, as Chapter 2 makes precise. The error in $\hat x$ can still be $\kappa(A)$ times larger.
:::

::: solution exr:cond-dual-operator
1. By @eq:cond-dual-holder, $|y^* A x| \le \lVert y \rVert_D \lVert Ax \rVert \le \lVert y \rVert_D \lVert A \rVert \, \lVert x \rVert$.
2. Part 1 gives $\le$. Choose a unit vector $x$ with $\lVert Ax \rVert = \lVert A \rVert$. If $A \ne 0$, a dual vector $y$ of $Ax$ exists by @prop:cond-dual-dual, with $\lVert y \rVert_D = 1$ and $y^* A x = \lVert Ax \rVert = \lVert A \rVert$.
3. By @def:cond-dual-norm, $\lVert A^* y \rVert_D = \max_{\lVert x \rVert = 1} |(A^* y)^* x| = \max_{\lVert x \rVert = 1} |y^* A x|$. The largest value over $\lVert y \rVert_D = 1$ is $\lVert A \rVert$ by part 2. With the $\infty$-norm on both spaces, the dual norms are 1-norms by @exr:cond-dual-one-inf, and this says $\lVert A^* \rVert_1 = \lVert A \rVert_\infty$.
:::

::: solution exr:cond-unitarily-bounds
1. Write $A = U \Sigma V^*$. Then $\lVert A \rVert = \lVert \Sigma \rVert$, and $g(s) = \lVert \operatorname{diag}(s) \rVert$, for the $m \times n$ matrix with the diagonal $s \in F^\nu$, is a norm on $F^\nu$. A unitary diagonal matrix with the entries $s_i/|s_i|$ moves $\operatorname{diag}(s)$ to $\operatorname{diag}(|s|)$, so $g$ is absolute. A permutation of the rows and the same permutation of the columns permutes the diagonal, so $g$ is symmetric.
2. By @prop:cond-absolute-monotone, $g$ is monotone. Since $|\sigma_1 e_1| \le |\sigma|$ entry by entry, $\lVert A \rVert = g(\sigma) \ge g(\sigma_1 e_1) = \sigma_1 \lVert E_{11} \rVert = \sigma_1$.
3. $\Sigma = \sum_i \sigma_i E_{ii}$, and $\lVert E_{ii} \rVert = \lVert E_{11} \rVert = 1$ by part 1. The triangle inequality gives $\lVert A \rVert \le \sum_i \sigma_i$.
:::

::: solution exr:cond-p-monotone
1. Let $\lVert x \rVert_p = 1$. Then $|x_i| \le 1$, so $|x_i|^r \le |x_i|^p$ and $\sum_i |x_i|^r \le 1$, that is $\lVert x \rVert_r \le 1$. The case $r = \infty$ is $\max_i |x_i| \le 1$. Homogeneity gives the general case.
2. Let $r < \infty$ and $s = r/p$, with the conjugate exponent $s'$, where $1/s' = 1 - p/r$. @thm:cond-holder gives $\sum_i |x_i|^p \cdot 1 \le (\sum_i |x_i|^r)^{p/r} n^{1 - p/r}$. Take the power $1/p$. For $r = \infty$ the bound $\lVert x \rVert_p \le n^{1/p} \lVert x \rVert_\infty$ is direct.
3. Parts 1 and 2 give $\lVert x \rVert_\infty \le \lVert x \rVert_p \le n^{1/p} \lVert x \rVert_\infty$, and $n^{1/p} \to 1$. By part 1 the unit ball of the $p$-norm lies inside that of the $r$-norm, so the balls of @fig:cond-unit-balls grow with $p$ toward the square.
:::

::: solution exr:cond-componentwise-sharp
1. $|D_1| \le I$ and $|D_2| \le I$, so $|\Delta A| \le \varepsilon |D_1| \, |A| \, |D_2| \le \varepsilon |A|$.
2. $(A + \Delta A)(x + \Delta x) = b$ gives $\Delta x = -(A + \Delta A)^{-1} \Delta A \, x = -A^{-1} \Delta A \, x + O(\varepsilon^2)$, by @lem:man-near-invertible. Entry $i$ of $-A^{-1} \Delta A \, x$ is $\varepsilon \sum_j \xi_{ij} \operatorname{sign} \xi_{ij} \sum_k |a_{jk}| \operatorname{sign} x_k \, x_k = \varepsilon \sum_j |\xi_{ij}| \sum_k |a_{jk}| \, |x_k|$.
3. $\lVert \Delta x \rVert_\infty \ge |\Delta x_i| = \varepsilon \lVert\, |A^{-1}| \, |A| \, |x| \,\rVert_\infty - O(\varepsilon^2)$. Divide by $\lVert x \rVert_\infty$. So @eq:cond-componentwise-bound is sharp up to the factor 2, which comes from $\Delta b$.
:::

::: solution exr:cond-dual-unique
1. The logarithm is strictly concave, so the inequality in the proof of @thm:cond-holder is strict unless $a^p = b^q$.
2. Let $y$ be a dual vector, so $y^* x = \lVert x \rVert_p$ and $\lVert y \rVert_q = 1$. Equality in the first inequality of @eq:cond-holder forces $\bar y_i x_i \ge 0$ for all $i$, and equality in the second forces $|y_i|^q = |x_i|^p/\lVert x \rVert_p^p$ for all $i$, by part 1. Since $p/q = p - 1$, this gives $y_i = x_i |x_i|^{p - 2}/\lVert x \rVert_p^{p - 1}$, with $y_i = 0$ where $x_i = 0$.
3. For $x = (1, 1)$ in the $\infty$-norm, $y_1 + y_2 = 1$ and $|y_1| + |y_2| = 1$ give $y = (t, 1 - t)$ with $0 \le t \le 1$. For $x = (1, 0)$ in the 1-norm, $y = (1, s)$ with $|s| \le 1$. Both points are corners of their unit balls, and every line through a corner that does not cut the ball gives a dual vector.
:::

::: solution exr:cond-trace-inequality
Write $A = U \Sigma_A V^*$ and $B = X \Sigma_B Y^*$, padded with zeros so that all matrices are square. Then $\operatorname{tr}(A^* B) = \operatorname{tr}(\Sigma_A W \Sigma_B Z)$ with the unitary matrices $W = U^* X$ and $Z = Y^* V$, so
$$ |\operatorname{tr}(A^* B)| \le \sum_{i, j} \sigma_i(A) \sigma_j(B) \, |w_{ij}| \, |z_{ji}| \le \sum_{i, j} \sigma_i(A) \sigma_j(B) \, \tfrac12 \big( |w_{ij}|^2 + |z_{ji}|^2 \big) . $$
The matrices with the entries $|w_{ij}|^2$ and $|z_{ji}|^2$ are doubly stochastic. A linear function on the doubly stochastic matrices is largest at a permutation matrix, by Birkhoff's theorem. Among the permutations the identity gives the largest sum, because both sequences of singular values decrease. This gives @eq:cond-trace-inequality [@hornjohnson2013]. For the triangle inequality, the trace inequality and @thm:cond-holder give $\lVert A \rVert_{S_p} = \max \{ |\operatorname{tr}(A^* B)| : \lVert B \rVert_{S_q} \le 1 \}$, where $B = U \operatorname{diag}(z) V^*$ with $z$ a dual vector of the singular values reaches the maximum. A maximum of functions that satisfy the triangle inequality satisfies it too.
:::

::: solution exr:cond-turing
1. $\lVert A \rVert_2 \le \lVert A \rVert_F \le \sqrt n \lVert A \rVert_2$, and the same for $B$, give $\kappa_2(A) \le \lVert A \rVert_F \lVert B \rVert_F \le n \kappa_2(A)$, so $\kappa_2(A)/n \le N \le \kappa_2(A)$. Also $\max |a_{ij}| \le \lVert A \rVert_2 \le \lVert A \rVert_F \le n \max |a_{ij}|$, which gives $\kappa_2(A)/n \le M \le n \kappa_2(A)$.
2. $\lVert H_2 \rVert_F = \sqrt{58}/6 \approx 1.269$ and $\lVert H_2^{-1} \rVert_F = \sqrt{232} \approx 15.23$, so $N \approx 9.667$, a little above $\kappa_2(H_2)/2 \approx 9.64$. $M = 2 \cdot 1 \cdot 12 = 24$. The test `TestExerciseNumbers` checks the three numbers.
3. $n = \operatorname{tr}(AB) \le \lVert A \rVert_F \lVert B \rVert_F$ by the Cauchy-Schwarz inequality, so $N \ge 1$, and $N = 1$ for $I$. Each diagonal entry of $AB = I$ is $1 = \sum_k a_{ik} b_{ki} \le n \max |a_{ij}| \max |b_{ij}|$, so $M \ge 1$. Turing used the numbers to bound the errors of elimination, and his paper is the earliest known source of the name "condition number" [@turing1948].
:::

::: solution exr:cond-hilbert-compute
The test `TestHilbertSolve` of the package `norms` does part 1. The relative residual stays below $3 \cdot 10^{-16}$ for every $n$. The error is $4.2 \cdot 10^{-7}$ for $n = 8$, $3.2 \cdot 10^{-4}$ for $n = 10$, $0.36$ for $n = 12$ and $4.2$ for $n = 13$, and it stays below $u \kappa_\infty(H_n)$. For part 2, `TestHilbertDouble` gives the relative errors $9.2 \cdot 10^{-14}$ for $n = 4$, $1.0 \cdot 10^{-4}$ for $n = 10$ and $6.9 \cdot 10^{-2}$ for $n = 12$. For part 3, LU with partial pivoting is backward stable in practice, as Chapter 3 explains, so the residual is of the size of $u$ for every $n$. By @thm:cond-perturbation the error is then up to $\kappa_\infty(H_n)$ times larger. From $n = 12$ on, no digit of $\hat x$ is correct.
:::

::: solution exr:cond-lean-hilbert
```lean
import Mathlib

open Matrix

def H₂ : Matrix (Fin 2) (Fin 2) ℚ := !![1, 1/2; 1/2, 1/3]

def K₂ : Matrix (Fin 2) (Fin 2) ℚ := !![4, -6; -6, 12]

theorem K₂_mul_H₂ : K₂ * H₂ = 1 := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [K₂, H₂, Matrix.mul_apply, Fin.sum_univ_two] <;> norm_num

theorem inv_H₂ : H₂⁻¹ = K₂ := Matrix.inv_eq_left_inv K₂_mul_H₂

theorem kappa_inf_H₂ :
    max (|(1 : ℚ)| + |1/2|) (|(1/2 : ℚ)| + |1/3|) * max (|(4 : ℚ)| + |-6|) (|(-6 : ℚ)| + |12|) = 27 := by
  norm_num [abs_of_pos]
```
The first proof checks the four entries of $K_2 H_2$. For a square matrix a left inverse is the inverse, and `Matrix.inv_eq_left_inv` turns $K_2 H_2 = I$ into $H_2^{-1} = K_2$. The last statement is $\frac32 \cdot 18 = 27$, and `norm_num` computes it.
:::
