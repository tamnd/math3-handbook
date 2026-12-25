---
title: Answers and solutions
---

## Check yourself

::: answer chk:mahl-opening
1. The determinant is $2 \cdot \frac12 - 0 = 1$. Since $(0, 1) = 2(1, \frac12) - (2, 0)$, the point is in the lattice. The numbers $2$ and $-1$ have no common factor, so the vector is primitive.
2. The mean depends only on the volume of $B$. Two sets of the same volume give the same mean, whatever their shapes are.
3. In dimension $1$ the only lattice of covolume $1$ is $\mathbb{Z}$. There is no random choice, and the number of nonzero integers in a set is not its length.
:::

::: answer chk:mahl-lattices
1. In $\mathbb{Z}$ and in $\mathbb{R}$ the answer is the same: the groups $m\mathbb{Z}$ with $m \ge 1$. The quotients have $m$ elements and length $m$. The group $\{0\}$ has an infinite covolume in both.
2. A discrete subgroup is closed, and here it is compact and discrete, so it is finite. The set $F = G$ meets each coset in $|\Gamma|$ points, so $\operatorname{covol}(\Gamma) = 1/|\Gamma|$ by @lem:mahl-count.
3. By @eq:mahl-unfold the measure $\lambda$, and so the covolume, is multiplied by $5$.
:::

::: answer chk:mahl-modular
1. $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ and $\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$, or their negatives.
2. The area of the part $y > 2$ is $\int_2^\infty dy/y^2 = \frac12$. The share is $\frac12 \cdot \frac3\pi \approx 0.4775$.
3. For $|\tau| = 1$ the vector $\tau$ is as short as $1$. Then the basis with the first vector $\tau$ can also have its shape in $\mathcal{F}$. In fact $\tau \mapsto -1/\tau$ maps the arc to itself.
:::

::: answer chk:mahl-siegel
1. Here $a_1 = 1$, $a_2 = \frac{\sqrt3}{2}$ and $n_{12} = \frac12$. So $a_1/a_2 = \frac{2}{\sqrt3}$, and both conditions hold with equality. The covolume does not matter for them.
2. The proof uses $|w| \ge |v_1|$ for all nonzero $w \in \Lambda$. This gives @eq:mahl-projection, and hence the lower bound for $a_2/a_1$.
3. The numbers $i(n - i)$ are $3$, $4$, $3$. The bound is $\frac{1}{36}(\frac{2}{\sqrt3})^{10} = \frac{1}{36}(\frac43)^5 \approx 0.1171$.
:::

::: answer chk:mahl-criterion
1. For $c > (4/3)^{1/4}$, by @cor:mahl-systole.
2. By @eq:mahl-ell we have $\ell(h\Lambda) \ge \ell(\Lambda)/\max_{h \in C}\lVert h^{-1} \rVert$. On the other hand, the set is the image of $C$ under a continuous map. So it is compact, and the criterion gives $r$.
3. $\operatorname{diag}(1/t, 1/t, t^2)\mathbb{Z}^3$ for $t \to \infty$. Here $a_1 = a_2 = 1/t$.
:::

::: answer chk:mahl-mean-value
1. The vector $0$ is in each lattice. It would add $f(0)$ to the left side, and the right side does not change if $f$ is changed at one point.
2. For $n = 1$ the space $X_1$ is a point, and $\sum_{m \ne 0} f(m)$ is not $\int f$. The proof uses that $G$ is transitive on the nonzero vectors, and $SL(1, \mathbb{R}) = \{1\}$ is not.
3. The nonzero points in $B$ come in pairs $\pm v$, so their number is even. If each lattice had such a point, the number would be at least $2$ and the mean could not be $1$.
:::

::: answer chk:mahl-cocompact
1. $B(v, e) = 3v_1 - 3v_3$ and $Q(e) = 6$. So $s_e(v) = v - (v_1 - v_3)(3, 0, 1) = (-2v_1 + 3v_3, \, v_2, \, -v_1 + 2v_3)$.
2. A convergent sequence of integers is finally constant. For $x^2 - \sqrt2y^2$ the coefficients of $Q \circ \gamma_k$ are of the form $a + b\sqrt2$ with integers $a$, $b$. These numbers are dense in $\mathbb{R}$, and the step fails.
3. Nothing new: $H = SO(n)$ is compact, and $H_{\mathbb{Z}}$ is finite.
:::

::: answer chk:mahl-dani
1. The vectors are $(\frac q2 - p, q)$. The shortest is $(1, 0)$, so $\ell(\Lambda_{1/2}) = 1$. For large $t$ the shortest vector of $g_t\Lambda_{1/2}$ is the image of $(0, 2)$, and the limit is $2$.
2. $\lVert q(\alpha + 1) \rVert = \lVert q\alpha + q \rVert = \lVert q\alpha \rVert$ for each integer $q$.
3. For $t \to -\infty$ the vector $g_t(1, 0)$ has the length $e^t \to 0$, for each $\alpha$. So the orbit always goes into the cusp.
:::

::: answer chk:mahl-computing
1. With $v = (4, 1)$, $w = (7, 2)$ we have $\frac{30}{17}$, so $m = 2$ and $u = (-1, 0)$. Then $v = (-1, 0)$, $w = (4, 1)$, $m = -4$ and $u = (0, 1)$. The lattice is $\mathbb{Z}^2$.
2. The shape $x + iy$ is in $\mathcal{F}$, so $v$ is a shortest vector, and $|v| = y^{-1/2}$. The largest value is $(4/3)^{1/4} \approx 1.0746$, for $y = \frac{\sqrt3}{2}$.
3. Multiply a random lattice of covolume $1$ by $\sqrt5$.
:::

## Exercises

::: solution exr:mahl-points
(a) $\tau = i$. (b) Subtract $(1, 2)$ from $(3, 1)$: the basis $(1, 2)$, $(2, -1)$ is orthogonal, and both vectors have length $\sqrt5$. So $\tau = i$. (c) With $v = (1, 1)$ and $w = (3, 0) - (1, 1) = (2, -1)$ we have $\langle v, w \rangle = 1$, $|v|^2 = 2$ and covolume $3$. So $|\operatorname{Re}\tau| = \frac12$ and $\operatorname{Im}\tau = \frac32$. The points $\pm\frac12 + \frac32i$ are the same lattice. (d) $\langle v, w \rangle/|v|^2 = \frac12$ and $\operatorname{Im}\tau = 2\sqrt3/4$. This is the corner $\frac12 + \frac{\sqrt3}{2}i$, the hexagonal lattice.
:::

::: solution exr:mahl-reduce
Let $v = (8, 3)$ and $w = (13, 5)$. Then $\frac{119}{73}$ gives $m = 2$ and $u = (-3, -1)$. Next $v = (-3, -1)$, $w = (8, 3)$ and $-\frac{27}{10}$ gives $m = -3$, $u = (-1, 0)$. Last $v = (-1, 0)$, $w = (-3, -1)$ gives $m = 3$, $u = (0, -1)$. So the lattice is $\mathbb{Z}^2$. One sees it also from the determinant $13 \cdot 3 - 5 \cdot 8 = -1$. An integer matrix with the determinant $\pm 1$ has an integer inverse.
:::

::: solution exr:mahl-not-lattice
Different elements of $\Gamma$ have a distance of at least $1$ in one entry, so $\Gamma$ is discrete. In the coordinates $g = kan$ right multiplication by the element with the number $m$ replaces $x = n_{12}$ by $x + m$ and keeps $k$ and $a$. So the set $F = \{ 0 \le x < 1 \}$ meets each coset $g\Gamma$ in exactly one point. By @lem:mahl-count and @eq:mahl-hyperbolic the covolume is $\mu_G(F) = \int_0^\infty dy/y^2 = \infty$.
:::

::: solution exr:mahl-hexagonal
1\. By @eq:mahl-form-bound with $\ge$, a vector $m + k\tau$ of length $1$ has $m^2 - |mk| + k^2 \le 1$, so $(m, k)$ is one of $\pm(1, 0)$, $\pm(0, 1)$, $\pm(1, 1)$, $\pm(1, -1)$. The vectors $\pm 1$ always have length $1$. The vectors $\pm\tau$ have it for $|\tau| = 1$. We have $|1 \pm \tau|^2 = 1 \pm 2x + |\tau|^2$. This is $1$ only for $|\tau| = 1$ and $x = \mp\frac12$. So there are $6$ shortest vectors at the corners, $4$ at the other points of the arc, and $2$ elsewhere.

2\. If $\gamma$ fixes $\tau$, then the basis that $\gamma$ gives has the same shape as $1, \tau$ and the same covolume. So it is $\zeta, \zeta\tau$ with $|\zeta| = 1$, and $\zeta\Lambda = \Lambda$. Hence $\zeta = \zeta \cdot 1$ is a shortest vector. If there are only two, then $\zeta = \pm 1$ and $\gamma = \pm I$. If there are four, they are $\pm 1, \pm\tau$. For $\zeta = \pm\tau$ also $\tau^2$ is one of them. Now $\tau \ne \pm 1$, so $\tau^2 = -1$ and $\tau = i$.

3\. They are the hexagonal lattices (@cor:mahl-systole), so they have $6$.
:::

::: solution exr:mahl-cocompact
The function $1$ is in $C_c(G/\Gamma)$. By @lem:lhaa-fiber there is $u \ge 0$ in $C_c(G)$ with $\sum_\gamma u(g\gamma) = 1$ for all $g$. Let $u'$ be another such function. As $\nu$ is right invariant,
$$ \int u \, d\nu = \int u(g)\sum_\gamma u'(g\gamma) \, d\nu(g) = \sum_\gamma \int u(g\gamma^{-1})u'(g) \, d\nu(g) = \int u' \, d\nu . $$ {#eq:mahl-same-mass}
For $h \in G$ the function $u'(g) = u(hg)$ has the same property as $u$. So $\int u(hg) \, d\nu(g) = \int u \, d\nu > 0$. By @prop:lhaa-modular a left translation multiplies $\nu$ by a power $\Delta_G(h)^{\pm 1}$. This factor must be $1$, so $\Delta_G = 1$. By @thm:lhaa-quotient-measure there is an invariant Radon measure $\lambda \ne 0$ on $G/\Gamma$. It is finite, because $G/\Gamma$ is compact.
:::

::: solution exr:mahl-finite-index
There is a continuous $f > 0$ on $G$ with $\int f \, d\mu_G < \infty$, because $G$ is a union of countably many compact sets. By @eq:mahl-unfold the sum $s(g) = \sum_{\gamma \in \Gamma} f(g\gamma)$ has a finite integral over $G/\Gamma$, so it is finite almost everywhere. Let $\varphi = f/s$ where $s$ is finite, and $\varphi = 0$ elsewhere. Then $\sum_{\gamma \in \Gamma}\varphi(g\gamma) = 1$ almost everywhere, and $\operatorname{covol}(\Gamma) = \int_G \varphi \, d\mu_G$ by @eq:mahl-unfold.

Let $\Gamma$ be the disjoint union of $\Gamma'\delta_1, \dots, \Gamma'\delta_m$, and let $\psi(g) = \sum_i \varphi(g\delta_i)$. Then $\sum_{\gamma' \in \Gamma'}\psi(g\gamma') = \sum_{\gamma \in \Gamma}\varphi(g\gamma) = 1$ for almost all $g$. Hence $\operatorname{covol}(\Gamma') = \int_G \psi \, d\mu_G$. By right invariance this is $m\int_G \varphi \, d\mu_G = m\operatorname{covol}(\Gamma)$.
:::

::: solution exr:mahl-unipotent
The group $\Gamma$ of the matrices with integer entries is discrete. Let $g \in N$. Right multiplication by $I + mE_{ij}$ with $i < j$ adds $m$ times the column $i$ of $g$ to the column $j$. This changes $g_{ij}$ by $m$ and changes in the column $j$ otherwise only entries above the row $i$. For each column $j = 2, \dots, n$ we take $i = j - 1, j - 2, \dots, 1$ in this order and choose $m \in \mathbb{Z}$ such that the new $g_{ij}$ is in $[0, 1)$. No later step changes an entry that is done: later steps in the same column change only entries in higher rows, and steps for other columns do not change the column $j$. So each coset $g\Gamma$ meets the compact set of the matrices in $N$ with entries in $[0, 1]$ above the diagonal. Hence $N/\Gamma$ is compact, and $\Gamma$ is a lattice by @exr:mahl-cocompact.
:::

::: solution exr:mahl-short
By @eq:mahl-ell-y the condition $\ell < r$ says that $y > r^{-2}$. For $r \le 1$ we have $r^{-2} \ge 1$, so this is the whole strip $|x| \le \frac12$ above $r^{-2}$. Its area is $\int_{r^{-2}}^\infty dy/y^2 = r^2$, and the share is $\frac3\pi r^2$.

For $r \ge 1$ the line $y = r^{-2}$ meets the unit circle at $x = \pm x_0$, and $x_0 \le \frac12$ because $r^{-2} \ge \frac{\sqrt3}{2}$. For $|x| \le x_0$ the arc is above the line, and all $y \ge \sqrt{1 - x^2}$ count. For $x_0 \le |x| \le \frac12$ all $y > r^{-2}$ count. So the area is
$$ 2\int_0^{x_0} \frac{dx}{\sqrt{1 - x^2}} + 2\big( \tfrac12 - x_0 \big)r^2 = 2\arcsin x_0 + 2r^2\big( \tfrac12 - x_0 \big) , $$ {#eq:mahl-short-area}
and the factor $\frac3\pi$ gives the formula. For $r = 1$ it is $\frac3\pi$, and for $r = (4/3)^{1/4}$ it is $\frac6\pi\arcsin\frac12 = 1$.
:::

::: solution exr:mahl-bounded-basis
Let $C$ be the set of the $g \in SL(n, \mathbb{R})$ whose columns have length at most $R$. It is closed and bounded in the space of matrices, so it is compact. If each $\Lambda \in M$ has a basis as described, then we can change the sign of one vector and get $\Lambda = g\mathbb{Z}^n$ with $g \in C$. So $M$ is in the compact image of $C$.

Conversely, let the closure $L$ of $M$ be compact. The images in $X_n$ of the open sets $\{ g : \lVert g \rVert < R \}$ are open and cover $X_n$. They grow with $R$, so one of them contains $L$. A column of $g$ has length at most $\lVert g \rVert$.
:::

::: solution exr:mahl-forms
1\. As in @lem:mahl-no-zero it is enough to show that $p \mid x^2 + y^2$ implies $p \mid x$ and $p \mid y$. Then $p^2 \mid pz^2$, so $p \mid z$, and we can divide the solution by $p$. Suppose that $p$ does not divide $y$. Then $y$ has an inverse modulo $p$, and $s = xy^{-1}$ satisfies $s^2 = -1$ modulo $p$. So $s$ has the order $4$ in the group of the $p - 1$ nonzero classes modulo $p$, and $4 \mid p - 1$. This is false. So $p \mid y$, and then $p \mid x$.

2\. $1^2 + 2^2 = 5 \cdot 1^2$. For $x^2 + y^2 - 7z^2$ part 1 shows that there is no integer zero except $0$, so the integer points are a cocompact lattice in the group of this form. For $x^2 + y^2 - 5z^2$ the theorem says nothing. By the criterion of Godement the integer points are not cocompact.
:::

::: solution exr:mahl-quadratic
1\. We have $\alpha + \alpha' = b/a$ and $\alpha\alpha' = c/a$, which gives the product. The roots are irrational. So $m + q\alpha = 0$ with integers $m$, $q$ implies $q = 0$ and $m = 0$, and the same holds for $\alpha'$.

2\. Let $x = m + q\alpha$. Then $m + q\alpha' = x - q(\alpha - \alpha') = -(\alpha - \alpha')\big( q - \frac{x}{\alpha - \alpha'} \big)$. With $\beta = -1/(\alpha - \alpha')$ the vector $M(m, q)$ is $(x, q + \beta x)$. So $Q(m, q) = -a(\alpha - \alpha') \cdot X \cdot Y$, where $(X, Y) = M(m, q)$. The matrix $g_t$ preserves the product $XY$, so $h_t = M^{-1}g_tM$ preserves $Q$.

3\. Let $H$ be the group of $Q$. By @thm:mahl-anisotropic the orbit $H\mathbb{Z}^2$ is compact, so its image under $M$ is compact. It contains all lattices $Mh_t\mathbb{Z}^2 = g_tM\mathbb{Z}^2 = g_tB\Lambda_\alpha$, where $B = \begin{pmatrix} 1 & 0 \\ \beta & 1 \end{pmatrix}$. Now $g_t\Lambda_\alpha = (g_tB^{-1}g_t^{-1})\,g_tB\Lambda_\alpha$, and the first factor $\begin{pmatrix} 1 & 0 \\ -\beta e^{-2t} & 1 \end{pmatrix}$ stays in a compact set for $t \ge 0$. By @eq:mahl-ell the numbers $\ell(g_t\Lambda_\alpha)$ have a positive lower bound for $t \ge 0$. By @thm:mahl-dani the number $\alpha$ is badly approximable.
:::

::: solution exr:mahl-sol
The matrix $S$ is symmetric with the determinant $1$ and the trace $3$. Its eigenvalues are $\mu = \frac{3 + \sqrt5}{2}$ and $\mu^{-1}$, so $PSP^{-1} = \operatorname{diag}(\mu, \mu^{-1}) = g_T$ with $T = \log\mu \approx 0.9624$ and a real invertible $P$.

Since $g_{kT}P = PS^k$, we have $(Pm, kT)(Pm', k'T) = (P(m + S^km'), (k + k')T)$, which is in $\Gamma$ because $S^k$ has integer entries. The inverse is $(-PS^{-k}m, -kT)$. So $\Gamma$ is a subgroup. It is discrete, because $P\mathbb{Z}^2$ is discrete in $\mathbb{R}^2$ and $T\mathbb{Z}$ in $\mathbb{R}$.

Let $(v, t) \in G$. We multiply by $(0, kT)$ on the right and get $(v, t')$ with $t' = t + kT \in [0, T)$. Then we multiply by $(Pm, 0)$ and get $(v + g_{t'}Pm, t')$. We can choose $m$ such that this first entry is in $g_{t'}P[0, 1]^2$. So each coset meets the compact set $\{ (g_sPx, s) : x \in [0, 1]^2, 0 \le s \le T \}$. Hence $G/\Gamma$ is compact, and $\Gamma$ is a lattice by @exr:mahl-cocompact.

It follows that $G$ is unimodular. In the group of the maps $ax + b$ each dilation $x \mapsto ax$ with $a \ne 1$ makes lengths in the normal subgroup larger or smaller. Here $\det g_s = 1$: one direction grows, and the other one shrinks by the same factor.
:::

::: solution exr:mahl-cusp-measure
From $a_i = a_1/(t_1 \cdots t_{i - 1})$ and $\prod_i a_i = 1$ we get $a_1^n = \prod_{i = 2}^n t_1 \cdots t_{i - 1} = \prod_{i = 1}^{n - 1} t_i^{n - i}$.

*Upper bound.* By the proof of @thm:mahl-siegel each lattice with $\ell < r$ has a basis in $\mathfrak{S}$ with $a_1 = \ell < r$. So by @lem:mahl-count, applied to $F = \{ g \in \mathfrak{S} : a_1 < r \}$, it is enough to bound $\mu_G(F)$. Fix $t_2, \dots, t_{n - 1}$ and let $q = \prod_{i \ge 2} t_i^{n - i}$. The condition is $t_1^{n - 1} < r^n/q$, and
$$ \int_{t_1^{n - 1} < r^n/q} t_1^{n - 1} \, \frac{dt_1}{t_1} = \frac{r^n}{(n - 1)q} . $$ {#eq:mahl-cusp-integral}
The factor $1/q$ changes the exponent of the other $t_i$ from $i(n - i)$ to $(i - 1)(n - i) > 0$. So the integrals over $0 < t_i \le \frac{2}{\sqrt3}$ for $2 \le i \le n - 1$ converge, and $\mu_G(F) \le C'r^n$.

*Lower bound.* Let $F'$ be the set of the $g \in \mathfrak{S}$ with $t_1^{n - 1} < r^n$ and $\frac12 \le t_i \le 1$ for $i \ge 2$. On $F'$ we have $a_1^n \le t_1^{n - 1} < r^n$, so $\ell < r$. The measure of $F'$ is $c'r^n$ with $c' > 0$. We show that the number of the elements of $F'$ in one coset has a bound $m$ that depends only on $n$. Then $\lambda(\ell < r) \ge c'r^n/m$ by @lem:mahl-count.

Let $v_1, \dots, v_n$ be a basis from $F'$. Since $t_1 < 1$, we have $a_1 < a_2 \le \dots \le a_n$. A vector $\sum m_jv_j$ whose last nonzero coefficient is $m_j$ has length at least $a_j$. So $\pm v_1$ are the only shortest vectors, and $v_1$ is unique up to the sign. In $v_1^\perp$ the projections $v_2', \dots, v_n'$ are a basis of $\Lambda'$. By the same argument $\ell(\Lambda') = a_2$, and $a_i \le 2^{n}a_2$ gives $|v_j'| \le n2^na_2$. The balls of radius $\frac12a_2$ around the points of $\Lambda'$ do not overlap. So the number of points of $\Lambda'$ in the ball of radius $n2^na_2$ has a bound that depends only on $n$. For each $v_j'$ there are at most two $v_j \in \Lambda$ over it with $|n_{1j}| \le \frac12$. This bounds the number of the bases.

For each $r > 0$ the set $\{ \ell < r \}$ has a positive measure, so it is not empty. By @thm:mahl-mahler the space $X_n$ is not compact.
:::

::: solution exr:mahl-free
1\. Let $X$ and $Y$ be the sets $|x| > |y|$ and $|x| < |y|$ in the plane. For $k \ne 0$ and $(x, y) \in Y$ we have $|x + 2ky| \ge 2|y| - |x| > |y|$, so $U^kY \subseteq X$. In the same way $L^kX \subseteq Y$. Let $w = U^{k_1}L^{k_2}U^{k_3} \cdots U^{k_s}$ with nonzero exponents, beginning and ending with a power of $U$. Then $wY \subseteq X$, so $w \ne I$. Each other reduced word $\ne 1$ becomes such a word if we conjugate it by a suitable power of $U$. So no reduced word gives $I$.

2\. Let $S$ be the set of the matrices as described. The products and inverses of such matrices are of the same kind, so $S$ is a group. It contains $U$ and $L$, so $F \subseteq S$. Let $g \in S$ have the first column $(a, c)$, with $a$ odd and $c$ even, so $|a| \ne |c|$. If $|a| > |c| > 0$, then some $U^kg$ has the first entry $a + 2kc$ with $|a + 2kc| \le |c|$, and even $< |c|$. If $|c| > |a|$, then some $L^kg$ has the second entry $c + 2ka$ of size less than $|a|$. These steps make $|a| + |c|$ smaller, so finally $c = 0$. Then $a = \pm 1$, and $a = 1$ because of the remainder modulo $4$. So the last matrix is a power of $U$, and $g \in F$.

3\. The group $F$ contains the kernel of the homomorphism from $SL(2, \mathbb{Z})$ to the finite group $SL(2, \mathbb{Z}/4)$. So $F$ has finite index in $SL(2, \mathbb{Z})$, and it is a lattice by @thm:mahl-modular and @exr:mahl-finite-index.
:::

::: solution exr:mahl-density
Let $B$ be a ball around $0$ of volume $V < 2\zeta(n)$. By @thm:mahl-siegel-formula the mean number of the primitive vectors in $B$ is $V/\zeta(n) < 2$. With $v$ also $-v$ is in $B$, so the number is even, and some lattice has no primitive vector in $B$. Then it has no nonzero vector in $B$, because each one is a multiple $mw$ of a primitive vector $w$ with $|w| \le |mw|$.

So for each $R$ less than the radius $R_0$ of the ball of volume $2\zeta(n)$ there is a lattice with $\ell \ge R$. By @cor:mahl-systole the function $\ell$ has a maximum, and the maximum is $\ge R_0$. Let $\Lambda$ be a lattice with $\ell(\Lambda) \ge R_0$. The balls of radius $R_0/2$ around its points do not overlap. There is one ball for each cell of volume $1$, so the density is the volume of one ball, $2\zeta(n)/2^n$.

For $n = 2$ this is $\frac{\pi^2}{12} \approx 0.8225$. For the hexagonal lattice $\ell^2 = \frac{2}{\sqrt3}$, and the density is $\frac\pi4 \cdot \frac{2}{\sqrt3} \approx 0.9069$.
:::

::: solution exr:mahl-matrix
The nonzero vectors of $\Lambda_A$ are $(x, q)$ with $x = Aq + p$. The number $|x|^m|q|^n$ is the same for $g_t(x, q) = (e^{t/m}x, e^{-t/n}q)$.

Let $A$ be badly approximable with the constant $c$. If $q \ne 0$, then the two parts $x'$ and $q'$ of $g_t(x, q)$ satisfy $|x'|^m|q'|^n \ge c$, so the larger one is at least $c^{1/(m + n)}$. If $q = 0$, then $x = p$ and $|x'| \ge |p| \ge 1$ for $t \ge 0$. So $\ell(g_t\Lambda_A) \ge \min(1, c^{1/(m + n)})$, and the closure is compact by @thm:mahl-mahler.

Conversely, let $\ell(g_t\Lambda_A) \ge r$ for all $t \ge 0$, where $0 < r \le 1$. Let $q \ne 0$ and $x = Aq + p$. Choose $t$ with $e^{-t/n}|q| = \frac r2$. This $t$ is positive because $|q| \ge 1$. The vector $g_t(x, q)$ has length at least $r$, so $e^{t/m}|x| \ge \frac{\sqrt3}{2}r \ge \frac r2$. Hence $|x|^m|q|^n = (e^{t/m}|x|)^m(e^{-t/n}|q|)^n \ge (\frac r2)^{m + n}$, and $A$ is badly approximable.
:::

::: solution exr:mahl-law
The test of `examples/G12/lattices` gives these shares in one run. The exact values are @eq:mahl-short and @eq:mahl-short-long.

| $r$ | share with $\ell < r$ | exact probability |
| --- | --- | --- |
| $0.5$ | $0.2412$ | $0.2387$ |
| $1$ | $0.9554$ | $0.9549$ |
| $1.02$ | $0.9792$ | $0.9791$ |
| $1.05$ | $0.9963$ | $0.9963$ |

The standard error for $r = 0.5$ is $\sqrt{0.2387 \cdot 0.7613/100000} \approx 0.0013$. The difference there is about two standard errors, and in the other rows it is less than one.
:::

::: solution exr:mahl-lean
A square has the remainder $0$ or $1$ on division by $3$, so `three_dvd` finds that $3$ divides $x$ and $y$. Then $3$ divides $z$ too, and $(x/3, y/3, z/3)$ is a solution. The proof of @lem:mahl-no-zero takes a smallest solution at this point. In Lean an induction on a bound $n$ for $|z|$ is easier, and `descent` shows in this way that $z = 0$. What is left is $x^2 + y^2 = 0$.

```lean
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

theorem three_dvd {x y z : ℤ} (h : x ^ 2 + y ^ 2 = 3 * z ^ 2) :
    x % 3 = 0 ∧ y % 3 = 0 := by
  have hx : x % 3 = 0 ∨ x % 3 = 1 ∨ x % 3 = 2 := by omega
  have hy : y % 3 = 0 ∨ y % 3 = 1 ∨ y % 3 = 2 := by omega
  have h' : (x ^ 2 + y ^ 2) % 3 = 0 := by rw [h]; exact Int.mul_emod_right 3 _
  rcases hx with hx | hx | hx <;> rcases hy with hy | hy | hy <;>
    simp [pow_two, Int.add_emod, Int.mul_emod, hx, hy] at h' ⊢

theorem descent (n : ℕ) : ∀ x y z : ℤ, z.natAbs ≤ n → x ^ 2 + y ^ 2 = 3 * z ^ 2 → z = 0 := by
  induction n with
  | zero => intro x y z hz _; omega
  | succ n ih =>
    intro x y z hz h
    obtain ⟨hx, hy⟩ := three_dvd h
    obtain ⟨a, rfl⟩ := Int.dvd_of_emod_eq_zero hx
    obtain ⟨b, rfl⟩ := Int.dvd_of_emod_eq_zero hy
    have hz3 : z % 3 = 0 := by
      have h2 : (z ^ 2) % 3 = 0 := by
        rw [show z ^ 2 = 3 * (a ^ 2 + b ^ 2) by linarith]; exact Int.mul_emod_right 3 _
      have hc : z % 3 = 0 ∨ z % 3 = 1 ∨ z % 3 = 2 := by omega
      rcases hc with hc | hc | hc <;> simp [pow_two, Int.mul_emod, hc] at h2 ⊢
    obtain ⟨c, rfl⟩ := Int.dvd_of_emod_eq_zero hz3
    have hc : c = 0 := ih a b c (by omega) (by linarith)
    omega

example (x y z : ℤ) (h : x ^ 2 + y ^ 2 = 3 * z ^ 2) : x = 0 ∧ y = 0 ∧ z = 0 := by
  obtain rfl := descent z.natAbs x y z le_rfl h
  have hx : x ^ 2 = 0 := by linarith [sq_nonneg x, sq_nonneg y]
  have hy : y ^ 2 = 0 := by linarith [sq_nonneg x, sq_nonneg y]
  exact ⟨pow_eq_zero_iff (two_ne_zero) |>.mp hx, pow_eq_zero_iff (two_ne_zero) |>.mp hy, rfl⟩
```
:::
