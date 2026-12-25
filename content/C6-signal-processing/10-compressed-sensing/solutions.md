---
title: Solutions
---

## Check yourself

::: answer chk:cpsr-opening
1. The dimension is $256 - 64 = 192$.
2. All vectors with the support in $\{65, \dots, 256\}$ have the data $0$.
3. The formula $w = A^* (AA^*)^{-1} y$ shows that $w = A^* v$ for some $v$. If $Ah = 0$, then $\langle w, h \rangle = \langle v, Ah \rangle = 0$.
:::

::: answer chk:cpsr-null-space
1. For the matrix $(a \ \ b) \ne 0$ the null space holds $(b, -a)$. One of its two entries has at least half of the 1-norm. For the matrix $0$ it holds $e_1$.
2. Suppose that $Ah = 0$ with $h \ne 0$ and at most $2k$ nonzero entries. The $k$ largest entries have at least half of the 1-norm, which contradicts the property. So any $2k$ columns are independent.
3. The $k$ largest entries have the sum $k$, and half of the 1-norm is $\frac52$. So the property holds for $k = 1$ and $k = 2$.
:::

::: answer chk:cpsr-isometry
1. The squared norms are $1$, $1$ and $\frac14$, so $\delta_1 = \frac34$.
2. They are multiplied by $c^2$. The null space stays the same, and so does the null space property.
3. The difference is $2k$-sparse, so $\lVert x - z \rVert \le \frac{0.01}{\sqrt{0.9}} = 0.0105$.
:::

::: answer chk:cpsr-exact
1. In two places. No other set of $k$ indices has a larger 1-norm, and the entries in $S_1$ are at most the mean of the entries in $S_0$.
2. Here $k = 1$. Basis pursuit recovers every vector with one nonzero entry.
3. The bound is $\lVert h_{S_0} \rVert_1 \le \lVert h \rVert_1$. This is true for every vector.
:::

::: answer chk:cpsr-stable
1. Step 2 uses that $z$ has the smallest 1-norm. Step 3 uses only that $z$ satisfies the constraint. Steps 1 and 4 hold for every $z$, given the results of the steps before.
2. The second term becomes ten times as large. If $\varepsilon$ is too small, then $x$ may violate the constraint, and the theorem says nothing.
3. We have $\sigma_{25}(x)_1 = 75$, so the term is $4.1877 \cdot \frac{75}{5} = 62.8$. This is larger than $\lVert x \rVert = 10$, so the bound says nothing useful here.
:::

::: answer chk:cpsr-random
1. The entries of $A$ are independent with the mean $0$ and the variance $\frac1m$. So each entry of $Ax$ has the mean $0$ and the variance $\frac1m \lVert x \rVert^2$, and there are $m$ of them.
2. It grows by $24 \cdot 9 \cdot \log 10^4 = 1989.4$.
3. The data are $x_1, \dots, x_m$. All vectors with the support in $\{m + 1, \dots, N\}$ give the data $0$ and are lost.
:::

::: answer chk:cpsr-lower
1. The hypothesis is used for the differences $x_i - x_j$. They have up to $2k$ nonzero entries.
2. The data are $4, 12, 36$. So $H_1 = (4)$, and $H_2 = \begin{pmatrix} 4 & 12 \\ 12 & 36 \end{pmatrix}$ has the determinant $0$.
3. Two are enough. The first one is $x_i$, and the quotient $\frac{y_1}{y_0} = t_i$ gives the place.
:::

::: answer chk:cpsr-algorithms
1. The first step gives $H_k(A^{\mathsf T} y) = H_k(x) = x$ for $y = Ax$.
2. Each step multiplies the error by at most $0.2$, and $0.2^9 = 5.1 \cdot 10^{-7}$. So $9$ steps are enough.
3. Without this frequency one can add a constant to $g$. The other data and the total variation do not change.
:::

::: answer chk:cpsr-link-c5
1. There are $\frac{n(n-1)}{2}$ pairs of points and as many differences.
2. It is $5 \cdot 1995 = 9975$, which is about $1$ percent of the $10^6$ entries.
3. A wave $x_n = e^{2\pi i jn/N}$. All its Fourier coefficients except one are $0$, so we learn nothing about it until we measure that coefficient. This wave is not sparse.
:::

## Solutions

::: solution exr:cpsr-line
We have $|x_1| + |x_2| \ge \frac12 |x_1 + 2x_2| = 1$, with equality only for $x_1 = 0$. So the solution is $(0, 1)$. In the same way $(0, a)$ is the only solution for its data $2a$. The vector $(a, 0)$ with $a \ne 0$ is not recovered, because $(0, \frac a2)$ has the same data and a smaller 1-norm.
:::

::: solution exr:cpsr-delta-one
The squared norms are $1$ and $1.21$, so $\delta_1 = 0.21$. After a division by $d$ they are $\frac{1}{d^2}$ and $\frac{1.21}{d^2}$. The larger distance from $1$ is smallest when $1 - \frac{1}{d^2} = \frac{1.21}{d^2} - 1$. This gives $d^2 = 1.105$ and $d = 1.0512$. Then $\delta_1 = \frac{0.21}{2.21} = 0.095$.
:::

::: solution exr:cpsr-supports
The number is $\binom{256}{8} = 409\,663\,695\,276\,000$. A million tests a second take $4.1 \cdot 10^8$ seconds, which is $13$ years.
:::

::: solution exr:cpsr-net-count
The bound is $9^2 = 81$. For $n$ equally spaced points the worst point of the circle lies in the middle between two neighbors. Its angle to them is $\frac\pi n$, and its distance is $2 \sin \frac{\pi}{2n}$. For $n = 12$ this is $0.261$, and for $n = 13$ it is $0.241 < \frac14$. So $13$ points are enough.
:::

::: solution exr:cpsr-coherence
Let $x$ be $k$-sparse. Since $\lVert a_i \rVert = 1$,
$$ \big| \lVert Ax \rVert^2 - \lVert x \rVert^2 \big| = \Big| \sum_{i \ne j} \overline{x_i} x_j \langle a_i, a_j \rangle \Big| \le \mu \sum_{i \ne j} |x_i| |x_j| = \mu \Big( \Big( \sum_i |x_i| \Big)^2 - \sum_i |x_i|^2 \Big) . $$
By the Cauchy-Schwarz inequality $\big( \sum_i |x_i| \big)^2 \le k \lVert x \rVert^2$, because at most $k$ terms are nonzero. So the right side is at most $(k - 1) \mu \lVert x \rVert^2$.

For $S = \{i, j\}$ the matrix $A_S^* A_S$ has the diagonal entries $1$ and the other entries $\langle a_i, a_j \rangle$ and its conjugate. Its eigenvalues are $1 \pm |\langle a_i, a_j \rangle|$. The largest distance from $1$ over all pairs is $\mu$, so $\delta_2 = \mu$.
:::

::: solution exr:cpsr-disjoint
For $u = 0$ or $v = 0$ both sides are $0$. Both sides scale in the same way when we multiply $u$ or $v$ by a number, so let $\lVert u \rVert = \lVert v \rVert = 1$. The vectors $u + v$ and $u - v$ have their supports in one set with at most $t$ elements. For $\mathbb{K} = \mathbb{R}$, @eq:cpsr-isometry gives
$$ 4 \langle Au, Av \rangle = \lVert A(u+v) \rVert^2 - \lVert A(u-v) \rVert^2 \le (1 + \delta_t) \lVert u + v \rVert^2 - (1 - \delta_t) \lVert u - v \rVert^2 . $$
The right side is $4 \langle u, v \rangle + \delta_t (\lVert u + v \rVert^2 + \lVert u - v \rVert^2) = 4 \langle u, v \rangle + 4 \delta_t$. The lower bound $4 \langle u, v \rangle - 4\delta_t$ follows in the same way.

For $\mathbb{K} = \mathbb{C}$ the same computation holds for the real parts of the products. Choose $c \in \mathbb{C}$ with $|c| = 1$ such that $c \big( \langle Au, Av \rangle - \langle u, v \rangle \big)$ is real and at least $0$. We can move $c$ into one of the two vectors, which changes neither its norm nor its support. Then the number is equal to its real part, and so it is at most $\delta_t$.

If the supports are disjoint, then $\langle u, v \rangle = 0$.
:::

::: solution exr:cpsr-net
Let $q_1, \dots, q_n$ be points of the unit sphere with distances of at least $\rho$. The open balls of radius $\frac\rho2$ around them are disjoint, and they lie in the ball of radius $1 + \frac\rho2$ around $0$. Volumes in $\mathbb{R}^s$ grow with the power $s$ of the radius, so $n \big( \frac\rho2 \big)^s \le \big( 1 + \frac\rho2 \big)^s$. Hence $n \le \big( 1 + \frac2\rho \big)^s$.

So the possible numbers $n$ are bounded, and we can take $Q$ with $n$ as large as possible. If a point of the sphere had a distance of at least $\rho$ from all points of $Q$, we could add it to $Q$. This contradicts the choice of $n$, and only here do we use it.
:::

::: solution exr:cpsr-injective
Let $x$ and $z$ be $k$-sparse with $Ax = Az$. Then $x - z$ is $2k$-sparse, and $(1 - \delta_{2k}) \lVert x - z \rVert^2 \le \lVert A(x - z) \rVert^2 = 0$. So $x = z$.

Suppose that some $2k$ columns are dependent. Then there is $h \ne 0$ with $Ah = 0$ and at most $2k$ nonzero entries. We write $h = x - z$, where $x$ takes at most $k$ of these entries and $-z$ the others. So $x \ne z$ are $k$-sparse and have the same data. Conversely, if $x \ne z$ are $k$-sparse with $Ax = Az$, then $x - z$ shows that some $2k$ columns are dependent. Independent vectors in $\mathbb{K}^m$ number at most $m$, so $2k \le m$.
:::

::: solution exr:cpsr-prony-hand
The system is $3c_0 + 5c_1 = -9$ and $5c_0 + 9c_1 = -17$, with the solution $c_0 = 2$, $c_1 = -3$. The polynomial $z^2 - 3z + 2$ has the zeros $1$ and $2$. From $w_1 + w_2 = 3$ and $w_1 + 2w_2 = 5$ we get $w_1 = 1$ and $w_2 = 2$. So $y_j = 1 + 2 \cdot 2^j$, and the next number is $y_4 = 33$. The recurrence gives the same: $y_4 = 3 \cdot 17 - 2 \cdot 9 = 33$.
:::

::: solution exr:cpsr-large-constant
Take the matrix of @ex:cpsr-tetrahedron divided by $4$. Its null space is spanned by $(1, 1, 1, 1)$, so it has the null space property of order $1$. The eigenvalues for two columns are $\frac{1}{16} \cdot \frac23 = \frac{1}{24}$ and $\frac{1}{16} \cdot \frac43 = \frac{1}{12}$. So $\delta_2 = \frac{23}{24}$.

The theorem says that a small constant is sufficient for recovery. It does not say that it is necessary. The null space property does not depend on the scale of $A$, and $\delta_2$ does.
:::

::: solution exr:cpsr-quotient
The set $\{z : Az = w\}$ is closed and not empty, and we need only look at its part in a ball. So the minimum exists. It is $0$ only if $z = 0$ is allowed, which means $w = 0$.

For $c \ne 0$ the vectors with the image $cw$ are the vectors $cz$ with $Az = w$, so $\lVert cw \rVert_A = |c| \lVert w \rVert_A$. Let $z$ and $z'$ be vectors of smallest 1-norm for $w$ and $w'$. Then $A(z + z') = w + w'$, so $\lVert w + w' \rVert_A \le \lVert z + z' \rVert_1 \le \lVert w \rVert_A + \lVert w' \rVert_A$.
:::

::: solution exr:cpsr-concentration
1. For $\lambda < \frac12$ we substitute $u = \sqrt{1 - 2\lambda} \, g$:
$$ \mathbb{E} e^{\lambda g^2} = \frac{1}{\sqrt{2\pi}} \int_{-\infty}^{\infty} e^{-(1 - 2\lambda) g^2/2} \, dg = (1 - 2\lambda)^{-1/2} . $$

2. We have $\lVert Ax \rVert^2 = \frac1m \sum_{i=1}^m g_i^2$ with independent standard normal $g_i$. By @thm:chernoff-bound, with $0 < \lambda < \frac12$,
$$ \mathbb{P}( \lVert Ax \rVert^2 \ge 1 + t ) \le \big( e^{-\lambda (1 + t)} (1 - 2\lambda)^{-1/2} \big)^m . $$
For $\lambda = \frac{t}{2(1+t)}$ we have $1 - 2\lambda = \frac{1}{1+t}$, and the right side is $\exp\big( -\frac m2 (t - \log(1 + t)) \big)$. Since $\log(1 + t) \le t - \frac{t^2}{2} + \frac{t^3}{3}$ for $0 < t < 1$, it is at most $\exp\big( -m \big( \frac{t^2}{4} - \frac{t^3}{6} \big) \big)$.

3. We apply the same bound to the variables $-g_i^2$. For $\lambda > 0$,
$$ \mathbb{P}( \lVert Ax \rVert^2 \le 1 - t ) \le \big( e^{\lambda (1 - t)} (1 + 2\lambda)^{-1/2} \big)^m . $$
For $\lambda = \frac{t}{2(1 - t)}$ we have $1 + 2\lambda = \frac{1}{1 - t}$, and the right side is $\exp\big( \frac m2 (t + \log(1 - t)) \big)$. Since $\log(1 - t) \le -t - \frac{t^2}{2}$, it is at most $e^{-m t^2/4}$.

The sum of the two bounds is at most the right side of @eq:cpsr-concentration.
:::

::: solution exr:cpsr-prony
Let $s_1, \dots, s_r$ be the numbers $t_i$ with $x_i \ne 0$, and let $w_1, \dots, w_r$ be the values $x_i$. Let $V_n$ be the $n \times r$ matrix with the entries $s_l^{\,i}$ for $0 \le i < n$, and let $D$ have the diagonal $w_1, \dots, w_r$. The entry of $V_n D V_n^{\mathsf T}$ at $(i, j)$ is $\sum_l w_l s_l^{\,i+j} = y_{i+j}$, so $H_n = V_n D V_n^{\mathsf T}$.

1. The matrix $V_r$ is a square Vandermonde matrix of distinct numbers, so it is invertible (@prop:itp-vandermonde-det). Hence $H_r$ is a product of three invertible matrices. For $n > r$ the rank of $H_n$ is at most $r < n$.

2. Since $H_r$ is invertible, the system has exactly one solution. By @eq:cpsr-recurrence the coefficients of $\prod_l (z - s_l)$ solve it. So $p$ is this polynomial, and its zeros are $s_1, \dots, s_r$.

The $2k$ numbers determine $r$ as the largest $n \le k$ for which $H_n$ is invertible. If there is none, then $x = 0$. They determine $s_1, \dots, s_r$ as the zeros of $p$, and so the support. The first $r$ numbers form the system $V_r w = (y_0, \dots, y_{r-1})$, which has one solution.
:::

::: solution exr:cpsr-signs
1. We expand the powers. The mean of a product $\varepsilon_1^{a_1} \cdots \varepsilon_N^{a_N}$ is $0$ if some $a_j$ is odd, and $1$ otherwise. For the independent normal variables $g_j$ the mean is also $0$ if some $a_j$ is odd. Otherwise it is a product of even moments, and each of them is at least $1$, because $\mathbb{E} g_j^{2a} \ge (\mathbb{E} g_j^2)^a = 1$. The products appear with the same factors $\frac{(2q)!}{a_1! \cdots a_N!} x_1^{a_1} \cdots x_N^{a_N}$ in both powers, and these are at least $0$ when all $a_j$ are even. So $\mathbb{E} Z^{2q} \le \mathbb{E} g^{2q}$.

   We multiply by $\frac{\lambda^q}{q!}$ and add over $q$. For $0 \le \lambda < \frac12$ this gives $\mathbb{E} e^{\lambda Z^2} \le (1 - 2\lambda)^{-1/2}$. Now $\lVert Ax \rVert^2$ is the mean of $m$ independent copies of $Z^2$, and part 2 of @exr:cpsr-concentration gives the upper tail $\exp\big( -m \big( \frac{t^2}{4} - \frac{t^3}{6} \big) \big)$. For $t \le \frac12$ we have $\frac{t^3}{6} \le \frac{t^2}{12}$, so the exponent is at most $-\frac{m t^2}{6}$.

2. We have $\mathbb{E} Z^2 = 1$ and $\mathbb{E} Z^4 \le \mathbb{E} g^4 = 3$. So for $\lambda \ge 0$
$$ \mathbb{E} e^{-\lambda Z^2} \le 1 - \lambda + \tfrac32 \lambda^2 \le e^{-\lambda + 3\lambda^2/2} . $$
   By @thm:chernoff-bound for $-Z^2$, the probability of $\lVert Ax \rVert^2 \le 1 - t$ is at most $\exp\big( m (\lambda (1 - t) - \lambda + \frac32 \lambda^2) \big)$. For $\lambda = \frac t3$ the exponent is $m \big( -\frac{t^2}{3} + \frac{t^2}{6} \big) = -\frac{m t^2}{6}$.
:::

::: solution exr:cpsr-stable-exact
Let $x$ be $k$-sparse and let $z$ be a solution of basis pursuit for $y = Ax$. It solves @eq:cpsr-noisy with $\varepsilon = 0$, and $\sigma_k(x)_1 = 0$. So $\lVert z - x \rVert \le 0$ by @eq:cpsr-stable. By @thm:cpsr-null-space the matrix has the null space property of order $k$.

Now let $A$ have this property. If the null space is $\{0\}$, then $z = x$. Otherwise the quotient does not change when we scale $h$, and it is continuous on the unit vectors of the null space. So it has a largest value, and $\gamma < 1$. Let $S$ hold the $k$ largest entries of $x$, and let $h = z - x$. Step 2 of the proof of @thm:cpsr-stable-recovery holds here and gives
$$ \lVert h_{S^c} \rVert_1 \le \lVert h_S \rVert_1 + 2 \sigma_k(x)_1 \le \gamma \lVert h_{S^c} \rVert_1 + 2 \sigma_k(x)_1 . $$
So $\lVert h_{S^c} \rVert_1 \le \frac{2}{1 - \gamma} \sigma_k(x)_1$, and $\lVert h \rVert_1 \le (1 + \gamma) \lVert h_{S^c} \rVert_1$ is the claim.
:::

::: solution exr:cpsr-double
Let $x$ be $2k$-sparse. We cut it into $x = x_1 + x_2 + x_3 + x_4$, where the parts have disjoint supports with at most $\frac k2$ elements. For all $i, j$ the supports of $x_i$ and $x_j$ have together at most $k$ elements. By @lem:cpsr-disjoint,
$$ \big| \lVert Ax \rVert^2 - \lVert x \rVert^2 \big| \le \sum_{i,j=1}^{4} |\langle Ax_i, Ax_j \rangle - \langle x_i, x_j \rangle| \le \delta_k \Big( \sum_{i=1}^{4} \lVert x_i \rVert \Big)^2 \le 4 \delta_k \sum_{i=1}^{4} \lVert x_i \rVert^2 . $$
The last sum is $\lVert x \rVert^2$.
:::

::: solution exr:cpsr-fourier
1. The entry of $A^* A$ at $(n, p)$ is $\frac1m \sum_{l=1}^{m} e^{2\pi i j_l (n - p)/N}$. Each term has the mean $\frac1N \sum_{j=0}^{N-1} e^{2\pi i j(n-p)/N}$, which is $1$ for $n = p$ and $0$ otherwise. For $n = p$ all terms are $1$, so the squared norm of each column is $1$.

2. For $n \ne p$ the product $\langle a_n, a_p \rangle$ is the mean of $m$ independent numbers on the unit circle, and its expectation is $0$. The real parts lie in $[-1, 1]$. So Hoeffding's inequality bounds the probability that the real part has a size of at least $s$ by $2 e^{-m s^2/2}$, and the imaginary part in the same way. If $|\langle a_n, a_p \rangle| \ge \tau$, then one of the two parts has a size of at least $\frac{\tau}{\sqrt2}$. This has a probability of at most $4 e^{-m \tau^2/4}$.

   There are fewer than $\frac{N^2}{2}$ pairs. By the union bound, $\mu < \tau$ fails with a probability of at most $2 N^2 e^{-m\tau^2/4}$. For $\tau = \frac\delta k$ and $m \ge 4 k^2 \delta^{-2} \log \frac{2N^2}{\eta}$ this is at most $\eta$. If $\mu < \frac\delta k$, then $\delta_k \le (k - 1) \mu < \delta$ by @prop:cpsr-coherence.

3. A good report explains three points. First, $\delta_k$ is the size of a sum of $m$ independent random matrices, measured by the worst set of $k$ columns. Second, the authors compare this sum with one that has additional random signs, and bound it with nets of many sizes and not only one. Third, the sizes of these nets use that all entries of the Fourier matrix have the same size.
:::

::: solution exr:cpsr-polytopes
1. In the notation of @exr:cpsr-quotient, $AC$ is the unit ball of the norm $\lVert \cdot \rVert_A$ on the range of $A$. A point $w$ of it is a boundary point exactly when $\lVert w \rVert_A = 1$. For $w = Ax$ with $\lVert x \rVert_1 = 1$ this says that no solution of $Az = Ax$ has a smaller 1-norm than $x$.

2. A face of $C$ with $k$ corners is given by its corners $\sigma_i e_i$, $i \in S$, with $|S| = k$ and signs $\sigma_i$. So there are $2^k \binom Nk$ of them, one for each pair of a support and a sign pattern.

   Let $F$ be such a face, and let $x$ be a point of $F$ that lies on no smaller face. Suppose first that $x$ is recovered. By part 1, $Ax$ is a boundary point of $AC$. Let $G$ be the smallest face of $AC$ that contains it. The points of $C$ with an image in $G$ form a face $F'$ of $C$, and $F \subseteq F'$. If $F' \ne F$, then $Ax$ is also the image of a point of $F'$ that lies on no smaller face of $F'$, and this point is not $x$. It has the 1-norm $1$, so $x$ is not the only solution. Hence $F' = F$ and $AF = G$.

   Conversely, let $AF$ be a face of $AC$, and let $F$ hold all points of $C$ with an image in $AF$. Then every solution $z$ of basis pursuit for $Ax$ lies in $F$, so its support lies in $S$. A proper face of $AC$ lies on a hyperplane that misses $0$. So $k \le m$ by the hypothesis, the columns of $A_S$ are independent, and $z = x$.

   Every proper face $G$ of $AC$ with $k$ corners arises in this way. The points of $C$ with an image in $G$ form a face, and by the hypothesis its corners have independent images. So it also has $k$ corners. Hence the recovered pairs correspond to the proper faces of $AC$ with $k$ corners, and the share is the number of these faces divided by $2^k \binom Nk$.

3. A good report explains how one counts the faces of a random projection of $C$. The expected number of lost faces is a sum of products of angles. For $k$, $m$ and $N$ in fixed proportions each term grows or falls exponentially in $N$. The border is the curve where the largest exponent is $0$.
:::

::: solution exr:cpsr-sharp
1. Since $\lVert h \rVert = 1$, $P$ is the projection on the vectors orthogonal to $h$. So the null space of $A$ is spanned by $h$, and by $h' = (2, 1, 1)$. The vector $e_1 - \frac12 h' = (0, -\frac12, -\frac12)$ has the same data as $e_1$ and the same 1-norm.

2. From $P^2 = P$ we get $P_S^{\mathsf T} P_S = I - h_S h_S^{\mathsf T}$, where $h_S$ holds the entries of $h$ in $S$. The eigenvalues are $1$ and $1 - \lVert h_S \rVert^2$. If $S$ contains the first index, then $\lVert h_S \rVert^2 = \frac56$, and otherwise it is $\frac13$. So the smallest eigenvalue is $\frac16$ and the largest is $1$. For $A = cP$ they are $\frac{c^2}{6}$ and $c^2$. The larger distance from $1$ is smallest for $c^2 - 1 = 1 - \frac{c^2}{6}$, so $c^2 = \frac{12}{7}$ and $\delta_2 = \frac57 = 0.714$.

3. A good report explains that the same construction works with a vector $h$ in a higher dimension. It has $k$ large equal entries and many small equal entries, with the same 1-norm in both parts. The proportion of the two sizes is chosen so that the constant $\delta_{2k}$ comes as close to $\frac{1}{\sqrt2}$ as one likes.
:::

::: solution exr:cpsr-compute
The test `TestHalf` in `examples/C6/sensing/sensing_test.go` runs the experiment. The table gives the number of the $200$ vectors that come back at the smallest even $m$ with at least $100$, and at the even number before it.

| $k$ | $m$ | found | $m - 2$ | found | $k \log \frac{eN}{k}$ |
| --- | --- | --- | --- | --- | --- |
| $4$ | $22$ | $101$ | $20$ | $76$ | $20.6$ |
| $8$ | $38$ | $124$ | $36$ | $92$ | $35.7$ |
| $16$ | $60$ | $106$ | $58$ | $72$ | $60.4$ |

The formula lies within $3$ of the experiment in all three cases. When $k$ doubles, $m$ grows by a factor less than $2$, because the logarithm falls.
:::

::: solution exr:cpsr-lean
Mathlib knows when the determinant of a Vandermonde matrix is not $0$.

```lean
import Mathlib

example (t : Fin 4 → ℝ) (ht : Function.Injective t) :
    (Matrix.of fun i j : Fin 4 => t i ^ (j : ℕ)).det ≠ 0 :=
  Matrix.det_vandermonde_ne_zero_iff.mpr ht
```

The code was checked with Lean 4.36.0 and Mathlib.

So any $4$ of the columns $(1, t_i, t_i^2, t_i^3)$ are independent. By @exr:cpsr-injective, different $2$-sparse vectors have different data, and by @prop:cpsr-prony Prony's method finds them from these $4$ numbers.
:::
