---
title: Solutions
---

## Check yourself

::: answer chk:hml-opening
1. The exponent $\frac12 (\frac1p - \frac12)$ in @eq:hml-chirp must not be positive. So for $p \ge 2$.
2. The translation $f(x) \mapsto f(x + a)$. Its norm is $1$ for all $p$.
3. The second operator is the first, followed by the translation by $\frac{1}{2\pi}$. So the norms of the images are equal.
:::

::: answer chk:hml-rules
1. The transform of $\overline f$ is $\overline{\hat f(-\xi)}$. So $\overline{T_m \overline f}$ has the symbol $\overline{m(-\xi)}$, and its norm is that of $m$. The reflection $\xi \mapsto -\xi$ keeps the norm by rule 4.
2. Yes. $\mathcal{M}_2$ consists of all bounded functions, and $|1/m| \le 1/c$.
3. Only for $b = 0$, because elements of $\mathcal{M}_1$ are equal to a continuous function almost everywhere.
:::

::: answer chk:hml-half-spaces
1. $V(m) = 2 + 3 + 5 = 10$, and both limits are $0$. The bound is $5 N_p$.
2. A map $\xi \mapsto r\xi + b$ carries one interval to the other, and rule 4 says that the norms are equal.
3. A triangle is the common part of three half-planes, so its bound is $\big( \frac12 (1 + N_p) \big)^3$. The symbol of the complement is $1$ minus this one, and its bound is $1 + \big( \frac12 (1 + N_p) \big)^3$.
:::

::: answer chk:hml-marcinkiewicz
1. The first does, since $|\xi m'(\xi)| = |\cos(\log |\xi|)| \le 1$. The second does not: its variation over $[2^j, 2^{j+1}]$ is about $\frac2\pi 2^j$.
2. In @eq:hml-weights, where the weights $|\delta_{j,i}|$ have a sum of at most $2A$, and in @lem:hlp-intervals, whose constant does not depend on the number of intervals.
3. For $a \ge 0$. Then $0 \le m \le 1$, and $m$ is monotone on each side of $0$. For $a < 0$ it is not bounded.
:::

::: answer chk:hml-mikhlin
1. $1$, $2$, $2$ and $3$.
2. $m = 1 - (1 + |\xi|^2)^{-1}$, so $\nabla m = 2\xi (1 + |\xi|^2)^{-2}$ and $|\xi| \, |\nabla m| = 2|\xi|^2 (1 + |\xi|^2)^{-2} \le \frac12$.
3. For $2k = n$ the integral $\int_{|x| > r} |x|^{-2k} dx$ is infinite. The factor $(2^j r)^{n/2 - k}$ is $1$, so the sum over the octaves diverges too.
:::

::: answer chk:hml-derivatives
1. For all $p$. The transform of $\delta_0$ is $1$, so $J_{-2} \delta_0 = G$ by @ex:hml-bessel-kernel, and $G \in L^p$.
2. $\partial_1 u = T_a (u - \Delta u)$ with $a(\xi) = \frac{2\pi i \xi_1}{1 + 4\pi^2 |\xi|^2}$. After the dilation $\xi \mapsto \frac{\xi}{2\pi}$ it is $i \xi_1 \langle \xi \rangle^{-2}$, which has the order $-1$. So $a \in \mathcal{M}_p$.
3. Statements 2 and 3 have a meaning only for integers $k$. In @eq:hml-split the function $\xi_j^k$ must be a polynomial, and so must $D$.
:::

::: answer chk:hml-product
1. By @thm:hml-product yes, since all derivatives are $0$ where $\xi_1, \xi_2 \ne 0$. By @thm:hml-mikhlin no, since $m$ is not continuous on the axes.
2. No, since $m$ has a jump on the diagonal. It is a multiplier: by rule 4 its norm is at most $N_p$, the norm of $\operatorname{sgn}$ on the line.
3. $\lambda = 1$ for $(1, 0)$. For $(0, 4)$ we need $(4\lambda^2)^2 = 1$, so $\lambda = \frac12$.
:::

::: answer chk:hml-transference
1. This $m$ is $0$ almost everywhere, so $T_m = 0$, while $\tilde T_m P = P$. The function $m$ is not continuous at the integers.
2. No. Let $p < 2$, and suppose that the norms are at most $C$. Take the mean of $\lVert \sum_k \varepsilon_k c_k e_k \rVert_p^p$ over all signs. By @thm:hlp-khinchin at each $x$ we get $A_p \lVert P \rVert_2 \le C \lVert P \rVert_p$ for all polynomials $P$, which is false. For $p > 2$ use duality.
3. Let $m(\xi) = 2\xi$ for $|\xi| \le \frac12$ and $m(\xi) = \operatorname{sgn} \xi$ elsewhere. Then $V(m) = 2$ and $m(-\infty) + m(\infty) = 0$. By @eq:hml-bounded-variation the bound is $N_p$.
:::

::: answer chk:hml-computing
1. For other $p$ the function $|P|^p$ is not a trigonometric polynomial in general, and its mean over the grid is not its integral. The condition $pD < M$ says that no frequency of $|P|^p$ except $0$ is divisible by $M$.
2. Up to factors the steps apply $T^* T$. The quotient tends to the largest $|m(k)|$ among the $k$ with $c_k \ne 0$ at the start. It is less than $\sup |m(k)|$ if the start has the coefficient $0$ at all $k$ where $|m(k)|$ is largest.
3. Each step has four transforms on $M^n$ points. The number of operations is at most $C_n M^n \log M$.
:::

## Solutions

::: solution exr:hml-symbols
The first, the second and the last satisfy it. The first is homogeneous of degree $0$, the second has the order $-2$ in the sense of @sec:hml-derivatives, and $\cos(\log|\xi|) = \frac12 (|\xi|^i + |\xi|^{-i})$ is covered by @ex:hml-mikhlin. The function $\sin \xi_1$ has derivatives that do not decrease, and $\operatorname{sgn} \xi_1$ is not continuous. But all five are multipliers: $\sin \xi_1$ gives a combination of two translations, and $\operatorname{sgn} \xi_1$ has the norm $N_p$ of the line as a bound.
:::

::: solution exr:hml-translation
All norms are $1$. The symbols are the transforms of the measures $\delta_{-a}$, $\frac12 (\delta_{-a} + \delta_a)$ and $\frac{1}{2i} (\delta_{-a} - \delta_a)$. Each has the total variation $1$, so by @prop:hml-one the norms are at most $1$. Each symbol has $\sup |m| = 1$, so by rule 3 they are at least $1$.
:::

::: solution exr:hml-fejer
For $S_N$ take the indicator function of $(-N - \frac12, N + \frac12)$, which gives the bound $N_p$ for $1 < p < \infty$ (@ex:hml-partial-sums). For $\sigma_N$ the coefficient $\hat f(k)$ appears in $S_j$ for $|k| \le j \le N - 1$. So its factor is $1 - \frac{|k|}{N}$ for $|k| < N$ and $0$ else, and $m(\xi) = \max \big( 0, 1 - \frac{|\xi|}{N} \big)$ is continuous. This function is the transform of $\frac{\sin^2 \pi N x}{N \pi^2 x^2} \ge 0$. By @ex:hml-positive its norm is $m(0) = 1$ for all $p$. So $\lVert \sigma_N f \rVert_p \le \lVert f \rVert_p$ for $1 \le p \le \infty$ and trigonometric polynomials $f$, with no jump and no constant.
:::

::: solution exr:hml-resolvent
The symbol of $I - \Delta$ is $1 + 4\pi^2 |\xi|^2$. So the symbol is $m(\xi) = - \frac{4\pi^2 \xi_1 \xi_2}{1 + 4\pi^2 |\xi|^2}$. We have $|\xi_1 \xi_2| \le \frac12 |\xi|^2$, with equality for $\xi_1 = \xi_2$ and all other coordinates $0$. So $\sup |m| = \frac12$, which is the norm for $p = 2$. After a dilation $m$ is $-\xi_1 \xi_2 \langle \xi \rangle^{-2}$, of order $0$, so it is a multiplier for $1 < p < \infty$. For $p = 1$ and $p = \infty$ it is not. By rules 4 and 5 the limit $-\xi_1 \xi_2 |\xi|^{-2}$ of $m(t\xi)$ for $t \to \infty$ would be in $\mathcal{M}_1$ too, and it is not equal to a continuous function almost everywhere.
:::

::: solution exr:hml-rules
*Rule 1.* Let $f \in L^2 \cap L^p$. Then $T_{m_2} f \in L^2 \cap L^p$, the transform of $T_{m_1} T_{m_2} f$ is $m_1 m_2 \hat f$, and $\lVert T_{m_1} T_{m_2} f \rVert_p \le \lVert m_1 \rVert_{\mathcal{M}_p} \lVert m_2 \rVert_{\mathcal{M}_p} \lVert f \rVert_p$. The triangle inequality is clear. For completeness let $(m_k)$ be a Cauchy sequence in $\mathcal{M}_p$. By rule 3 it is one in $L^\infty$, so it has a limit $m$ there. For $\varepsilon > 0$ and large $k$ we have $\lVert m_l - m_k \rVert_{\mathcal{M}_p} \le \varepsilon$ for all $l \ge k$. By rule 5 for $l \to \infty$ we get $\lVert m - m_k \rVert_{\mathcal{M}_p} \le \varepsilon$.

*Rule 2.* Let $g \in L^2 \cap L^{p'}$, and let $h$ be a simple function that is $0$ outside a set of finite measure. By Plancherel's theorem
$$ \int T_{\overline m} g \; \overline h \, dx = \int \overline m \, \hat g \, \overline{\hat h} \, d\xi = \int g \, \overline{T_m h} \, dx . $$
So its absolute value is at most $\lVert g \rVert_{p'} \lVert m \rVert_{\mathcal{M}_p} \lVert h \rVert_p$. By @lem:hip-converse $\lVert T_{\overline m} g \rVert_{p'} \le \lVert m \rVert_{\mathcal{M}_p} \lVert g \rVert_{p'}$. By part 1 of @chk:hml-rules $m$ and $\overline m$ have the same norm. Exchange $p$ and $p'$ for the other inequality.

*Rule 4.* Let $Vf(x) = f(L^T x)$. The transform of $Vf$ is $|\det L|^{-1} \hat f(L^{-1} \xi)$. So $V^{-1} T_m V$ multiplies $\hat f(\xi)$ by $m(L\xi)$. The factor $|\det L|^{-1/p}$ between the norms of $f$ and $Vf$ cancels. In the same way $M_{-b} T_m M_b$ has the symbol $m(\xi + b)$, and $M_b$ keeps all norms. The factor $e^{2\pi i a \cdot \xi}$ adds a translation. Now let $m(\xi) = m_1(\xi_1)$ and $f \in \mathcal{S}(\mathbb{R}^n)$. The partial transform in $x_1$ shows that $T_m f(\cdot, x') = T_{m_1} f(\cdot, x')$ for each $x' \in \mathbb{R}^{n-1}$. For $p < \infty$ we integrate $\int |T_{m_1} f(x_1, x')|^p dx_1 \le \lVert m_1 \rVert_{\mathcal{M}_p}^p \int |f(x_1, x')|^p dx_1$ over $x'$. For $p = \infty$ we take the supremum.

*Rule 5.* By rule 3 $|m_k| \le C$ almost everywhere. Let $f \in L^2 \cap L^p$. By dominated convergence $m_k \hat f \to m \hat f$ in $L^2$, so $T_{m_k} f \to T_m f$ in $L^2$, and almost everywhere for a subsequence. Fatou's lemma gives $\lVert T_m f \rVert_p \le C \lVert f \rVert_p$ for $p < \infty$. For $p = \infty$ the bound holds at almost every point.
:::

::: solution exr:hml-between
By rule 2 the operator $T_m$ has the norm $K = \lVert m \rVert_{\mathcal{M}_p}$ on $L^p$ and on $L^{p'}$. The point $\frac12$ is in the middle between $\frac1p$ and $\frac{1}{p'}$. So @thm:hip-riesz-thorin gives $\lVert m \rVert_\infty = \lVert m \rVert_{\mathcal{M}_2} \le K$. For $q$ between $p$ and $2$ we have $\frac1q = \frac{1 - \theta}{2} + \frac\theta p$ with the given $\theta$. The same theorem for $L^2$ and $L^p$ gives the claim. Its right side is at most $K$, and $\lVert m \rVert_\infty \le \lVert m \rVert_{\mathcal{M}_q}$ is the first step for $q$ in place of $p$. This is rule 3.
:::

::: solution exr:hml-one
*A measure gives a multiplier.* Let $m = \hat\mu$. For $f \in L^1 \cap L^2$ the function $f * \mu(x) = \int f(x - y) \, d\mu(y)$ has the transform $\hat f \hat\mu$ by Fubini's theorem, so $T_m f = f * \mu$, and $\lVert f * \mu \rVert_1 \le |\mu|(\mathbb{R}^n) \lVert f \rVert_1$.

*A multiplier gives a measure.* Let $K = \lVert m \rVert_{\mathcal{M}_1}$ and $G_\varepsilon = T_m \varphi_\varepsilon$, so $\lVert G_\varepsilon \rVert_1 \le K$ and $\hat G_\varepsilon = m e^{-\pi \varepsilon^2 |\xi|^2}$. The functionals $h \mapsto \int G_\varepsilon h \, dx$ on $C_0(\mathbb{R}^n)$ have norms at most $K$. This space is separable, so by @prop:wtop-sequential there are $\varepsilon_k \to 0$ for which they converge at each $h$ to a functional $\Lambda$ with a norm at most $K$. By @thm:rmk-dual for the real and the imaginary part there is a complex measure $\mu$ with $\Lambda(h) = \int h \, d\mu$. The continuous functions with compact support are dense in $L^1(|\mu|)$, so $|\mu|(\mathbb{R}^n) = \lVert \Lambda \rVert \le K$.

Let $h \in \mathcal{S}$. By @thm:ftr-multiplication and dominated convergence
$$ \int G_{\varepsilon_k} \hat h \, dx = \int m \, e^{-\pi \varepsilon_k^2 |\xi|^2} h \, d\xi \to \int m h \, d\xi , \qquad \int G_{\varepsilon_k} \hat h \, dx \to \int \hat h \, d\mu = \int \hat\mu \, h \, d\xi . $$
So $m = \hat\mu$ almost everywhere. By the first part $K \le |\mu|(\mathbb{R}^n)$, so the two are equal.
:::

::: solution exr:hml-mixed
Let $m(\eta) = \frac{\eta_1 \eta_2}{\eta_1^2 + \eta_2^2}$ on $\mathbb{R}^2$. It is homogeneous of degree $0$ and smooth outside $0$, so $m \in \mathcal{M}_p(\mathbb{R}^2)$ by @ex:hml-mikhlin. As in rule 4, the symbol $m(\xi_1, \xi_2)$ on $\mathbb{R}^n$ has a norm at most $C_p = \lVert m \rVert_{\mathcal{M}_p(\mathbb{R}^2)}$, by integration over the other variables. Almost everywhere
$$ -4\pi^2 \xi_1 \xi_2 \, \hat u = m(\xi_1, \xi_2) \big( -4\pi^2 \xi_1^2 \hat u - 4\pi^2 \xi_2^2 \hat u \big) . $$
So $\partial_1 \partial_2 u = T_m (\partial_1^2 u + \partial_2^2 u)$, and the triangle inequality gives the claim.
:::

::: solution exr:hml-homogeneous
Differentiate $m(t\xi) = m(\xi)$ in $\xi$. This gives $t^{|\beta|} (\partial^\beta m)(t\xi) = \partial^\beta m(\xi)$. With $t = |\xi|^{-1}$ we get $|\partial^\beta m(\xi)| = |\xi|^{-|\beta|} |(\partial^\beta m)(\xi / |\xi|)| \le A |\xi|^{-|\beta|}$, where $A$ is the largest value for $|\beta| \le k$ on the unit sphere. @thm:hml-mikhlin gives the first claim. If $m \in \mathcal{M}_1$, then by @prop:hml-one $m$ is equal almost everywhere to a function $h$ that is continuous on $\mathbb{R}^n$. Both are continuous outside $0$, so they are equal there. For $\xi \ne 0$ we have $m(\xi) = m(t\xi) \to h(0)$ for $t \to 0$. So $m$ is constant.
:::

::: solution exr:hml-chirp
Suppose that there is such a constant $C$. Then $m \in \mathcal{M}_p$, because Schwartz functions are enough. By rule 2 we may assume that $1 \le p < 2$. There are an invertible matrix $L$ and numbers $\sigma_j \in \{1, -1, 0\}$ with $q(L\xi) = \sum_j \sigma_j \xi_j^2$. Since $q \ne 0$, we can take $\sigma_1 \ne 0$. By rule 4 and part 1 of @chk:hml-rules we may assume that $q$ has this form with $\sigma_1 = 1$.

Let $f(x) = e^{-\pi a x_1^2} \prod_{j \ge 2} e^{-\pi x_j^2}$. The symbol is a product of functions of one coordinate, so $T_m f$ is a product too. For $j \ge 2$ the factors do not depend on $a$, and they are not $0$. By @eq:hml-chirp
$$ \frac{\lVert T_m f \rVert_p}{\lVert f \rVert_p} = c_0 \Big( 1 + \frac{a^2}{\pi^2} \Big)^{\frac12 (\frac1p - \frac12)} $$
with $c_0 > 0$ independent of $a$. For $a \to \infty$ this tends to infinity, which is a contradiction.
:::

::: solution exr:hml-imaginary
1. We show by induction that $\partial^\beta |\xi|^{is} = |\xi|^{is - 2|\beta|} P_\beta(s, \xi)$ as in @ex:hml-mikhlin. For $\beta = 0$ let $P_0 = 1$. With $j = |\beta|$ one more derivative gives
$$ \partial_l \big( |\xi|^{is - 2j} P_\beta \big) = |\xi|^{is - 2(j + 1)} \big( (is - 2j) \, \xi_l P_\beta + |\xi|^2 \partial_l P_\beta \big) . $$
The bracket is homogeneous of degree $j + 1$ in $\xi$, and its coefficients have a degree at most $j + 1$ in $s$. Hence $|P_\beta| \le C (1 + |s|)^{|\beta|} |\xi|^{|\beta|}$, and @eq:hml-mikhlin holds with $A = C(1 + |s|)^k$. @thm:hml-mikhlin gives @eq:hml-imaginary.
2. By rule 2 let $1 < p < 2$; for $p = 2$ the norm is $1$. For $1 < r < p$ @exr:hml-between with $\lVert m \rVert_\infty = 1$ gives the bound $\big( C_r (1 + |s|)^k \big)^\theta$ with $\theta = \big( \frac1p - \frac12 \big) \big( \frac1r - \frac12 \big)^{-1}$. For $r \to 1$ we have $\theta \to 2 \big( \frac1p - \frac12 \big)$. Choose $r$ with $k\theta \le 2k \big( \frac1p - \frac12 \big) + \varepsilon$.
:::

::: solution exr:hml-l1
Suppose that there is such a $C$, and let $m(\xi) = \xi_1^2 / |\xi|^2$. We show that $m \in \mathcal{M}_1$.

Let $\varphi \in \mathcal{S}$, and suppose first that $\hat\varphi = 0$ near $0$. Then $-\hat\varphi / (4\pi^2 |\xi|^2)$ is the transform of some $u \in \mathcal{S}$. We have $\Delta u = \varphi$ and $\partial_1^2 u = T_m \varphi$, so $\lVert T_m \varphi \rVert_1 \le C \lVert \varphi \rVert_1$. For general $\varphi \in \mathcal{S}$ let $\hat\chi$ be smooth with compact support and equal to $1$ near $0$. Let $\varphi_\delta$ have the transform $(1 - \hat\chi(\xi / \delta)) \hat\varphi(\xi)$. Then $\varphi_\delta = \varphi - \varphi * \chi_\delta$ with $\chi_\delta(x) = \delta^n \chi(\delta x)$. So $\lVert \varphi_\delta \rVert_1 \le (1 + \lVert \chi \rVert_1) \lVert \varphi \rVert_1$. For $\delta \to 0$ we have $T_m \varphi_\delta \to T_m \varphi$ in $L^2$, and almost everywhere for a subsequence. By Fatou's lemma $\lVert T_m \varphi \rVert_1 \le C (1 + \lVert \chi \rVert_1) \lVert \varphi \rVert_1$.

So $m \in \mathcal{M}_1$. Since $m$ is homogeneous of degree $0$ and not constant, this contradicts @exr:hml-homogeneous.
:::

::: solution exr:hml-heat
Let first $\kappa = 1$, and let $\xi \in \mathbb{R}^n$ and $\tau$ be the frequencies of $x$ and $t$. With $f = \partial_t u - \Delta u$ the operators $f \mapsto \partial_t u$ and $f \mapsto \partial_i \partial_j u$ have the symbols
$$ \frac{2\pi i \tau}{2\pi i \tau + 4\pi^2 |\xi|^2} , \qquad \frac{-4\pi^2 \xi_i \xi_j}{2\pi i \tau + 4\pi^2 |\xi|^2} . $$
Let $m$ be one of them. The denominator is $0$ only at $0$, so $m$ is smooth outside $0$, and $m(\lambda \xi, \lambda^2 \tau) = m(\xi, \tau)$ for $\lambda > 0$. For $\beta \in \{0, 1\}^{n+1}$ and $\eta = (\xi, \tau)$ the function $\eta^\beta \partial^\beta m(\eta)$ has the same invariance: each derivative in $\xi_l$ gives a factor $\lambda^{-1}$ that $\xi_l$ cancels, and in the same way for $\tau$. So its values are those on the compact set $|\xi|^4 + \tau^2 = 1$, where it is continuous. The last condition of @thm:hml-product holds, and both operators are bounded.

For general $\kappa$ let $v(x, t) = u(\sqrt\kappa \, x, t)$. Then $\Delta v = \kappa (\Delta u)(\sqrt\kappa \, x, t)$, and in the same way for $\partial_i \partial_j$. The change of variables multiplies all norms by the same factor. So the claim for $v$ and $\kappa = 1$ is the claim for $u$ and $\kappa$.
:::

::: solution exr:hml-boxes
1. The indicator function of the box with $|\xi_i| < N_i + \frac12$ has a norm at most $N_p^n$ by @prop:hml-polygon, for all $N$. It is continuous at the integers. So @thm:hml-transference gives $\lVert S_N f \rVert_p \le N_p^n \lVert f \rVert_p$. For a trigonometric polynomial $P$ we have $S_N P = P$ when $\min_i N_i$ is large. The rest is the proof of @cor:hml-square-sums.
2. Let $P$ have $l$ sides. For $R > 0$ the set $RP$ is the common part of $l$ half-planes. For $R' > R$ close to $R$ the sets $R'P$ and $RP$ contain the same points of $\mathbb{Z}^2$, and none of them is on the boundary of $R'P$. So the sum over $k \in RP$ belongs to the indicator function of $R'P$, which is continuous at the integers, and its norm on $L^p$ is at most $\big( \frac12 (1 + N_p) \big)^l$. Each $k \in \mathbb{Z}^2$ is in $RP$ for large $R$, because $0$ is an interior point. Again the density of trigonometric polynomials gives the claim.
:::

::: solution exr:hml-sharp
1. By rule 2 let $1 \le p \le 2$. Let $K_t$ be the inverse transform of $m_t$. The inverse transform of $e^{it|\xi|^2}$ in the sense of distributions is a function of modulus $(\pi / t)^{n/2}$, by the Gaussian formula of @ex:hml-chirp. So $K_t$ is the convolution of this function with $\check\chi$, the inverse transform of $\chi$, and $\lVert K_t \rVert_\infty \le (\pi / t)^{n/2} \lVert \check\chi \rVert_1$. Moreover $\lVert K_t \rVert_2 = \lVert \chi \rVert_2$. From $\int |K_t|^2 \le \lVert K_t \rVert_\infty^{2 - p} \int |K_t|^p$ we get
$$ \lVert K_t \rVert_p \ge c \, t^{\frac n2 (2 - p) \frac1p} = c \, t^{n (\frac1p - \frac12)} . $$
Let $f \in \mathcal{S}$ with $\hat f = 1$ on the support of $\chi$. Then $T_{m_t} f = K_t$, and $\lVert f \rVert_p$ does not depend on $t$.
2. On the support of $\chi$ the derivatives of $m_t$ of order $|\beta|$ are at most $C t^{|\beta|}$. So @eq:hml-mikhlin for $|\beta| \le k$ holds with $A = C t^k$. The assumption gives $c \, t^{n(\frac1p - \frac12)} \le C t^k$ for all $t \ge 1$, hence $k \ge n \big( \frac1p - \frac12 \big)$ for all $p > 1$. For $p \to 1$ we get $k \ge \frac n2$. For odd $n$ the least such integer is $[\frac n2] + 1$, so this number is the best possible. For even $n$ the argument does not exclude $k = \frac n2$.
:::

::: solution exr:hml-subspace
1. Let $f, g \in \mathcal{S}(\mathbb{R}^n)$, and for $\varepsilon > 0$ let $F(x, y) = f(x) e^{-\pi \varepsilon |y|^2 / p}$ and $G(x, y) = g(x) e^{-\pi \varepsilon |y|^2 / p'}$. As in @eq:hml-transfer-integral, with $p p' = p + p'$,
$$ \varepsilon^{\frac l2} \int T_m F \; \overline G \, dx \, dy = \int_{\mathbb{R}^n} \hat f(\xi) \, \overline{\hat g(\xi)} \, \Big( \frac{p + p'}{\varepsilon} \Big)^{\frac l2} \int_{\mathbb{R}^l} m(\xi, \eta) \, e^{-\pi (p + p') |\eta|^2 / \varepsilon} \, d\eta \, d\xi . $$
For almost all $\xi$ the inner mean tends to $m(\xi, 0)$, and it is bounded by $\sup |m|$. So the right side tends to $\int m_0 \hat f \, \overline{\hat g} \, d\xi = \int T_{m_0} f \; \overline g \, dx$. By Hölder's inequality the left side is at most $\lVert m \rVert_{\mathcal{M}_p} \lVert f \rVert_p \lVert g \rVert_{p'}$, since $\varepsilon^{l/2} \int e^{-\pi \varepsilon |y|^2} dy = 1$. The functions $g$ are dense in $L^{p'}$, which gives the claim.
2. The unit ball of $\mathbb{R}^n = \mathbb{R}^2 \times \mathbb{R}^{n-2}$ has an indicator function that is continuous outside the sphere. So it is continuous at $(\xi, 0)$ for all $\xi \in \mathbb{R}^2$ with $|\xi| \ne 1$, and there $m_0$ is the indicator function of the unit disc. By part 1 the ball is not in $\mathcal{M}_p(\mathbb{R}^n)$ either.
:::

::: solution exr:hml-compute
The function `Room` of the package takes for $M$ the least power of $2$ above $2pN$, and for $D$ the largest integer with $pD < M$. `Lower` and `Torus` give these results.

| $N$ | square, $p = 4$ | $p = 6$ | $p = 8$ | disc, $p = 4$ | $p = 6$ | $p = 8$ |
| --- | --- | --- | --- | --- | --- | --- |
| $2$ | $1.2009$ | $1.3795$ | $1.4714$ | $1.1971$ | $1.3745$ | $1.5111$ |
| $4$ | $1.3062$ | $1.5374$ | $1.8317$ | $1.3336$ | $1.6396$ | $1.9092$ |
| $8$ | $1.3889$ | $1.7306$ | $2.1060$ | $1.4790$ | $1.9568$ | $2.4091$ |

For the square $N_p^2$ is an upper bound for all $N$. It is $5.83$ for $p = 4$ and $\cot^2 \frac{\pi}{16} = 25.27$ for $p = 8$, and at most $\big( \frac{24}{\pi} \big)^2 = 58.4$ for $p = 6$. All results for the disc are lower bounds for the norm of the unit disc in $\mathcal{M}_p(\mathbb{R}^2)$, by @prop:hml-lower-bound and rule 4, up to rounding errors. So the largest one in each column is the best. By Section 12.7 the true norm is infinite for all these $p$.
:::

::: solution exr:hml-lean
`fourierMultiplierCLM_apply` writes the operator as the transform, the product with the symbol, and the inverse transform. Between the two products a transform and its inverse cancel, and `smulLeftCLM_smulLeftCLM_apply` joins the products. This lemma needs the temperate growth.

```lean
import Mathlib.Analysis.Distribution.FourierMultiplier

open SchwartzMap FourierTransform

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] [FiniteDimensional ℝ E]
  [MeasurableSpace E] [BorelSpace E] {g h : E → ℂ}

/-- The operator of `g` after the operator of `h` has the symbol `g * h`. -/
theorem multiplier_comp (hg : g.HasTemperateGrowth) (hh : h.HasTemperateGrowth) (f : 𝓢(E, ℂ)) :
    fourierMultiplierCLM ℂ g (fourierMultiplierCLM ℂ h f) = fourierMultiplierCLM ℂ (g * h) f := by
  simp only [fourierMultiplierCLM_apply, FourierTransform.fourier_fourierInv_eq]
  rw [smulLeftCLM_smulLeftCLM_apply hg hh]

/-- So two operators of this kind commute. -/
theorem multiplier_comm (hg : g.HasTemperateGrowth) (hh : h.HasTemperateGrowth) (f : 𝓢(E, ℂ)) :
    fourierMultiplierCLM ℂ g (fourierMultiplierCLM ℂ h f) =
      fourierMultiplierCLM ℂ h (fourierMultiplierCLM ℂ g f) := by
  rw [multiplier_comp hg hh, multiplier_comp hh hg, mul_comm]
```
:::
