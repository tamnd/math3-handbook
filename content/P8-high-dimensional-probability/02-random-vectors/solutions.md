---
title: Solutions
---

## Check yourself

::: answer chk:rvd-opening
1. The ball of radius $1 - t$ has the share $(1 - t)^{1000}$, and this is $\frac12$ for $t = 1 - 2^{-1/1000} = 0.00069$.
2. The density $r e^{-r^2/2}$ of $\lvert g \rvert$ has its maximum at $r = 1$. For a fixed small area the most probable place of $g$ is around the origin, where the density of $g$ is largest. A ring around the radius $1$ has more probability only because its area is larger.
:::

::: answer chk:rvd-norm
1. The length is exactly $\sqrt n$, so the difference is $0$. The theorem is true but weak: with $K = 1/\sqrt{\log 2}$ it gives a bound that does not depend on $n$.
2. Bernstein's inequality for the sum of the $Y_i$. In @ex:rvd-mixture the coordinates are not independent, and the conclusion is false.
3. Apply the theorem to $X/\sigma$, whose coordinates have the norm $K/\sigma$ at most. The result is $\big\lVert \lvert X \rvert - \sigma \sqrt n \big\rVert_{\psi_2} \le C \sigma (K/\sigma)^2 = C K^2 / \sigma$.
:::

::: answer chk:rvd-isotropic
1. No. The product of the two coordinates is $\varepsilon^2 = 1$, so the entry $\Sigma_{12}$ is $1$. The projection on $(1, -1)$ is always $0$.
2. $\mathbb{E} \lvert AX \rvert^2 = \mathbb{E} \operatorname{tr}(A X X^{\mathsf T} A^{\mathsf T}) = \operatorname{tr}(A A^{\mathsf T}) = \sum_{i,j} a_{ij}^2$.
3. The mean $(1, 0, \ldots, 0)$ is possible: $X_1 = 1$, and independent random signs for the other coordinates. The mean $(2, 0, \ldots, 0)$ is not possible, because then $\mathbb{E}[X_1^2] \ge (\mathbb{E} X_1)^2 = 4$.
:::

::: answer chk:rvd-gallery
1. The cube of signs and the Gaussian vector.
2. Yes. The sum is $2 e_1 e_1^{\mathsf T} + 2 e_2 e_2^{\mathsf T} = 2 I_2$, so $A = 2$ and $N = 4$, and $\sqrt2 \, u_J$ is isotropic.
3. The sphere $S^0$ is $\{-1, 1\}$, and $\theta$ is a random sign, the sign of $g_1$.
:::

::: answer chk:rvd-sub-gaussian
1. $\langle X, x \rangle = X_1 \sum x_i$, and $\lvert \sum x_i \rvert$ is at most $\sqrt n$ for a unit vector, with equality for $x = (1, \ldots, 1)/\sqrt n$. So the norm is $\sqrt n \, \lVert X_1 \rVert_{\psi_2} = \sqrt{n / \log 2}$. The factor $\sqrt n$ in @eq:rvd-crude can occur.
2. $2 e^{-375 t^2} \le 10^{-6}$ holds for $t \ge \sqrt{\log(2 \cdot 10^6) / 375} = 0.197$.
3. Yes. $\langle \xi g, x \rangle^2 \le 2 \langle g, x \rangle^2$, so the norm is at most $\sqrt2 \cdot \sqrt{8/3} < 2.31$. So an isotropic vector with a bounded norm need not have a length near $\sqrt n$.
:::

::: answer chk:rvd-maxwell
1. No. The vector $\theta$ is on the sphere, which has the measure $0$ in $\mathbb{R}^n$. For $k = n - 1$ the exponent in @eq:rvd-coordinates is $-\frac12$, so the density is large near $\lvert y \rvert = 1$.
2. The density is $\frac34 (1 - x^2)$ on $[-1, 1]$, and $\mathbb{P}(\lvert \theta_1 \rvert \le \frac12) = 2 \cdot \frac34 \big( \frac12 - \frac1{24} \big) = \frac{11}{16} = 0.6875$.
3. $0.0316 = 1/\sqrt{1{,}000}$, so the share is $\mathbb{P}(\lvert \sqrt n \, \theta_1 \rvert \le 1)$. It is close to $\mathbb{P}(\lvert Z \rvert \le 1) = 0.683$ for a standard normal $Z$.
:::

::: answer chk:rvd-almost-orthogonal
1. The condition $10^6 \le e^{n/400}$ gives $n \ge 400 \log(10^6)$, that is, $n \ge 5{,}527$.
2. The union bound needs no independence. It adds the probabilities of the bad events.
3. The vectors $\pm e_1, \ldots, \pm e_n$ have the products $0$ and $-1$. The condition $\langle x_i, x_j \rangle \le 0$ allows opposite vectors, and those are not orthogonal.
:::

::: answer chk:rvd-grothendieck
1. For $u = v$ the angle is $0$. The signs never differ, and the mean is $\frac2\pi \cdot \frac\pi2 = 1$. For $u = -v$ the angle is $\pi$. The signs differ almost surely, and the mean is $-1$.
2. Both are $n$. Each term $\langle u_i, v_i \rangle$ is at most $1$, and signs $s_i = t_i$ reach this value.
3. In Step 2. The equation $\arcsin \sin y = y$ holds only for $\lvert y \rvert \le \frac\pi2$.
:::

::: answer chk:rvd-computing
1. The probability of a small cone of directions is proportional to the $n$th power of the distance from the origin to the boundary of the cube in that direction. This distance is $1$ for $e_1$ and $\sqrt n$ for a corner. So the directions of the corners are too frequent.
2. Take $\theta$ uniform on the sphere and $u$ uniform on $[0, 1]$, independent. Return $(1 + (2^n - 1) u)^{1/n} \, \theta$, because the volume inside the radius $r$ is proportional to $r^n - 1$.
:::

## Exercises

::: solution exr:rvd-cube
1. $\mathbb{E}[U_i^2] = \int_0^1 x^2 \, dx = \frac13$, so $\mathbb{E} \lvert U \rvert^2 = \frac n3$. The coordinates are independent with the mean $0$, so $\mathbb{E}[U U^{\mathsf T}] = \frac13 I_n$, and $s = \sqrt3$.
2. The coordinates of $sU$ are bounded by $\sqrt3$, so @thm:rvd-norm applies, and $\lvert sU \rvert - \sqrt n$ has a sub-Gaussian norm with a bound that does not depend on $n$. A corner has the length $\sqrt{3n}$. So almost all the volume of $[-\sqrt3, \sqrt3]^n$ is in a thin shell around the sphere of radius $\sqrt n$, far from the corners and far from the centre.
:::

::: solution exr:rvd-diagonal
1. $\cos \alpha = \langle d, e_1 \rangle / \lvert d \rvert = 1/\sqrt n = 0.01$, so $\alpha = 89.43$ degrees.
2. For a unit vector $x$ the cosines are $x_1, \ldots, x_n$, with $\sum x_i^2 = 1$. If all $\lvert x_i \rvert < 1/\sqrt n$, the sum is less than $1$. So the diagonals are the vectors for which the largest absolute value of a cosine is as small as possible.
:::

::: solution exr:rvd-three-points
1. Let $W$ be the $3 \times 3$ matrix with the columns $\frac{1}{\sqrt3} (a_i, 1)$, where $a_i$ fills two rows. Then
$$ W W^{\mathsf T} = \frac13 \sum_i \begin{pmatrix} a_i a_i^{\mathsf T} & a_i \\ a_i^{\mathsf T} & 1 \end{pmatrix} = \begin{pmatrix} \Sigma & 0 \\ 0 & 1 \end{pmatrix} . $$
So $X$ is isotropic exactly when $W$ is orthogonal, that is, when $W^{\mathsf T} W = I$. The entries of $W^{\mathsf T} W$ are $\frac13 (\langle a_i, a_j \rangle + 1)$. The condition is $\lvert a_i \rvert^2 = 2$ and $\langle a_i, a_j \rangle = -1$ for $i \ne j$: three points on the circle of radius $\sqrt2$ with angles of cosine $-\frac12$, which is $120$ degrees.
2. If the mean is $0$, the two points and the origin are on one line. The projection on the orthogonal direction is $0$, so the law is not isotropic. The points $\sqrt2 e_1$ and $\sqrt2 e_2$ with the probabilities $\frac12$ give the fourth law of @prop:rvd-gallery, with the mean $\frac{1}{\sqrt2}(1, 1)$.
:::

::: solution exr:rvd-sum-isotropic
1. By independence $\mathbb{E}[X Y^{\mathsf T}] = \mu \nu^{\mathsf T}$. The matrix is $2 I_n + \mu \nu^{\mathsf T} + \nu \mu^{\mathsf T}$.
2. For $\mu = 0$ the matrix is $2 I_n$, so $s = 1/\sqrt2$.
3. In dimension $1$ we need $2 + 2 \mu \nu = 1$. Let $X$ have the values $0$ and $\sqrt2$ with the probabilities $\frac12$, and let $-Y$ be an independent copy of $X$. Then $\mathbb{E}[X^2] = 1$, $\mu = \frac{1}{\sqrt2} = -\nu$ and $\mu \nu = -\frac12$. In fact $X + Y$ is $\sqrt2$ or $-\sqrt2$ with the probabilities $\frac14$, and $0$ otherwise.
:::

::: solution exr:rvd-isotropic-proof
*Part 1.* By @eq:rvd-sigma the condition is $x^{\mathsf T} \Sigma x = \lvert x \rvert^2$ for all $x$. It holds for $\Sigma = I_n$. Conversely, the formula of the exercise with this condition gives $4 x^{\mathsf T} \Sigma y = \lvert x + y \rvert^2 - \lvert x - y \rvert^2 = 4 \langle x, y \rangle$ for all $x$ and $y$. With $x = e_i$ and $y = e_j$ this is $\Sigma_{ij} = \langle e_i, e_j \rangle$.

*Part 2.* $\lvert X \rvert^2 = \operatorname{tr}(X X^{\mathsf T})$, and the trace is a finite sum of entries. So $\mathbb{E} \lvert X \rvert^2 = \operatorname{tr} \Sigma = \operatorname{tr} I_n = n$.

*Part 3.* The variable $\langle X, Y \rangle^2$ is nonnegative and the joint law is a product, so Tonelli's theorem (@thm:fub-tonelli) allows the mean over $Y$ first. For fixed $x$, $\mathbb{E} \langle x, Y \rangle^2 = \lvert x \rvert^2$ by Part 1. So $\mathbb{E} \langle X, Y \rangle^2 = \mathbb{E} \lvert X \rvert^2 = n$ by Part 2.
:::

::: solution exr:rvd-whitening
1. $\mathbb{E}[A X (AX)^{\mathsf T}] = A \Sigma A^{\mathsf T} = (A \Sigma^{1/2}) (A \Sigma^{1/2})^{\mathsf T}$. This is $I_n$ exactly when $Q = A \Sigma^{1/2}$ is orthogonal, and then $A = Q \Sigma^{-1/2}$.
2. Let $B = \Sigma^{1/2}$. It is positive definite, with $\det B = \delta$. For its eigenvalues $b_1, b_2$, $(b_1 + b_2)^2 = b_1^2 + b_2^2 + 2 b_1 b_2 = \operatorname{tr} \Sigma + 2 \delta$, so $\operatorname{tr} B = \tau$. The Cayley-Hamilton theorem says $B^2 - \tau B + \delta I = 0$, and $B^2 = \Sigma$. So $B = (\Sigma + \delta I)/\tau$.
3. $\det \Sigma = 4 - 2.25 = 1.75$, so $\delta = 1.3229$ and $\tau = \sqrt{5 + 2.6458} = 2.7651$. The inverse of a symmetric $2 \times 2$ matrix with the rows $(p, q)$ and $(q, r)$ has the rows $(r, -q)$ and $(-q, p)$, divided by the determinant. The result is
$$ \Sigma^{1/2} = \begin{pmatrix} 1.925 & 0.542 \\ 0.542 & 0.840 \end{pmatrix} , \qquad \Sigma^{-1/2} = \begin{pmatrix} 0.635 & -0.410 \\ -0.410 & 1.455 \end{pmatrix} . $$
:::

::: solution exr:rvd-variance-half
1. The convexity gives $\Gamma(\frac n2)^2 \le \Gamma(\frac{n-1}2) \, \Gamma(\frac{n+1}2) = \frac{2}{n-1} \, \Gamma(\frac{n+1}{2})^2$. By @eq:rvd-mean-length $(\mathbb{E} \lvert g \rvert)^2 = 2 \, \Gamma(\frac{n+1}{2})^2 / \Gamma(\frac n2)^2 \ge n - 1$. So $\operatorname{Var} \lvert g \rvert \le 1$. For $n = 1$ the variance is $1 - \frac2\pi$.
2. With $z = \sqrt a$ and $a - 1 = (z-1)(z+1)$ the left side is the absolute value of
$$ (z - 1) \Big( 1 - \frac{z+1}{2} + \frac{(z-1)(z+1)^2}{8} \Big) = (z-1)^2 \, \frac{(z+1)^2 - 4}{8} = \frac{(z-1)^3 (z+3)}{8} . $$
The right side is $\frac12 \lvert z - 1 \rvert^3 (z+1)^3$, and $z + 3 \le 3(z+1) \le 4 (z+1)^3$.
3. The variables $Y_i = g_i^2 - 1$ have $\mathbb{E}[Y_i^2] = 2$ and $\mathbb{E}[Y_i^4] = 105 - 4 \cdot 15 + 6 \cdot 3 - 4 + 1 = 60$. In $\mathbb{E}[(\sum Y_i)^4]$ only the terms with equal pairs remain, so it is $60 n + 3 n(n-1) \cdot 4 = 12 n^2 + 48 n$. Division by $n^2$ and $n^4$ gives the two formulas. By the inequality of Cauchy and Schwarz
$$ \mathbb{E} \lvert a - 1 \rvert^3 \le \Big( \frac2n \cdot \frac{12 n^2 + 48 n}{n^4} \Big)^{1/2} \le \frac{C}{n^{3/2}} . $$
Part 2 and $\mathbb{E}[a] = 1$ give $\mathbb{E} \sqrt a = 1 - \frac{1}{4n} + \rho_n$ with $\lvert \rho_n \rvert \le C n^{-3/2}$. So $(\mathbb{E} \lvert g \rvert)^2 = n (\mathbb{E} \sqrt a)^2 = n - \frac12 + \rho_n'$ with $\lvert \rho_n' \rvert \le C n^{-1/2}$, and $\operatorname{Var} \lvert g \rvert = n - (\mathbb{E} \lvert g \rvert)^2 \to \frac12$.
:::

::: solution exr:rvd-archimedes
1. For $n = 3$ and $k = 1$ the exponent in @eq:rvd-coordinates is $0$, so the density is constant on $[-1, 1]$. A zone of the height $h$ has the probability $\frac h2$, and its area is $\frac h2 \cdot 4\pi = 2 \pi h$.
2. The planes are at the heights $\pm \sin 30^\circ = \pm \frac12$, so $h = 1$ and the share is $\frac12$. Half of the surface is in this belt.
3. The exponent $\frac{n-3}{2}$ is negative only for $n = 2$, where the density of $\theta_1$ is $\frac{1}{\pi \sqrt{1 - x^2}}$. For $n = 1$ all the mass is at the ends.
:::

::: solution exr:rvd-two-random
1. $\sqrt n \, \theta$ and $\sqrt n \, \theta'$ are independent and isotropic. Part 3 of @prop:rvd-isotropic gives $n^2 \, \mathbb{E} \langle \theta, \theta' \rangle^2 = n$.
2. By Markov's inequality for the square, $\mathbb{P}(\lvert \langle \theta, \theta' \rangle \rvert \ge 2/\sqrt n) \le \frac14$. For fixed $\theta'$ the bound after @eq:rvd-density-bound gives $\mathbb{P}(\lvert \langle \theta, \theta' \rangle \rvert \le \frac{1}{2 \sqrt n}) \le 0.4$, and Tonelli's theorem gives the same for random $\theta'$. The rest has at least the probability $1 - 0.25 - 0.4 = 0.35$.
3. For $n = 2$ the density has the exponent $-\frac12$ and is not largest at $0$, so it is not bounded by $c_2$. The angle between $\theta$ and $\theta'$ is uniform on $[0, \pi]$. So the probability is $\frac2\pi \arcsin \frac{1}{2 \sqrt2} = 0.230$.
:::

::: solution exr:rvd-basis-norm
1. Let $s > 0$. For a unit vector $x$ with $y_i = x_i^2$ the mean is $F(y) = \frac1n \sum_i e^{n y_i / s^2}$. It is a convex function on the simplex $\{ y_i \ge 0, \sum y_i = 1 \}$. A point of the simplex is a mean of the vertices with the weights $y_i$, so $F$ is at most its largest value at a vertex. All vertices give $\frac1n (e^{n/s^2} + n - 1)$. This is at most $2$ exactly when $e^{n/s^2} \le n + 1$, that is, $s \ge \sqrt{n/\log(n+1)}$.
2. From $n \ge \frac12 e^{n/K^2}$ we get $K \ge \sqrt{n / \log(2n)}$. The two numbers have a ratio that tends to $1$. So the basis has almost the smallest norm that is possible for an isotropic law on $n$ points.
3. The points $\pm \sqrt n \, e_i$ with equal probabilities. The sign does not change $\langle X, x \rangle^2$, so the matrix of second moments and the norm are the same.
:::

::: solution exr:rvd-small-ball
1. $\mathbb{E} e^{-\lambda X_i^2} \le M \int_{\mathbb{R}} e^{-\lambda x^2} \, dx = M \sqrt{\pi/\lambda}$.
2. The event is $\sum X_i^2 \le t^2 n$. Markov's inequality for $\exp(-\lambda \sum X_i^2)$ and independence give
$$ \mathbb{P}(\lvert X \rvert \le t \sqrt n) \le e^{\lambda t^2 n} \prod_{i=1}^n \mathbb{E} e^{-\lambda X_i^2} \le \big( e^{\lambda t^2} M \sqrt{\pi/\lambda} \big)^n . $$
With $\lambda = \frac{1}{2 t^2}$ the bracket is $\sqrt e \, M \sqrt{2 \pi} \, t$. For the Gaussian vector $M = 1/\sqrt{2\pi}$, and $t = 0.1$ gives $(0.1 \sqrt e)^n = 0.165^n$. In @eq:rvd-norm-tail the deviation is $0.9 \sqrt n$ and $K^4 = \frac{64}{9}$, so the bound is only $2 e^{-0.0046 n}$. For small $t$ the new bound tends to $0$, and the old one does not.
3. In @ex:rvd-sparse $\mathbb{P}(\lvert X \rvert = 0) = (1 - p)^n > 0$. So for every $M$ the probability is above $(C M t)^n$ if $t$ is small enough.
:::

::: solution exr:rvd-ball
1. By @alg:rvd-sphere $U = u^{1/n} \theta$ with $\mathbb{P}(\lvert U \rvert \le \rho) = \rho^n$, so $\mathbb{E} \lvert U \rvert^2 = \int_0^1 \rho^2 \, n \rho^{n-1} \, d\rho = \frac{n}{n+2}$. The factors $u^{1/n}$ and $\theta$ are independent, so $\mathbb{E}[U U^{\mathsf T}] = \frac{n}{n+2} \cdot \frac1n I_n$, and $X$ is isotropic.
2. For a unit vector $x$, $\lvert \langle X, x \rangle \rvert \le \sqrt{n+2} \; \lvert \langle \theta, x \rangle \rvert = \sqrt{\frac{n+2}{n}} \; \lvert \langle \sqrt n \, \theta, x \rangle \rvert$. The norm increases with the absolute value, so by @thm:rvd-sphere it is at most $\sqrt{\frac{n+2}{n}} \sqrt{\frac83} \le \sqrt3 \sqrt{\frac83} = \sqrt8$.
:::

::: solution exr:rvd-five-cycle
1. Neighbours have the angle $\frac{4\pi}{5}$, or $144$ degrees. The sum is $5 \cdot \frac{1 - \cos 144^\circ}{2} = 4.5225$.
2. Let $G$ be the adjacency matrix. The sum over the edges is $\sum \langle u_i, u_j \rangle = \frac12 \sum_{i,j} G_{ij} \langle u_i, u_j \rangle$. For each coordinate of the vectors the quadratic form of $G$ is at least the least eigenvalue times the sum of squares. So the sum is at least $\frac12 \cdot 2 \cos \frac{4\pi}{5} \cdot 5 = 5 \cos \frac{4\pi}{5}$, and $M_v \le \frac52 (1 - \cos \frac{4\pi}{5})$, the value in part 1. The eigenvalues of $G$ are $2 \cos \frac{2 \pi k}{5}$, with the eigenvectors $(e^{2 \pi i k j / 5})_j$, and the least one has $k = 2$.
3. By @lem:rvd-sign-identity each edge is cut with the probability $\frac{144}{180}$, so the mean is $5 \cdot \frac45 = 4$. A cut of a cycle has an even number of edges, because one returns to the first part after a full turn. So $M \le 4$, and a cut with $4$ edges exists. Both ratios are $4/4.5225 = 0.8845$. The value of the rounded cut is never above $4$ and has the mean $4$, so it is $4$ almost surely.
:::

::: solution exr:rvd-psd-grothendieck
1. Since $B$ is positive semidefinite, $b_{ij} = \sum_k w_{ki} w_{kj}$ with the matrix $W = B^{1/2}$. So $\sum a_{ij} b_{ij} = \sum_k \big( \sum_{i,j} a_{ij} w_{ki} w_{kj} \big)$, and each bracket is a value of the quadratic form of $A$.
2. Take $g$ in the span of the $u_i$ and $s_i = \operatorname{sgn} \langle g, u_i \rangle$. By @lem:rvd-sign-identity
$$ 1 \ge \mathbb{E} \sum_{i,j} a_{ij} s_i s_j = \frac2\pi \sum_{i,j} a_{ij} \arcsin \langle u_i, u_j \rangle . $$
The arcsine is $\arcsin s = s + \sum_{q \ge 3, \text{ odd}} \gamma_q s^q$ with $\gamma_q > 0$, and the series converges for $\lvert s \rvert \le 1$. By @eq:rvd-tensor-power the matrix $(\langle u_i, u_j \rangle^q)_{i,j}$ is a matrix of inner products, so it is positive semidefinite. Part 1 shows that each term with $q \ge 3$ adds a nonnegative number. So $\sum a_{ij} \arcsin \langle u_i, u_j \rangle \ge \sum a_{ij} \langle u_i, u_j \rangle$.
3. On families of $N$ vectors, $(u, v) \mapsto \sum a_{ij} \langle u_i, v_j \rangle$ is a symmetric bilinear form, and it is positive semidefinite: apply the quadratic form of $A$ to each coordinate. The inequality of Cauchy and Schwarz bounds its absolute value by the root of the product of the values at $(u, u)$ and $(v, v)$, and each is at most $\frac\pi2$ by part 2.
:::

::: solution exr:rvd-frame
1. By @eq:rvd-frame $x = \frac1A \sum \langle x, u_i \rangle u_i$. So the $u_i$ span $\mathbb{R}^n$, and $N \ge n$.
2. The error is $\frac1A \sum z_i u_i$. The $z_i$ are uncorrelated, so the mean of its square is $\frac{\sigma^2}{A^2} \sum \lvert u_i \rvert^2 = \frac{\sigma^2}{A^2} \, nA = \frac{n \sigma^2}{A}$. For unit vectors $A = \frac Nn$, and the mean is $\frac{n^2 \sigma^2}{N}$. An orthonormal basis has $n \sigma^2$, so the surplus of vectors divides the error by $\frac Nn$.
3. @eq:rvd-frame for $x = u_j$ gives $A \lvert u_j \rvert^2 = \sum_i \langle u_j, u_i \rangle^2 \ge \lvert u_j \rvert^4$, so $\lvert u_j \rvert^2 \le A$. The other numbers give
$$ \sum_{i \ne j} \langle x, u_i \rangle u_i = (A I_n - u_j u_j^{\mathsf T}) \, x . $$
The matrix has the eigenvalue $A - \lvert u_j \rvert^2$ in the direction of $u_j$ and $A$ in the orthogonal directions. For $\lvert u_j \rvert^2 < A$ it is invertible, and $x$ is known. For $\lvert u_j \rvert^2 = A$ the inequality above is an equality, so $\langle u_j, u_i \rangle = 0$ for all $i \ne j$. Then the other numbers are the same for $x$ and for $x + u_j$.
:::

::: solution exr:rvd-total-variation
*Part 1.* The integral of $\lvert f_n - \varphi_k \rvert$ is at most $2$, so the bound holds for $n < 20k$. Both densities have the integral $1$, so
$$ \int \lvert f_n - \varphi_k \rvert = 2 \int (f_n - \varphi_k)_+ = 2 \int \varphi_k \Big( \frac{f_n}{\varphi_k} - 1 \Big)_+ \le 2 \Big( \sup \frac{f_n}{\varphi_k} - 1 \Big) . $$

*Part 2.* Let $n \ge 20k$ and $m = \frac{n-k-2}{2} > 0$. Then $h'(s) = \frac12 - \frac{m}{n-s}$ is $0$ for $n - s = 2m$, that is, for $s = k + 2$. The second derivative is $h''(s) = - \frac{m}{(n-s)^2} < 0$, so $s_0$ is the maximum. For $s \le \frac n2$, $\lvert h''(s) \rvert \le \frac n2 \cdot \frac{4}{n^2} = \frac2n$. Also $s_0 \le 3k \le \frac{3n}{20}$ is in $[0, \frac n2]$. Taylor's formula at $s_0$ gives the claim.

*Part 3.* By @prop:rvd-coordinates $f_n(x) / \varphi_k(x) = b \, e^{h(\lvert x \rvert^2)}$ with a constant $b$. The integral of $f_n$ is $1$, so $b \, \mathbb{E} e^{h(S)} = 1$, and the supremum is $b \, e^{h(s_0)} = 1 / \mathbb{E} e^{h(S) - h(s_0)}$. With $e^y \ge 1 + y$ and Part 2
$$ \mathbb{E} e^{h(S) - h(s_0)} \ge \mathbb{E} \Big[ \Big( 1 - \frac{(S - s_0)^2}{n} \Big) \mathbf{1}\{ S \le \tfrac n2 \} \Big] \ge 1 - \mathbb{P}\big( S > \tfrac n2 \big) - \frac{2k+4}{n} . $$
Here $S$ is a sum of $k$ squares of normal variables, with the mean $k$ and the variance $2k$, so $\mathbb{E}[(S - k - 2)^2] = 2k + 4 \le 6k$. Chebyshev's inequality with $\frac n2 - k \ge \frac{9n}{20}$ and $n \ge 20$ gives
$$ \mathbb{P}\big( S > \tfrac n2 \big) \le \frac{2k \cdot 400}{81 n^2} \le \frac{k}{2n} . $$
So the mean is at least $1 - w$ with $w = 6.5 \, \frac kn \le 0.325$. The integral is at most $2 \big( \frac{1}{1-w} - 1 \big) = \frac{2w}{1-w} \le \frac{13}{0.675} \cdot \frac kn \le 20 \, \frac kn$.

*Part 4.* Let $X_1, X_2, \ldots$ be a sequence such that the law of $X^{(n)} = (X_1, \ldots, X_n)$ is invariant under rotations for each $n$. We show that the whole sequence is a mixture: draw $r \ge 0$ from some law $\mu$, then independent variables with the law $N(0, r^2)$.

*Length and direction.* Let $\theta$ be uniform on $S^{n-1}$ and independent of $X = X^{(n)}$. By invariance $\mathbb{E} \, e^{i \langle \xi, X \rangle}$ depends only on $\lvert \xi \rvert$, so $\xi$ can be replaced by $\lvert \xi \rvert \theta$. For fixed $X$ the variable $\langle \theta, X \rangle$ has the law of $\lvert X \rvert \, \theta_1$, and for fixed $\xi$ the variable $\langle \xi, \theta \rangle$ has the law of $\lvert \xi \rvert \, \theta_1$. So
$$ \mathbb{E} \, e^{i \langle \xi, X \rangle} = \mathbb{E} \, e^{i \lvert \xi \rvert \langle \theta, X \rangle} = \mathbb{E} \, e^{i \lvert \xi \rvert \lvert X \rvert \theta_1} = \mathbb{E} \, e^{i \langle \xi , \lvert X \rvert \theta \rangle} . $$
By @prop:chf-vector-uniqueness, $X$ has the law of $\lvert X \rvert \, \theta$, where $\theta$ is independent of $\lvert X \rvert$. The length $0$ is allowed.

*The mixture for finite $n$.* Let $\mu_n$ be the law of $r_n = \lvert X^{(n)} \rvert / \sqrt n$, and let $Z$ be a standard Gaussian vector in $\mathbb{R}^k$. Let $n > k$. For a fixed value $r$ of $r_n$, the vector $(X_1, \ldots, X_k)$ has the law of the first $k$ coordinates of $r \sqrt n \, \theta$. By Part 3 and Tonelli's theorem, for every Borel function $f$ on $\mathbb{R}^k$ with $\lvert f \rvert \le 1$
$$ \Big\lvert \mathbb{E} f(X_1, \ldots, X_k) - \int \mathbb{E} f(rZ) \, d\mu_n(r) \Big\rvert \le \frac{40 k}{n} . $$

*No mass is lost.* Take $k = 1$ and $a > 0$. If $r_n > a$ and $\lvert Z \rvert > 1$, then $r_n \lvert Z \rvert > a$, and $\mathbb{P}(\lvert Z \rvert > 1) = 0.317 > \frac14$. So the last bound, for the indicator $f$ of $\lvert x \rvert > a$, gives
$$ \mathbb{P}(\lvert X_1 \rvert > a) \ge \tfrac14 \, \mathbb{P}(r_n > a) - \frac{40}{n} . $$
Here $\mathbb{P}(\lvert X_1 \rvert > a) \to 0$ as $a \to \infty$, and it does not depend on $n$. So the laws $\mu_n$ are tight. By Prokhorov's theorem (@thm:wconv-prokhorov) a subsequence converges weakly to a law $\mu$ on $[0, \infty)$.

*The limit.* Let $f$ be continuous with $\lvert f \rvert \le 1$. By dominated convergence $r \mapsto \mathbb{E} f(rZ)$ is continuous, and it is bounded. So along the subsequence the bound above gives $\mathbb{E} f(X_1, \ldots, X_k) = \int \mathbb{E} f(rZ) \, d\mu(r)$. The law $\mu$ does not depend on $k$, so this holds for each $k$, and it is the claim.

*The paper.* Its theorem is about finite sequences: if the law of $n$ variables is invariant under rotations, the law of the first $k$ is a mixture up to an error of the order $k/n$. The second step above proves this with the constant $40$. We cite, and do not prove, the better bound @eq:rvd-diaconis-freedman and the fact that the order $k/n$ is right.
:::

::: solution exr:rvd-greedy
1. With seed $1$ the function keeps $108$, $161$ and $214$ vectors. Each factor of $10$ in the number of tries adds about $53$ vectors, so the growth is logarithmic: the more vectors are kept, the smaller is the probability that a new one fits.
2. The proposition gives $e^{50 \cdot 0.09 / 4} = 3.08$, so $N = 3$. One reason is the tail bound, $2 e^{-2.25} = 0.21$ for one pair, while the true probability is $0.032$. With the true number the union bound still gives only $N = 8$. The main loss is the demand that the first $N$ random vectors have no bad pair at all. The greedy search throws bad vectors away.
3. In dimension $1$ all products are $\pm 1$. For $\varepsilon = 0.1$ and $n = 50$ a typical product is $1/\sqrt{50} = 0.14$, which is already too large, so almost every new vector is rejected. With $10{,}000$ tries only $12$ vectors are kept, while an orthonormal basis has $50$. By @ex:rvd-rank no method finds more than $\frac{50}{1 - 50 \cdot 0.01} = 100$.
:::

::: solution exr:rvd-lean-trace
The square of the norm is $\sum_i X_i^2$. The integral of the sum is the sum of the integrals, because each $X_i^2$ is integrable. The result is the trace of the matrix in `hiso`:

```lean
open MeasureTheory

example {Ω : Type*} {mΩ : MeasurableSpace Ω} {P : Measure Ω} {n : ℕ}
    {X : Ω → EuclideanSpace ℝ (Fin n)}
    (hint : ∀ i, Integrable (fun ω ↦ X ω i * X ω i) P)
    (hiso : (Matrix.of fun i j ↦ ∫ ω, X ω i * X ω j ∂P) = (1 : Matrix (Fin n) (Fin n) ℝ)) :
    ∫ ω, ‖X ω‖ ^ 2 ∂P = n := by
  have h : ∫ ω, ‖X ω‖ ^ 2 ∂P
      = Matrix.trace (Matrix.of fun i j ↦ ∫ ω, X ω i * X ω j ∂P) := by
    simp only [EuclideanSpace.real_norm_sq_eq, Matrix.trace, Matrix.diag, Matrix.of_apply]
    simp only [pow_two]
    exact integral_finsetSum _ fun i _ ↦ hint i
  rw [h, hiso, Matrix.trace_one, Fintype.card_fin]
```

The hypothesis `hint` makes the proof shorter, but it follows from `hiso`. In Lean the integral of a function that is not integrable has the value $0$, and the entries on the diagonal are $1$.
:::
