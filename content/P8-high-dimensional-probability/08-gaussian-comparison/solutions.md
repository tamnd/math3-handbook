---
title: Solutions
---

## Check yourself

::: answer chk:gcp-opening
1. $\max(X_1, X_2) = \frac12 (X_1 + X_2) + \frac12 \lvert X_1 - X_2 \rvert$, and $X_1 - X_2 \sim N(0, a^2)$. So the mean is $\frac a2 \sqrt{2/\pi} = a/\sqrt{2\pi}$.
2. The first mean is $0$. The second is $\mathbb{E} \lvert \langle g, t \rangle \rvert = \lvert t \rvert \sqrt{2/\pi}$.
:::

::: answer chk:gcp-interpolation
1. With $f(x) = x^3$ we get $\mathbb{E} g^4 = 3 \, \mathbb{E} g^2$, and $f(x) = x$ gives $\mathbb{E} g^2 = 1$. So $\mathbb{E} g^4 = 3$.
2. $\mathbb{E} f(X)$ is at least $\mathbb{E} f(Y)$. The matrix $H$ of the second derivatives of $f$ is positive semidefinite, and so is $D = \Sigma^X - \Sigma^Y$. Then $\sum_{i,j} D_{ij} H_{ij} = \operatorname{tr}(D^{1/2} H D^{1/2}) \ge 0$, and $\phi' \ge 0$.
:::

::: answer chk:gcp-slepian
1. The hypotheses of @thm:gcp-slepian hold, so the probability is at least $\mathbb{P}(Y_i \le \tau \text{ for all } i) = \Phi(\tau)^n$.
2. We can exchange $X$ and $Y$, so @eq:gcp-slepian holds with equality for all $\tau_i$. The laws agree. This is no news, since equal variances and equal distances give equal covariance matrices.
:::

::: answer chk:gcp-sudakov-fernique
1. The variables $\frac a{\sqrt2} g_i$ have the distances $a$. So $\mathbb{E} \max_i X_i \le \frac a{\sqrt2} \mathbb{E} \max_i g_i$.
2. To write $p_i$ as $\sum_j p_i p_j$. This turns the diagonal terms $D_{ii} p_i$ into terms for pairs, and only the distances remain.
:::

::: answer chk:gcp-gordon
1. The tables $-X$ and $-Y$ satisfy the same hypotheses, and $\min_i \max_j (-X_{ij}) = - \max_i \min_j X_{ij}$. So $\mathbb{E} \max_i \min_j X_{ij} \ge \mathbb{E} \max_i \min_j Y_{ij}$.
2. Let $X_{11} \sim N(0, \sigma^2)$ and $Y_{11} \sim N(0, \eta^2)$. If $\sigma > \eta$, then @eq:gcp-gordon-law fails for each $\tau > 0$. If $\sigma < \eta$, it fails for each $\tau < 0$.
:::

::: answer chk:gcp-matrices
1. The two standard bases. They lie on unit spheres, so the mean of the largest entry is at most $\mathbb{E} \max_{j \le n} g_j + \mathbb{E} \max_{i \le m} h_i \le \sqrt{2 \log n} + \sqrt{2 \log m}$. The bound $\sqrt{2 \log(mn)}$ for $mn$ independent variables is better.
2. The proof takes a maximum over both spheres and never a minimum. Also $s_1(G) = s_1(G^{\mathsf T})$, so $m$ and $n$ have the same role.
:::

::: answer chk:gcp-sudakov
1. All distances are $\sqrt2$. So a ball of radius $1$ holds only its centre, and $N(T, d, 1) = \infty$.
2. No. The ball holds an infinite orthonormal sequence with the distances $\sqrt2$. By @prop:rmn-packing $N(B, \varepsilon) = \infty$ for $\varepsilon \le \frac1{\sqrt2}$.
:::

::: answer chk:gcp-width
1. A translation by $y$ adds the same $\langle g, y \rangle$ to every variable, and its mean is $0$. The absolute value prevents this step. For example $\{0\}$ and $\{y\}$ give $0$ and $\lvert y \rvert \sqrt{2/\pi}$.
2. We need $a_m - 5 \ge \sqrt{2 \log 100} = 3.035$. Since $a_{65} = 8.031$ and $a_{66} = 8.093$, this holds for $m \ge 66$.
:::

::: answer chk:gcp-computing
1. $K \ge 2 \log(200) \cdot 10^4$, so $K = 105{,}967$ samples.
2. The mean is still $w(T)$, since $\mathbb{E} \langle g, c \rangle = 0$. But the error bar then needs $\max_i \lvert t_i \rvert$ in place of $r$. For points far from $0$ the common term $\langle g, c \rangle$ gives an error of the order $\lvert c \rvert / \sqrt K$.
:::

## Exercises

::: solution exr:gcp-segment
A linear function on a segment has its maximum at an end point. So both sets have the width $\mathbb{E} \max(\langle g, x \rangle, \langle g, y \rangle) = \lvert x - y \rvert/\sqrt{2\pi}$, by the first answer above. Nothing changes.
:::

::: solution exr:gcp-opposite
The supremum is $\lvert \langle g, x \rangle \rvert$ in both cases, with the mean $\lvert x \rvert \sqrt{2/\pi}$. This agrees with @exr:gcp-segment for the distance $2 \lvert x \rvert$.
:::

::: solution exr:gcp-two
For $a \ge b$ the right side is $\frac12(a + b) + \frac12(a - b) = a$, and it is symmetric in $a$ and $b$. Since $g_1 - g_2 \sim N(0, 2)$, the mean of the maximum is $\frac12 \sqrt2 \sqrt{2/\pi} = 1/\sqrt\pi$.
:::

::: solution exr:gcp-sum
1. $\sup_{s, t} \langle g, s + t \rangle = \sup_s \langle g, s \rangle + \sup_t \langle g, t \rangle$, because $s$ and $t$ run independently. Both suprema are larger than $-\infty$, and they are bounded from below by integrable variables. So the means add, also when they are infinite.
2. The set is the sum of the segments from $-v_i$ to $v_i$. By part 1 and @exr:gcp-opposite the width is $\sqrt{2/\pi} \sum_i \lvert v_i \rvert$. The standard basis gives the cube and the width $n \sqrt{2/\pi}$.
:::

::: solution exr:gcp-parts
1. The products of $f$ and $f'$ with $\varphi$ and with $x \varphi$ are integrable, and $f(x) \varphi(x) \to 0$ for $x \to \pm\infty$, since $f$ and $f'$ have moderate growth. So
$$ \int x f(x) \varphi(x) \, dx = - \int f(x) \varphi'(x) \, dx = \int f'(x) \varphi(x) \, dx . $$
2. Fix all coordinates of $g$ but the one with the number $i$. Part 1 holds for the function of this coordinate. Integrate over the other coordinates. All integrals converge absolutely, since the functions have moderate growth, so Fubini's theorem (@thm:fub-fubini) gives the claim.
3. Let $A = \Sigma^{1/2}$ and $h(z) = f(Az)$. Since $\lvert Az \rvert \le \lVert A \rVert \lvert z \rvert$, the function $h$ and its derivatives $\partial_l h(z) = \sum_j A_{jl} \, \partial_j f(Az)$ have moderate growth. The vector $X$ has the law of $Ag$ (@prop:lind-gaussian-linear). By part 2
$$ \mathbb{E} X_i f(X) = \sum_l A_{il} \, \mathbb{E} g_l h(g) = \sum_l \sum_j A_{il} A_{jl} \, \mathbb{E} \, \partial_j f(Ag) = \sum_j \Sigma_{ij} \, \mathbb{E} \, \partial_j f(X) , $$
because $A A^{\mathsf T} = \Sigma$.
:::

::: solution exr:gcp-mean-length
1. $a_k a_{k+1} = 2 \, \Gamma(\frac k2 + 1)/\Gamma(\frac k2) = k$. By Jensen's inequality $a_k^2 \le \mathbb{E} \lvert g^{(k)} \rvert^2 = k$. A further coordinate makes the vector longer, so $a_{k-1} \le a_k$ and $a_k^2 \ge a_{k-1} a_k = k - 1$ for $k \ge 2$. For $k = 1$ the lower bound is $0$.
2. Put $x = k - \frac12$ and $y = k + \frac12$. Then $b_k = x + \frac1{8x}$, $b_{k+1} = y + \frac1{8y}$, $xy = k^2 - \frac14$ and $x^2 + y^2 = 2xy + 1$. So
$$ b_k b_{k+1} = xy + \frac{x^2 + y^2}{8xy} + \frac1{64xy} = k^2 - \frac14 + \frac14 + \frac18 \cdot \frac1{xy} + \frac1{64xy} = k^2 + \frac9{64k^2 - 16} . $$
So $q_k q_{k+1} = k^2/(b_k b_{k+1}) = \big( 1 + \frac9{k^2(64k^2 - 16)} \big)^{-1}$. This number increases with $k$, so $q_{k+1} q_{k+2} > q_k q_{k+1}$ and $q_{k+2} > q_k$. By part 1 $a_k^2/k \to 1$, so $q_k \to 1$. An increasing sequence $q_k, q_{k+2}, q_{k+4}, \ldots$ with the limit $1$ has all terms below $1$. So $a_k^2 < b_k$.
3. By part 1 $a_{k+1} - a_k = (k - a_k^2)/a_k$. This is larger than $(k - b_k)/\sqrt{b_k}$. With $x = k - \frac12$ we have $k - b_k = \frac12 - \frac1{8x} = \frac{4x - 1}{8x}$. On the other side $\sqrt{k+1} - \sqrt k = 1/(\sqrt{k+1} + \sqrt k)$ and $(\sqrt{k+1} + \sqrt k)^2 \ge 4k + 1 = 4x + 3$. So it is enough that $(4x - 1)^2 (4x + 3) \ge 64 x^2 b_k = 64x^3 + 8x$, which is $16x^2 - 28x + 3 \ge 0$. This holds for $x \ge \frac52$, that is, for $k \ge 3$. The numbers $\sqrt k - a_k$ for $k = 1, 2, 3$ are $0.202$, $0.161$ and $0.136$.
:::

::: solution exr:gcp-width-rules
1. The supremum over a larger set is larger. For each $g$ the function $t \mapsto \langle g, t \rangle$ is continuous, so its suprema over $T$ and over the closure agree. For a convex combination $\sum_i \lambda_i \langle g, t_i \rangle \le \max_i \langle g, t_i \rangle$, so the convex hull gives no larger value.
2. $\sup_{t \in T} \langle g, Ut + y \rangle = \sup_{t \in T} \langle U^{\mathsf T} g, t \rangle + \langle g, y \rangle$. The vector $U^{\mathsf T} g$ has the law of $g$, and $\mathbb{E} \langle g, y \rangle = 0$. For $a \ge 0$ the supremum over $aT$ is $a \sup_T \langle g, t \rangle$, and for $a < 0$ it is $\lvert a \rvert \sup_T \langle -g, t \rangle$, where $-g$ has the law of $g$.
3. The supremum over $s$ and $t$ is $\sup_t \langle g, t \rangle + \sup_s \langle -g, s \rangle$. Both have the mean $w(T)$.
4. For two points $s, t \in T$ we have $w(T) \ge w(\{s, t\}) = \lvert s - t \rvert/\sqrt{2\pi}$ by rule 1 and @exr:gcp-segment. Take the supremum. By rule 3 and $\langle g, s - t \rangle \le \lvert g \rvert \Delta(T)$ we have $w(T) \le \frac12 \Delta(T) \, \mathbb{E} \lvert g \rvert \le \frac{\sqrt n}2 \Delta(T)$.
5. Let $g'$ be a standard Gaussian vector in $\mathbb{R}^k$. The processes $\langle g', \psi(t) \rangle$ and $\langle g, t \rangle$ on $T$ have the canonical metrics $\lvert \psi(s) - \psi(t) \rvert$ and $\lvert s - t \rvert$. So the claim is @thm:gcp-sudakov-fernique.
:::

::: solution exr:gcp-sparse
1. For a fixed $J$ the supremum of $\langle g, x \rangle$ over the unit vectors that are $0$ outside $J$ is $\lvert g_J \rvert$. A vector with fewer coordinates that are not zero belongs to some $J$ too.
2. For $0 < q \le 1$ the binomial formula gives $\binom ns q^s \le (1 + q)^n \le e^{nq}$. Put $q = s/n$. This is the bound. The function $g \mapsto \lvert g_J \rvert$ is $1$-Lipschitz with the mean $a_s \le \sqrt s$. By @thm:lsi-herbst the variables $\lvert g_J \rvert - a_s$ satisfy the hypothesis of @prop:sgv-maximum with $\sigma = 1$. So
$$ w(T_s) \le a_s + \sqrt{2 \log \tbinom ns} \le \sqrt s + \sqrt{2 s \log(en/s)} . $$
3. Since $s \le n$, we have $\log(en/s) \ge 1$ and $\sqrt s \le \sqrt{s \log(en/s)}$. So $C = 1 + \sqrt2$ is enough.
:::

::: solution exr:gcp-cross-cover
1. By @thm:gcp-sudakov and part 3 of @prop:gcp-width-table $c \, \varepsilon \sqrt{\log N(K, \varepsilon)} \le \sqrt{2 \log(2n)}$, so $\log N(K, \varepsilon) \le 2 \log(2n)/(c \varepsilon)^2$. The set $\frac12 K$ has the diameter $1$ and $2n$ vertices, and $N(K, \varepsilon) = N(\frac12 K, \frac\varepsilon2)$. So @lem:gcp-maurey gives $\log N(K, \varepsilon) \le \lceil 4/\varepsilon^2 \rceil \log(2n)$. The two bounds have the same form.
2. Two different vertices have a distance of at least $\sqrt2 \ge 2 \varepsilon$. So @prop:rmn-packing gives $N(K, \varepsilon) \ge P(K, 2\varepsilon) \ge 2n$.
:::

::: solution exr:gcp-maurey
Let $x = \sum_i \lambda_i v_i$ and let $Z$ be $v_i$ with probability $\lambda_i$, so that $\mathbb{E} Z = x$. For an independent copy $Z'$
$$ \mathbb{E} \lvert Z - Z' \rvert^2 = \mathbb{E} \lvert Z - x \rvert^2 + \mathbb{E} \lvert Z' - x \rvert^2 - 2 \, \mathbb{E} \langle Z - x, Z' - x \rangle = 2 \, \mathbb{E} \lvert Z - x \rvert^2 , $$
since the last mean is $0$. The diameter is at most $1$, so $\mathbb{E} \lvert Z - x \rvert^2 \le \frac12$. Let $k = \lceil 1/\varepsilon^2 \rceil$, and let $Z_1, \ldots, Z_k$ be independent copies of $Z$. The mixed terms again have the mean $0$, so
$$ \mathbb{E} \Big\lvert \frac1k \sum_{i=1}^k Z_i - x \Big\rvert^2 = \frac1k \, \mathbb{E} \lvert Z - x \rvert^2 \le \frac1{2k} \le \frac{\varepsilon^2}2 < \varepsilon^2 . $$
So for some choice of the vertices the mean of $k$ of them has a distance smaller than $\varepsilon$ from $x$. The means of $k$ vertices are points of $K$, and there are at most $V^k$ of them. They do not depend on $x$, so they are the centres of a cover of $K$.
:::

::: solution exr:gcp-variances
1. For $n = 1$ there is no condition. Let $X_1 = 2 g_1$ and $Y_1 = g_1$. Then $\mathbb{P}(X_1 \le \tau) < \mathbb{P}(Y_1 \le \tau)$ for $\tau > 0$. For $n = 2$ let $X = (2g_1, 2g_2)$ and $Y = (g_1, g_2)$. Both covariances of the pair are $0$, and the means of the maxima are $2/\sqrt\pi$ and $1/\sqrt\pi$.
2. For $i \ne j$ we have $\lVert X_i - X_j \rVert_{L^2}^2 = \mathbb{E} X_i^2 + \mathbb{E} X_j^2 - 2 \, \mathbb{E} X_i X_j \le \mathbb{E} Y_i^2 + \mathbb{E} Y_j^2 - 2 \, \mathbb{E} Y_i Y_j = \lVert Y_i - Y_j \rVert_{L^2}^2$. So @thm:gcp-sudakov-fernique applies.
:::

::: solution exr:gcp-absolute
1. The first inequality holds since $a \le \lvert a \rvert$. We have $\sup_t \lvert \langle g, t \rangle \rvert = \max( \sup_t \langle g, t \rangle, \sup_t \langle -g, t \rangle )$. If $0 \in T$, both numbers are at least $0$, so the maximum is at most their sum. The sum has the mean $2 w(T)$.
2. Apply part 1 to $T - t_0$, which has the width $w(T)$, and use $\lvert \langle g, t \rangle \rvert \le \lvert \langle g, t - t_0 \rangle \rvert + \lvert \langle g, t_0 \rangle \rvert$.
3. Let $T$ be the segment from $0$ to $x \ne 0$. Then $w(T) = \lvert x \rvert/\sqrt{2\pi}$, and $\overline w(T) = \mathbb{E} \lvert \langle g, x \rangle \rvert = \lvert x \rvert \sqrt{2/\pi} = 2 w(T)$.
:::

::: solution exr:gcp-chevet-norms
1. Take the unit spheres $T = S^{n-1}$ and $S = S^{m-1}$. Then $r(T) = r(S) = 1$, and the right side is $a_n + a_m \le \sqrt n + \sqrt m$.
2. The column $j$ is $G e_j$, and its length is $\max_{\lvert y \rvert \le 1} \langle G e_j, y \rangle$. Let $T$ be the ball of $\ell^1$ in $\mathbb{R}^n$ and $S$ the unit ball of $\mathbb{R}^m$. Both hold $0$, and $r(T) = r(S) = 1$. The right side is $\mathbb{E} \max_j \lvert g_j \rvert + a_m \le \sqrt{2 \log(2n)} + \sqrt m$. The supremum on the left is at least the largest length of a column, since $e_j \in T$.
3. Both sets are cubes, with $r(T) = \sqrt n$ and $r(S) = \sqrt m$. The bound is
$$ \sqrt m \, n \sqrt{2/\pi} + \sqrt n \, m \sqrt{2/\pi} = \sqrt{2/\pi} \, \sqrt{mn} \, (\sqrt n + \sqrt m) . $$
:::

::: solution exr:gcp-polytope-volume
The set $\frac12 K$ is the convex hull of $V$ points, and its diameter is at most $1$. For $\varepsilon > 0$ it lies in a union of at most $V^{4/\varepsilon^2 + 1}$ balls of radius $\frac\varepsilon2$, by @lem:gcp-maurey with $\frac\varepsilon2$ and $\lceil 4/\varepsilon^2 \rceil \le 4/\varepsilon^2 + 1$. So $K$ lies in as many balls of radius $\varepsilon$, and
$$ \frac{\operatorname{vol}(K)}{\operatorname{vol}(B)} \le V^{4/\varepsilon^2 + 1} \varepsilon^n = \exp\Big( \frac{4 \log V}{\varepsilon^2} + \log V + n \log \varepsilon \Big) . $$
Choose $\varepsilon = 4 \sqrt{(\log V)/n}$. The first term is $\frac n4$, and the second is at most $\frac n4$ by hypothesis. So the right side is at most $(\sqrt e \, \varepsilon)^n$, which is @eq:gcp-polytope-volume.
:::

::: solution exr:gcp-section
Let $T = \{ x \in S^{n-1} : \sum_i \lvert x_i \rvert \le 1/\rho \}$. This set is closed. If it is not empty, then $\rho T$ is a subset of $K$, so
$$ w(T) \le \frac1\rho \, w(K) \le \frac{\sqrt{2 \log(2n)}}\rho = \frac{a_m}2 . $$
By @thm:gcp-escape $E$ misses $T$ with a probability of at least $1 - e^{-(a_m/2)^2/2} = 1 - e^{-a_m^2/8}$. If $T$ is empty, this is trivial. Suppose that $E$ misses $T$, and let $x \in K \cap E$ with $x \ne 0$. Then $x/\lvert x \rvert \in E$ is not in $T$, so $\sum_i \lvert x_i \rvert > \lvert x \rvert/\rho$. The left side is at most $1$, and $\lvert x \rvert < \rho$.
:::

::: solution exr:gcp-dvoretzky
1. $L$ is an intersection of closed half-spaces, and $0 \in L$. For $y \in L$ we have $\lvert y \rvert^2 = \langle y, y \rangle \le \lVert y \rVert \le b \lvert y \rvert$, so $\lvert y \rvert \le b$.
2. Use @lem:gcp-product for the $n \times k$ matrix $G$, with $\lvert x \rvert = 1$, $x \in \mathbb{R}^k$ and $y \in L$. Here $g \in \mathbb{R}^k$ and $h \in \mathbb{R}^n$, so $A_{xy} = \langle Gx, y \rangle + \lvert y \rvert \gamma$ and $B_{xy} = \lvert y \rvert \langle g, x \rangle + \langle h, y \rangle$. As in the proof of @thm:gcp-chevet
$$ \mathbb{E} \max_x \lVert Gx \rVert \le \mathbb{E} \max_{x, y} B_{xy} \le \mathbb{E} ( b \lvert g \rvert + \lVert h \rVert ) \le b \sqrt k + M . $$
For the minimum, @thm:gcp-gordon for finite sets and a limit as in the proof of @thm:gcp-gaussian-matrix give $\mathbb{E} \min_x \max_y B_{xy} \le \mathbb{E} \min_x \max_y A_{xy}$. The right side is at most $\mathbb{E} \min_x \lVert Gx \rVert + b \, \mathbb{E} \max(\gamma, 0) = \mathbb{E} \min_x \lVert Gx \rVert + b/\sqrt{2\pi}$. On the left take the $y$ with $\langle h, y \rangle = \lVert h \rVert$. Then $B_{xy} \ge \lVert h \rVert - b \lvert g \rvert$ for all $x$, so the left side is at least $M - b \sqrt k$. Since $1/\sqrt{2\pi} < 1 \le \sqrt k$, the claim follows.
3. The functions $G \mapsto \min_x \lVert Gx \rVert$ and $G \mapsto \max_x \lVert Gx \rVert$ are $b$-Lipschitz, because $\big\lvert \lVert Gx \rVert - \lVert G'x \rVert \big\rvert \le b \lvert (G - G')x \rvert \le b \lVert G - G' \rVert_F$. By @thm:lsi-herbst with the deviation $b \sqrt k$ we have, up to a probability of $2 e^{-k/2}$,
$$ (1 - \varepsilon) M \le M - 3b \sqrt k \le \lVert Gx \rVert \le M + 2b \sqrt k \le (1 + \varepsilon) M \qquad (\lvert x \rvert = 1) . $$
Also $M \le b \, \mathbb{E} \lvert g \rvert \le b \sqrt n$, so $\sqrt k \le \frac\varepsilon3 \sqrt n$ and $k \le n$. By @thm:gcp-gaussian-matrix with $t = \sqrt k$ we have $(1 - \varepsilon) \sqrt n \le \lvert Gx \rvert \le (1 + \varepsilon) \sqrt n$ for all unit vectors $x$, up to a probability of $2 e^{-k/2}$. Since $4 e^{-3/2} < 1$, there is a matrix $G$ with both properties. Its range $E$ has the dimension $k$. For $z = Gx \in E$ divide the first line by the second.
4. $\sum_i \lvert x_i \rvert \le \sqrt n \lvert x \rvert$, so $b = \sqrt n$, and $M = n \sqrt{2/\pi}$. So $k \le \frac{2}{9\pi} \varepsilon^2 n$ is allowed. The dimension of the round sections is proportional to $n$.
:::

::: solution exr:gcp-compute
1. The variance of $\sum_i X_i$ is $n + n(n-1) \rho \ge 0$, so $\rho \ge -\frac1{n-1} = -\frac19$, and $\rho \le 1$. For such $\rho$ let $\bar g = \frac1n \sum_i g_i$ and
$$ X_i = \sqrt{1 - \rho} \, (g_i - \bar g) + \sqrt{\tfrac{1 + (n-1)\rho}n} \; g_0 . $$
The variances are $(1 - \rho)(1 - \frac1n) + \frac{1 + (n-1)\rho}n = 1$, and the covariances are $-\frac{1-\rho}n + \frac{1 + (n-1)\rho}n = \rho$. Since $\bar g$ and $g_0$ have mean $0$ and are the same for all $i$, the mean of the maximum is $\sqrt{1 - \rho} \; \mathbb{E} \max_i g_i$.
2. The formula gives $1.622$, $1.539$, $1.333$, $1.088$, $0.769$ and $0$. The maximum has a variance of at most $1$ (@thm:lsi-poincare), so the standard deviation of a mean of $100{,}000$ samples is at most $0.0032$.
:::

::: solution exr:gcp-lean-smooth
The number $M$ is one of the $x_i$, so the sum is at least $e^{\beta M}$, and each term is at most $e^{\beta M}$. The logarithm keeps these inequalities.

```lean
example {n : ℕ} (x : Fin n → ℝ) (β M : ℝ) (hβ : 0 < β)
    (hM : IsGreatest (Set.range x) M) :
    M ≤ 1 / β * Real.log (∑ i, Real.exp (β * x i)) ∧
      1 / β * Real.log (∑ i, Real.exp (β * x i)) ≤ M + Real.log n / β := by
  obtain ⟨⟨k, hk⟩, h⟩ := hM
  have hx : ∀ i, x i ≤ M := fun i => h ⟨i, rfl⟩
  have hn : (0 : ℝ) < n := by exact_mod_cast k.pos
  have h1 : Real.exp (β * M) ≤ ∑ i, Real.exp (β * x i) := by
    rw [← hk]
    exact Finset.single_le_sum (f := fun i => Real.exp (β * x i))
      (fun i _ => (Real.exp_pos _).le) (Finset.mem_univ k)
  have h2 : ∑ i, Real.exp (β * x i) ≤ n * Real.exp (β * M) := by
    calc ∑ i, Real.exp (β * x i) ≤ ∑ _i : Fin n, Real.exp (β * M) :=
          Finset.sum_le_sum fun i _ =>
            Real.exp_le_exp.2 (mul_le_mul_of_nonneg_left (hx i) hβ.le)
      _ = n * Real.exp (β * M) := by simp
  have h3 : β * M ≤ Real.log (∑ i, Real.exp (β * x i)) := by
    rw [← Real.log_exp (β * M)]
    exact Real.log_le_log (Real.exp_pos _) h1
  have h4 : Real.log (∑ i, Real.exp (β * x i)) ≤ Real.log n + β * M := by
    rw [← Real.log_exp (β * M), ← Real.log_mul hn.ne' (Real.exp_pos _).ne',
      Real.log_exp]
    exact Real.log_le_log ((Real.exp_pos _).trans_le h1) h2
  constructor
  · rw [one_div, ← div_eq_inv_mul, le_div_iff₀ hβ]; linarith
  · rw [one_div, ← div_eq_inv_mul, div_le_iff₀ hβ, add_mul,
      div_mul_cancel₀ _ hβ.ne']; linarith
```
:::
