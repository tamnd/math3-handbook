---
title: Solutions
---

## Check yourself

::: answer chk:rmn-opening
1. The matrix is $\pm e f^{\mathsf T}$ with $e = (1, \ldots, 1) \in \mathbb{R}^m$ and $f = (1, \ldots, 1) \in \mathbb{R}^n$. It has the rank $1$ and the singular values $\sqrt{mn}, 0, \ldots, 0$.
2. Each entry has the square $1$, so the sum is $mn = 250{,}000$. The mean of the squares is $m = 1{,}000$, and its root is $31.6$.
:::

::: answer chk:rmn-covering
1. For $\varepsilon \le 1$ a ball of radius $\varepsilon$ holds only its centre, and all distances are at least $\varepsilon$. So $N = P = k$. For $\varepsilon > 1$ one ball holds all points, and no two points are allowed in a packing. So $N = P = 1$.
2. $9^{100} = 10^{100 \log_{10} 9}$, about $10^{95.4}$.
3. No. For $\varepsilon = 1.01$ the ball around $0$ covers $B$, so $N(B, \varepsilon) = 1$. The end points have the distance $2$, and the points of a net must be in $T$. So $N(T, \varepsilon) = 2$.
:::

::: answer chk:rmn-upper
1. The union bound needs the tail of $\langle Ax, y \rangle$ for vectors $x$ and $y$ that do not depend on $A$. For a net that depends on $A$ the points are random, and @eq:sgv-hoeffding-weights says nothing about them.
2. The nets have at most $17^n$ and $17^m$ points, and the factor of the lemma is $\frac43$. This gives $\frac83 \sqrt{\log 17} = 4.488\ldots$, so $4.5$ is enough.
3. For $2 e^{-t^2} < 1$, that is, $t > \sqrt{\log 2} = 0.83$.
:::

::: answer chk:rmn-two-sided
1. The matrix is one column with independent entries, $\mathbb{E} a_i^2 = 1$ and $s_1(A) = \lvert A \rvert$. The theorem says $\big\lvert \lvert A \rvert - \sqrt m \big\rvert \le CK^2(1 + t)$. Apart from the constants it is @thm:rvd-norm.
2. $K = \sqrt{8/3}$, for every $n$ (@thm:rvd-sphere).
3. $A = e X^{\mathsf T}$ with $\lvert e \rvert = \sqrt m$, so the singular values are $\sqrt m \, \lvert X \rvert, 0, \ldots, 0$. The rows are not independent, and the theorem does not apply.
:::

::: answer chk:rmn-chaos
1. For $B = (b)$ the left side is $b^2 \, \mathbb{E} X_1^4$ and the right side is $16 b^2 (\mathbb{E} X_1^2)^2$. The inequality is false if $\mathbb{E} X_1^4 > 16 (\mathbb{E} X_1^2)^2$ and $b \ne 0$.
2. The form is $\sum_i a_{ii} X_i^2 = \operatorname{tr} A$ in every case, so the probability is $0$ for each $t > 0$. The theorem gives only an exponential bound, because it uses the $\psi_2$ norm and not that the squares are constant.
3. $\mathbb{E} X_i X_j$ is $1$ for $i = j$ and $0$ otherwise. So the mean is $\operatorname{tr} A$.
:::

::: answer chk:rmn-communities
1. In Step 2. For $q = 0$ the two eigenvalues of $\bar A$ are equal, and the first eigenvector $e/\sqrt n$ has the same eigenvalue as $v/\sqrt n$. Each unit vector of the plane of $e$ and $v$ is then an eigenvector.
2. The laws of the table for $v$ and for $-v$ are the same.
3. Take $T = S + \delta y y^{\mathsf T}$ with a small $\delta > 0$. The largest eigenvalue is $1 + \delta$, with the eigenvector $y$, and $\lVert T - S \rVert = \delta$.
:::

::: answer chk:rmn-square
1. $G$ is one variable $g_1$ with the law $N(0, 1)$, and $s_1(G) = \lvert g_1 \rvert$. The exact probability $\mathbb{P}(\lvert g_1 \rvert \le \varepsilon)$ is at most $\sqrt{2/\pi} \, \varepsilon$. The bound of the theorem is four times this.
2. If $\nu$ depends on $G_1$, then $\langle G_1, \nu \rangle$ need not have the law $N(0, 1)$. For $\nu$ orthogonal to $G_1$ it is $0$.
3. $\lVert G^{-1} \rVert \ge \lvert G^{-1} e_1 \rvert$, and this has the law of $1/\lvert g_1 \rvert$. The density of $\lvert g_1 \rvert$ is at least a constant $a > 0$ on $[0, 1]$, so the mean is at least $\int_0^1 \frac as \, ds = \infty$.
:::

::: answer chk:rmn-computing
1. It returns $\lvert x \rvert = 1$, for each start and each $k$.
2. $1{,}000^{-1/(4k + 2)} \ge 0.99$ means $4k + 2 \ge \log 1{,}000 / \log(1/0.99) = 687.3$, so $k \ge 172$.
3. The list holds $1$, or $-1$, or both points, whose distance is $2 \ge 1$. Only the list of both is a net. The other lists occur if the first $R$ draws after the first point repeat it.
:::

## Exercises

::: solution exr:rmn-interval
The six points $0, 0.2, \ldots, 1$ have distances of at least $0.2$, and seven points would need the length $1.2$. So $P(T, 2\varepsilon) = 6$. In the same way $P(T, \varepsilon) = 11$. By @eq:rmn-packing $N(T, \varepsilon) \ge 6$, and the same six points are not a net, because $0.1$ has the distance $0.1$ from $0$ and $0.2$. But six points with steps of $0.18$ from $0.05$ to $0.95$ are a net. So $N(T, \varepsilon) = 6$. Five closed balls, around $0.1, 0.3, \ldots, 0.9$, cover $T$. Four closed balls have a total length of $0.8$ and do not.
:::

::: solution exr:rmn-row
The matrix has the rank $1$ (or $0$), so $s_1(A) = \lvert X \rvert$, and $s_n(A) = 0$ for $n \ge 2$. The lower bound of the theorem is at most $1 - 12K^2 \sqrt n < 0$ and says nothing. The upper bound is $\lvert X \rvert \le 1 + CK^2 (\sqrt n + t)$. If the coordinates are independent, @thm:rvd-norm says more: $\lvert X \rvert$ differs from $\sqrt n$ by a term of the order $K^2$. For a general isotropic $X$ a lower bound is false. The vector can be $0$ with a positive probability.
:::

::: solution exr:rmn-diagonal
1. $\lVert D \rVert = \max_i \lvert D_{ii} \rvert = 1$ in every case. The bound of @eq:rmn-upper has the order $\sqrt n$. The theorem does not use that most entries are $0$.
2. $\lVert D \rVert = \max_i \lvert g_i \rvert$ is at least $\max_i g_i$, and $\mathbb{E} \max_i g_i / \sqrt{2 \log n} \to 1$. By @prop:sgv-maximum $\mathbb{E} \max_i \lvert g_i \rvert \le \sqrt{2 \log(2n)}$. So $\mathbb{E} \lVert D \rVert / \sqrt{2 \log n} \to 1$.
:::

::: solution exr:rmn-equality
1. $T = \{0, 1\}$ and $\varepsilon = \frac12$. The two points have a distance of at least $2 \varepsilon = 1$, and no open ball of radius $\frac12$ around one of them holds the other.
2. Three points with all distances equal to $1$, and $\varepsilon = 1$. No two of them have a distance of at least $2$, and an open ball of radius $1$ holds only its centre.
:::

::: solution exr:rmn-packing
*First inequality.* If $N(T, d, \varepsilon) = \infty$, there is nothing to prove. If not, let $y_1, \ldots, y_N \in T$ be a net with $N = N(T, d, \varepsilon)$ points, and let $x_1, \ldots, x_k \in T$ have distances of at least $2 \varepsilon$. For each $x_i$ choose a $y_j$ with $d(x_i, y_j) < \varepsilon$. Two different points $x_i$ and $x_l$ do not get the same $y_j$, because then $d(x_i, x_l) < 2 \varepsilon$. So $k \le N$.

*Second inequality.* If $P(T, d, \varepsilon) = \infty$, there is nothing to prove. If not, the supremum of a set of whole numbers is attained, by points $x_1, \ldots, x_P \in T$ with distances of at least $\varepsilon$. A point $x \in T$ with a distance of at least $\varepsilon$ from all of them could be added. So there is none, the points $x_i$ are a net, and $N(T, d, \varepsilon) \le P$.
:::

::: solution exr:rmn-net-norm
The first inequality of each part is the inequality of Cauchy and Schwarz, $\lvert \langle Ax, y \rangle \rvert \le \lVert A \rVert \lvert x \rvert \lvert y \rvert$.

1. Let $M$ be the supremum over the nets. There are unit vectors $x$ and $y$ with $\langle Ax, y \rangle = \lVert A \rVert$, the first pair of singular vectors. Choose $x_0 \in \mathcal N$ and $y_0 \in \mathcal M$ with $\lvert x - x_0 \rvert \le \varepsilon$ and $\lvert y - y_0 \rvert \le \varepsilon$. Then
$$ \langle Ax, y \rangle = \langle Ax_0, y_0 \rangle + \langle A(x - x_0), y \rangle + \langle Ax_0, y - y_0 \rangle \le M + 2 \varepsilon \lVert A \rVert , $$
since $\lvert y \rvert = \lvert x_0 \rvert = 1$. So $(1 - 2 \varepsilon) \lVert A \rVert \le M$, and $1 - 2 \varepsilon > 0$.
2. An eigenvector for an eigenvalue of the largest absolute value has $\lvert \langle Sx, x \rangle \rvert = \lVert S \rVert$. Choose $x_0 \in \mathcal N$ with $\lvert x - x_0 \rvert \le \varepsilon$. The same three terms with $y = x$ and $y_0 = x_0$ give $\lVert S \rVert \le M + 2 \varepsilon \lVert S \rVert$.
:::

::: solution exr:rmn-cube
1. Take a largest set with distances of at least $r + 1$. Each point of the cube has a distance of at most $r$ from one of its points, or it could be added. So the balls with the radius $r$ cover the cube, and $2^n \le P(T, d_H, r + 1) \, V(n, r)$. If the distances are at least $2s + 1$, then the balls with the radius $s$ around the points are disjoint by the triangle inequality. So $P(T, d_H, 2s + 1) \, V(n, s) \le 2^n$.
2. Let $r = \lfloor n/4 \rfloor$. The number $2^{-n} V(n, r)$ is the probability that a sum of $n$ independent fair bits is at most $\frac n4 = \frac n2 - \frac n4$. By @thm:hoeffding it is at most $e^{-2 (n/4)^2/n} = e^{-n/8}$. So part 1 gives at least $e^{n/8}$ points with distances of at least $r + 1 > \frac n4$.
:::

::: solution exr:rmn-symmetric
We may assume $K > 0$. For a unit vector $x$, $\langle Sx, x \rangle = \sum_i S_{ii} x_i^2 + \sum_{i<j} S_{ij} \cdot 2 x_i x_j$ is a sum of independent terms. The squares of the weights have the sum $\sum_i x_i^4 + 4 \sum_{i<j} x_i^2 x_j^2 \le 2 \lvert x \rvert^4 = 2$. So @eq:sgv-hoeffding-weights gives $\mathbb{P}( \lvert \langle Sx, x \rangle \rvert \ge u) \le 2 e^{-u^2/(8K^2)}$. Let $\mathcal N$ be a $\frac14$-net of $S^{n-1}$ with at most $9^n$ points, and $u = K \sqrt{8 (n \log 9 + t^2)}$. By the union bound and @eq:rmn-net-symmetric, $\lVert S \rVert \le 2u$ with a probability of at least $1 - 2e^{-t^2}$. And $2u \le 2 \sqrt{8 \log 9} \, K (\sqrt n + t) \le 9K (\sqrt n + t)$.
:::

::: solution exr:rmn-decoupling
The products $X_i X_j$ and $X_i X_j'$ with $i \ne j$ are integrable. A convex function on $\mathbb{R}$ is bounded below by an affine one, so all means of $F$ below exist, possibly with the value $\infty$, and the order of two means can be changed.

1. For $i \ne j$ we have $\mathbb{E} \, \delta_i (1 - \delta_j) = \frac14$, and $b_{ii} = 0$. So $\langle X, BX \rangle = \mathbb{E}_\delta Y_\delta$ with $Y_\delta = 4 \sum_{i,j} \delta_i (1 - \delta_j) b_{ij} X_i X_j$. Jensen's inequality for the mean over $\delta$ gives $F(\langle X, BX \rangle) \le \mathbb{E}_\delta F(Y_\delta)$.
2. Take the mean over $X$: $\mathbb{E} F(\langle X, BX \rangle) \le \mathbb{E}_\delta \, \mathbb{E}_X F(Y_\delta)$. The mean over the $2^n$ values of $\delta$ is at most the largest value. So there is a set $I = \{ i : \delta_i = 1 \}$ with $\mathbb{E} F(\langle X, BX \rangle) \le \mathbb{E} F(Y_\delta)$. Here $Y_\delta = 4 \sum_{i \in I, j \notin I} b_{ij} X_i X_j$ depends on $(X_i)_{i \in I}$ and $(X_j)_{j \notin I}$, which are independent. If we replace the second family by $(X_j')_{j \notin I}$, the law of the sum stays the same. Call the new sum $Z$.
3. Let $\mathcal G$ be generated by $X_i$ for $i \in I$ and $X_j'$ for $j \notin I$. The other terms of $4 \langle X, BX' \rangle$ are multiples of $X_i X_j'$ with $i \notin I$ or $j \in I$. In the first case $X_i$ is independent of $\mathcal G$ and $X_j'$ and has the mean $0$, in the second case $X_j'$ is independent of $\mathcal G$ and $X_i$ and has the mean $0$. So each of these terms has the conditional mean $0$, and $\mathbb{E}[ 4 \langle X, BX' \rangle \mid \mathcal G ] = Z$. By @thm:cexp-conditional-jensen $\mathbb{E} F(Z) \le \mathbb{E} F(4 \langle X, BX' \rangle)$. If the right side is $\infty$, there is nothing to prove.
:::

::: solution exr:rmn-mean-norm
Let $a = 6K (\sqrt m + \sqrt n)$ and put $u = a + 6Kt$ in the integral. By @thm:rmn-upper with $C = 6$
$$ \mathbb{E} \lVert A \rVert \le a + 6K \int_0^\infty 2 e^{-t^2} \, dt = a + 6K \sqrt\pi \le 12K (\sqrt m + \sqrt n) , $$
because $\sqrt\pi < 2 \le \sqrt m + \sqrt n$.
:::

::: solution exr:rmn-lower
1. $\lVert G \rVert \ge \lvert G e_1 \rvert \ge \frac{1}{\sqrt m} \sum_{i=1}^m \lvert g_{i1} \rvert$ by the inequality of Cauchy and Schwarz. Since $\mathbb{E} \lvert g_{i1} \rvert = \sqrt{2/\pi}$, $\mathbb{E} \lVert G \rVert \ge \sqrt{2/\pi} \, \sqrt m$. The transpose gives $\sqrt{2/\pi} \, \sqrt n$. The mean of the two bounds is $\frac{1}{\sqrt{2\pi}} (\sqrt m + \sqrt n)$.
2. The first coordinate of $Gx$ is $\lvert G_1 \rvert$. The rows $G_2, \ldots, G_m$ are independent of $x$, so for each value of $G_1$ the other coordinates $\langle G_i, x \rangle$ are independent with the law $N(0, 1)$. So $\lvert Gx \rvert^2$ has the law of a sum of $n + (m - 1)$ squares of independent standard Gaussian variables. Its mean is $m + n - 1$, and $\lVert G \rVert \ge \lvert Gx \rvert$.
:::

::: solution exr:rmn-distance
Let $P$ be the orthogonal projection to the orthogonal complement of $H$, which has the dimension $k$. Then $\operatorname{dist}(X, H)^2 = \lvert PX \rvert^2 = \langle X, PX \rangle$, and its mean is $\sum_i P_{ii} = \operatorname{tr} P = k$. Also $\lVert P \rVert_F^2 = \operatorname{tr} P^{\mathsf T} P = k$ and $\lVert P \rVert = 1$. By @prop:sgv-norm $1 = \mathbb{E} X_i^2 \le K^2$, so $K \ge 1$.

Let $z = \operatorname{dist}(X, H)/\sqrt k$ and $\delta = t/\sqrt k$. If $\lvert z - 1 \rvert \ge \delta$, then $\lvert z^2 - 1 \rvert = \lvert z - 1 \rvert (z + 1) \ge \max(\delta, \delta^2)$, because $z + 1 \ge \max(1, \lvert z - 1 \rvert)$. So $\lvert \langle X, PX \rangle - k \rvert \ge u$ with $u = \max(t \sqrt k, t^2)$. In @eq:rmn-hanson-wright we have
$$ \frac{u^2}{K^4 k} \ge \frac{t^2}{K^4} \qquad \text{and} \qquad \frac{u}{K^2} \ge \frac{t^2}{K^2} \ge \frac{t^2}{K^4} . $$
This is @eq:rmn-distance with the same $c$.
:::

::: solution exr:rmn-low-rank
Let $X = \sum_{k \le r} s_k u_k v_k^{\mathsf T}$ be a singular value decomposition, where some $s_k$ can be $0$. Let $Y$ have the columns $s_k u_k$ and $Z$ the orthonormal columns $v_k$. Then $X = Y Z^{\mathsf T}$ and $\lVert Y \rVert_F = \lVert X \rVert_F \le 1$.

The matrices $Y$ form the unit ball of $\mathbb{R}^{mr}$ with the norm $\lVert \cdot \rVert_F$. The matrices $Z$ are in the unit ball of $\mathbb{R}^{nr}$ with the operator norm. In the proof of @eq:rmn-volume a ball of radius $\rho$ in $\mathbb{R}^d$ has the volume $\rho^d v$ for every norm. So there are nets inside these two sets for the radius $\varepsilon/2$, with at most $(1 + \frac4\varepsilon)^{mr} \le (\frac5\varepsilon)^{mr}$ and $(\frac5\varepsilon)^{nr}$ points. For $X = Y Z^{\mathsf T}$ choose $Y'$ and $Z'$ in the nets. Then
$$ \lVert Y Z^{\mathsf T} - Y' Z'^{\mathsf T} \rVert_F \le \lVert Y - Y' \rVert_F \lVert Z \rVert + \lVert Y' \rVert_F \lVert Z - Z' \rVert < \frac\varepsilon2 + \frac\varepsilon2 . $$
The matrices $Y' Z'^{\mathsf T}$ are in $R_r$, and there are at most $(5/\varepsilon)^{(m+n)r}$ of them.
:::

::: solution exr:rmn-density
1. By @lem:rmn-inverse $1/R$ has the law of $\lvert g_1 \rvert$, with the density $\sqrt{2/\pi} \, e^{-s^2/2}$ for $s > 0$. So $\mathbb{P}(R \le r) = \mathbb{P}(\lvert g_1 \rvert \ge 1/r)$, and $R$ has the density $\sqrt{2/\pi} \, r^{-2} e^{-1/(2r^2)}$ for $r > 0$. It falls only like $r^{-2}$.
2. For an orthogonal $U$, $(GU)^{-1} e_1 = U^{\mathsf T} G^{-1} e_1$. So the law of $z = G^{-1} e_1$ does not change under orthogonal maps. Let $V$ be a random orthogonal matrix with the Haar law (@thm:rmk-haar), independent of $G$. Then $z$ has the law of $Vz$. Given $z$, the law of $Vz/\lvert Vz \rvert$ does not change under rotations, so it is uniform on the sphere, and $\lvert Vz \rvert = \lvert z \rvert$. So the direction is uniform and independent of the length.
3. If $s_n(G) \le \varepsilon/\sqrt n$, then $\lVert G^{-1} \rVert_F \ge \lVert G^{-1} \rVert \ge \sqrt n/\varepsilon$, and one of the $n$ vectors $G^{-1} e_i$ has a length of at least $1/\varepsilon$. The union bound and @eq:rmn-inverse give $\mathbb{P}(s_n(G) \le \varepsilon/\sqrt n) \le \sqrt{2/\pi} \, n \, \varepsilon$. The random direction replaces the factor $n$ by $4$.
:::

::: solution exr:rmn-three-groups
1. $\bar A = q \, e e^{\mathsf T} + (p - q) \sum_a \mathbf{1}_a \mathbf{1}_a^{\mathsf T}$, where $\mathbf{1}_a$ is the vector with ones for the group $a$. On the span of the three vectors $\mathbf{1}_a$ the second part is $h$ times the identity. So the eigenvalues are $nq + h$ for $e$, $h$ twice, for the vectors of the span with the sum $0$, and $0$ for the rest. The eigenvalue $h$ is double, so the gap $\gamma$ of the theorem is $0$.
2. Let $\Lambda$ be the diagonal matrix of the three largest eigenvalues of $A$, so $AY = Y \Lambda$. By @cor:man-weyl they are at least $h - \lVert E \rVert \ge h/2$. Since $(I - \Pi) \bar A = 0$,
$$ (I - \Pi) Y \Lambda = (I - \Pi) A Y = (I - \Pi) E Y . $$
So $\lVert Y - \Pi Y \rVert \le \lVert E \rVert \, \lVert \Lambda^{-1} \rVert \le 2 \lVert E \rVert / h$.
3. The image of $\bar A$ is the span of the vectors $\mathbf{1}_a$, so the columns of $\Pi Y$ are constant on the groups. Write $\Pi Y = UM$, where $U$ has the orthonormal columns $\sqrt{3/n} \, \mathbf{1}_a$ and $M = U^{\mathsf T} Y$ is a $3 \times 3$ matrix. The row of $\sqrt n \, \Pi Y$ for the group $a$ is $\sqrt3$ times the row $a$ of $M$. Also $M^{\mathsf T} M = Y^{\mathsf T} \Pi Y = I - (Y - \Pi Y)^{\mathsf T} (Y - \Pi Y)$. If $\lVert E \rVert \le h/4$, the smallest eigenvalue of this is at least $1 - \frac14$. So two different rows have a distance of at least $\sqrt3 \cdot \sqrt{3/4} \cdot \sqrt2 = \frac{3}{\sqrt2} > 2$.

    The matrix $\sqrt n (Y - \Pi Y)$ has the rank at most $3$, so its Frobenius norm has a square of at most $3n (2 \lVert E \rVert/h)^2$. Each row with a length above $\frac12$ adds more than $\frac14$ to it. So there are fewer than $48 n \lVert E \rVert^2/h^2$ such rows. The proof of @eq:rmn-noise gives $\lVert E \rVert \le 6 \sqrt n$ for three groups too, with a probability of at least $1 - 2e^{-n}$. With $h = n(p - q)/3$ the number is then below $15{,}552/(p - q)^2$, a bound that does not depend on $n$. All other rows are within $\frac12$ of the row of their group, so people of one group are nearer to each other than to those of another group.
:::

::: solution exr:rmn-komlos
Let $X_1, \ldots, X_n$ be the rows, $V_k$ the span of $X_1, \ldots, X_k$, and $N = n - L$. The matrix is singular if and only if $X_{k+1} \in V_k$ for some $k \in \{0, \ldots, n - 1\}$.

1. In a subspace of dimension $d$ there are $d$ coordinates that determine each vector. So it contains at most $2^d$ vectors of signs. Since $X_{k+1}$ is independent of $V_k$ and $\dim V_k \le k$, $\mathbb{P}(X_{k+1} \in V_k) \le 2^{k-n}$. The sum over $k < N$ is below $2^{-L}$.
2. Choose $k$ coordinates with $a_i \ne 0$, say the first $k$, and fix the other signs. Then $\sum_{i \le k} a_i \varepsilon_i$ must be a fixed number $b$. We may change the signs of $a_i$ and $\varepsilon_i$ together, so let $a_i > 0$ for $i \le k$. Let $\mathcal S$ be the family of the sets $\{ i \le k : \varepsilon_i = 1 \}$ for the solutions. No set in $\mathcal S$ contains another one, because a larger set gives a larger sum. Add the elements of $\{1, \ldots, k\}$ one by one in a uniform random order. A fixed set with $j$ elements occurs on the way with the probability $1/\binom kj \ge 1/\binom{k}{\lfloor k/2 \rfloor}$. At most one set of $\mathcal S$ occurs. So $\mathcal S$ has at most $\binom{k}{\lfloor k/2 \rfloor}$ members. Each set has the probability $2^{-k}$, so the bound holds for all values of the other signs.

    The bound is $\frac12$ for $k = 1, 2$ and does not increase with $k$. It is also at most $1/\sqrt k$. For $k = 2m$ the square of $\binom{2m}{m} 4^{-m}$ is $\prod_{j \le m} \big( \frac{2j-1}{2j} \big)^2 \le \prod_{j \le m} \frac{2j-1}{2j} \cdot \frac{2j}{2j+1} = \frac{1}{2m+1}$, and for $k = 2m - 1$ the bound has the same value as for $2m$.
3. Suppose there is such a vector. Take one, $a$, with the least number $k \ge 1$ of nonzero coordinates, and let $S$ be their set. The first $N$ rows, restricted to $S$, form an $N \times k$ matrix. Its kernel has the dimension $1$. If not, a combination of two independent vectors of the kernel would have fewer nonzero coordinates. So $k - 1$ of the rows determine $a$ up to a factor, and the other $N - k + 1$ rows are independent of these and orthogonal to $a$. By part 2 this has a probability of at most $2^{-(N - k + 1)}$ for a fixed $S$ and fixed $k - 1$ rows. The union bound gives at most
$$ \sum_{1 \le k < n/20} \binom nk \binom{N}{k-1} 2^{-(N - k + 1)} \le \frac{n}{20} \, (20e)^{n/10} \, 2^{-0.95n + L} \le \frac{n}{20} \, 2^{L - 0.37n} \to 0 . $$
Here we used $\binom nk \le (en/k)^k$, which increases in $k \le n$, and $(20e)^{1/10} < 2^{0.58}$.

*The end.* Let $k \ge N$ and suppose that the event of part 3 holds and that $V_k \ne \mathbb{R}^n$. As in the proof of @lem:rmn-inverse there is a unit vector $a$ orthogonal to $V_k$ that is a measurable function of $X_1, \ldots, X_k$. It has at least $n/20$ nonzero coordinates, so part 2 gives the conditional probability of $X_{k+1} \in V_k$ the bound $\sqrt{20/n}$. Together
$$ \mathbb{P}(A \text{ is singular}) \le 2^{-L} + \frac{n}{20} \, 2^{L - 0.37n} + L \sqrt{\frac{20}{n}} \to 0 \qquad \text{for } L = \lceil \log n \rceil . $$
:::

::: solution exr:rmn-errors
1. The test of the package draws the tables with the seeds $0, \ldots, 19$.

| $p - q$ | $0.20$ | $0.16$ | $0.12$ | $0.08$ | $0.04$ |
| --- | --- | --- | --- | --- | --- |
| mean number of errors | $0$ | $0$ | $0.65$ | $14.5$ | $147.05$ |
| $n(p - q)/2$ | $40$ | $32$ | $24$ | $16$ | $8$ |

2. Without information the number is near $\frac n2 = 200$, a little below, because we take the better of two names. The errors grow fast when $n(p-q)/2$ comes near the norm $16$ of the noise. For $p - q = 0.08$ the two numbers are equal, and at $0.04$ more than a third of the people are in the wrong group.
:::

::: solution exr:rmn-lean-net
Split the form at $x$ into the form at the point $y$ of the net and two terms with $x - y$. Each of the two is at most $\lVert S \rVert \varepsilon$.

```lean
open scoped InnerProductSpace

example {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (S : E →L[ℝ] E) (N : Set E) (ε M : ℝ) (hε : ε < 1 / 2)
    (hS : ∃ x, ‖x‖ = 1 ∧ |⟪S x, x⟫_ℝ| = ‖S‖)
    (hN : ∀ x, ‖x‖ = 1 → ∃ y ∈ N, ‖y‖ = 1 ∧ ‖x - y‖ ≤ ε)
    (hM : ∀ y ∈ N, |⟪S y, y⟫_ℝ| ≤ M) :
    ‖S‖ ≤ M / (1 - 2 * ε) := by
  obtain ⟨x, hx, hSx⟩ := hS
  obtain ⟨y, hyN, hy, hxy⟩ := hN x hx
  have split : ⟪S x, x⟫_ℝ = ⟪S y, y⟫_ℝ + (⟪S (x - y), x⟫_ℝ + ⟪S y, x - y⟫_ℝ) := by
    rw [map_sub, inner_sub_left, inner_sub_right]
    ring
  have small : ‖S‖ * ‖x - y‖ ≤ ‖S‖ * ε := mul_le_mul_of_nonneg_left hxy (norm_nonneg S)
  have first : |⟪S (x - y), x⟫_ℝ| ≤ ‖S‖ * ε := by
    have h1 := abs_real_inner_le_norm (S (x - y)) x
    rw [hx, mul_one] at h1
    exact h1.trans ((S.le_opNorm (x - y)).trans small)
  have second : |⟪S y, x - y⟫_ℝ| ≤ ‖S‖ * ε := by
    have h1 := abs_real_inner_le_norm (S y) (x - y)
    have h2 := S.le_opNorm y
    rw [hy, mul_one] at h2
    exact h1.trans ((mul_le_mul_of_nonneg_right h2 (norm_nonneg _)).trans small)
  have total : ‖S‖ ≤ M + (‖S‖ * ε + ‖S‖ * ε) := by
    have h1 := abs_add_le ⟪S y, y⟫_ℝ (⟪S (x - y), x⟫_ℝ + ⟪S y, x - y⟫_ℝ)
    have h2 := abs_add_le ⟪S (x - y), x⟫_ℝ ⟪S y, x - y⟫_ℝ
    rw [← split, hSx] at h1
    linarith [hM y hyN]
  rw [le_div_iff₀ (by linarith)]
  linarith
```
:::
