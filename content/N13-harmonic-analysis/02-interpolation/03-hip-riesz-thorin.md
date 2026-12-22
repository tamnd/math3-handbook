---
title: The theorem of Riesz and Thorin
---

A bound on $\lVert Tf \rVert_q$ is a bound on the integrals $\int (Tf) h \, d\nu$ with $\lVert h \rVert_{q'} \le 1$. Such an integral is a number, so we can hope to move $f$ and $h$ along analytic paths and apply the three lines theorem to the number. The next lemma allows us to test with simple functions $h$ only.

::: lemma lem:hip-converse (Converse of Hölder's inequality)
Let $\nu$ be $\sigma$-finite and $1 \le q \le \infty$. Let $g$ be measurable on $Y$ and integrable over each set of finite measure, and suppose that $\big| \int g h \, d\nu \big| \le K \lVert h \rVert_{q'}$ for all $h \in S(\nu)$. Then $\lVert g \rVert_q \le K$.
:::

::: proof
Let $Y_1 \subseteq Y_2 \subseteq \cdots$ be sets of finite measure with union $Y$. A bounded measurable function $h$ that vanishes outside $Y_n$ is a uniform limit of simple functions $h_k$ that vanish there. Then $\int g h_k \to \int g h$ and $\lVert h_k \rVert_{q'} \to \lVert h \rVert_{q'}$, so the bound holds for $h$ too.

Let $E_n = Y_n \cap \{ |g| \le n \}$ and $g_n = g 1_{E_n}$. Write $\operatorname{sgn} w = w / |w|$ for $w \ne 0$ and $\operatorname{sgn} 0 = 0$. If $q < \infty$, we take $h = \overline{\operatorname{sgn} g_n} \, |g_n|^{q-1}$. Then $\int g h = \lVert g_n \rVert_q^q$. If $q > 1$, then $\lVert h \rVert_{q'} = \lVert g_n \rVert_q^{q-1}$, and if $q = 1$, then $\lVert h \rVert_\infty \le 1$. In both cases $\lVert g_n \rVert_q \le K$, and $n \to \infty$ gives $\lVert g \rVert_q \le K$ by monotone convergence.

Let $q = \infty$. If $\{ |g| > K \}$ had positive measure, there would be $\delta > 0$, $n$ and a set $B \subseteq E_n$ with $0 < \nu(B) < \infty$ and $|g| \ge K + \delta$ on $B$. For $h = \overline{\operatorname{sgn} g} \, 1_B$ we would get $\int g h \ge (K + \delta) \nu(B) = (K + \delta) \lVert h \rVert_1$, a contradiction.
:::

We write $L^{p_0}(\mu) + L^{p_1}(\mu)$ for the space of the sums $g + h$ with $g \in L^{p_0}(\mu)$ and $h \in L^{p_1}(\mu)$.

::: theorem thm:hip-riesz-thorin (Riesz-Thorin theorem) {lean="none: new; Mathlib has the three lines theorem but no interpolation of operators"}
Let $\nu$ be $\sigma$-finite, and let $1 \le p_0, p_1, q_0, q_1 \le \infty$. Let $T$ be a linear map from the space $L^{p_0}(\mu) + L^{p_1}(\mu)$ of complex functions to the measurable functions on $Y$, with
$$ \lVert Tf \rVert_{q_0} \le M_0 \lVert f \rVert_{p_0} \quad (f \in L^{p_0}) , \qquad \lVert Tf \rVert_{q_1} \le M_1 \lVert f \rVert_{p_1} \quad (f \in L^{p_1}) . $$
Let $0 < \theta < 1$, and let $p$ and $q$ be as in @eq:hip-theta. Then $L^p(\mu) \subseteq L^{p_0}(\mu) + L^{p_1}(\mu)$, and
$$ \lVert Tf \rVert_q \le M_0^{1 - \theta} M_1^{\theta} \, \lVert f \rVert_p \qquad (f \in L^p(\mu)) . $$ {#eq:hip-riesz-thorin}
:::

How should $f$ move? On the line $\operatorname{Re} z = 0$ we know a bound for functions in $L^{p_0}$, and on $\operatorname{Re} z = 1$ for functions in $L^{p_1}$. The function $|f|^{p/p_0}$ is in $L^{p_0}$, and $|f|^{p/p_1}$ is in $L^{p_1}$. So we change the exponent of $|f|$ from $\frac{p}{p_0}$ to $\frac{p}{p_1}$ along the strip and keep the argument of $f$ fixed. The exponent is an affine function of $z$, so $|f|^{P(z)}$ is analytic in $z$. On a vertical line only the argument of $|f|^{P(z)}$ changes. This is the place where the scalars must be complex.

::: proof
*The case $p_0 = p_1$.* Then $p = p_0$, and $Tf$ lies in $L^{q_0}$ and in $L^{q_1}$ for $f \in L^p$. By @eq:hip-log-convex, $\lVert Tf \rVert_q \le \lVert Tf \rVert_{q_0}^{1-\theta} \lVert Tf \rVert_{q_1}^{\theta}$, which is at most the right side of @eq:hip-riesz-thorin. From now on $p_0 \ne p_1$, so $1 < p < \infty$.

*Simple functions.* Let $f \in S(\mu)$ with $\lVert f \rVert_p = 1$ and $h \in S(\nu)$ with $\lVert h \rVert_{q'} = 1$. Write
$$ f = \sum_k |a_k| e^{i \alpha_k} 1_{A_k} , \qquad h = \sum_l |b_l| e^{i \beta_l} 1_{B_l} , $$
finite sums with nonzero numbers $a_k, b_l$, disjoint sets $A_k$ and disjoint sets $B_l$, all of finite measure. For $z \in S$ let
$$ P(z) = p \Big( \frac{1 - z}{p_0} + \frac{z}{p_1} \Big) , \qquad Q(z) = q' \Big( \frac{1 - z}{q_0'} + \frac{z}{q_1'} \Big) , $$
and $Q(z) = 1$ if $q' = \infty$. Then $P(\theta) = Q(\theta) = 1$, because @eq:hip-theta implies the same relation for $\frac{1}{q'}$. Let
$$ f_z = \sum_k |a_k|^{P(z)} e^{i \alpha_k} 1_{A_k} , \qquad h_z = \sum_l |b_l|^{Q(z)} e^{i \beta_l} 1_{B_l} , \qquad F(z) = \int_Y (T f_z) \, h_z \, d\nu . $$
Since $T$ is linear,
$$ F(z) = \sum_{k, l} |a_k|^{P(z)} |b_l|^{Q(z)} e^{i (\alpha_k + \beta_l)} \int_{B_l} T 1_{A_k} \, d\nu . $$
The integrals are finite numbers, because $T 1_{A_k} \in L^{q_0}(\nu)$ and $\nu(B_l) < \infty$. So $F$ is a finite sum of terms $c \, e^{\lambda z}$ with real $\lambda$. It is entire, and it is bounded on $S$.

*The two sides.* Let $z = iy$. If $p_0 < \infty$, then $\operatorname{Re} P(iy) = \frac{p}{p_0}$, so $|f_{iy}|^{p_0} = |f|^p$ and $\lVert f_{iy} \rVert_{p_0} = 1$. If $p_0 = \infty$, then $\operatorname{Re} P(iy) = 0$, so $|f_{iy}| \le 1$. In the same way $\lVert h_{iy} \rVert_{q_0'} \le 1$. (If $q' = \infty$, then $q = q_0 = q_1 = 1$, and $h_z = h$ has the norm $1$ in $L^\infty$.) By Hölder's inequality and the first bound on $T$,
$$ |F(iy)| \le \lVert T f_{iy} \rVert_{q_0} \lVert h_{iy} \rVert_{q_0'} \le M_0 . $$
The same computation at $z = 1 + iy$ gives $|F(1 + iy)| \le M_1$. By @thm:hip-three-lines
$$ \Big| \int_Y (Tf) \, h \, d\nu \Big| = |F(\theta)| \le M_0^{1 - \theta} M_1^{\theta} . $$
This holds for all $h \in S(\nu)$ with norm $1$ in $L^{q'}$, and $Tf$ is integrable over sets of finite measure. So @lem:hip-converse gives @eq:hip-riesz-thorin for $f \in S(\mu)$.

*All of $L^p$.* We may assume that $p_0 < p < p_1$; otherwise exchange the two end points and replace $\theta$ by $1 - \theta$. Let $f \in L^p(\mu)$, let $E = \{ |f| > 1 \}$, and write $f = g + h$ with $g = f 1_E$ and $h = f - g$. Then $|g|^{p_0} \le |f|^p$, and $|h|^{p_1} \le |f|^p$ if $p_1 < \infty$, and $|h| \le 1$. So $g \in L^{p_0}$ and $h \in L^{p_1}$, which proves the inclusion.

Choose simple functions $s_n$ with $|s_n| \le |f|$ and $s_n \to f$, uniformly on the set where $|f| \le 1$. Since $s_n$ is simple and lies in $L^p$, it is in $S(\mu)$. Let $g_n = s_n 1_E$ and $h_n = s_n - g_n$. Then $|g_n - g|^{p_0} \le 2^{p_0} |f|^p$, so $g_n \to g$ in $L^{p_0}$ by dominated convergence. In the same way $h_n \to h$ in $L^{p_1}$ if $p_1 < \infty$, and for $p_1 = \infty$ this is the uniform convergence. Hence $T g_n \to T g$ in $L^{q_0}$ and $T h_n \to T h$ in $L^{q_1}$. A subsequence converges almost everywhere in both cases, so $T s_n \to T f$ almost everywhere along it. By Fatou's lemma (or directly, if $q = \infty$)
$$ \lVert T f \rVert_q \le \liminf_n \lVert T s_n \rVert_q \le M_0^{1-\theta} M_1^{\theta} \liminf_n \lVert s_n \rVert_p \le M_0^{1-\theta} M_1^{\theta} \lVert f \rVert_p . $$
:::

The **Riesz-Thorin theorem** says that the type diagram of a linear operator is convex, and that the logarithm of the norm is a convex function on it.

::: remark rem:hip-extension (Operators on simple functions)
The first two steps of the proof use $T$ only on $S(\mu)$. So let $T$ be linear on $S(\mu)$, with the two bounds for $f \in S(\mu)$ and $p < \infty$. Then @eq:hip-riesz-thorin holds on $S(\mu)$. Since $S(\mu)$ is dense in $L^p(\mu)$, $T$ has exactly one extension to a bounded operator $L^p(\mu) \to L^q(\nu)$. If $T$ is already defined and bounded from $L^r(\mu)$ to some $L^s(\nu)$ with $r < \infty$, then the two definitions agree on $L^p \cap L^r$. Indeed, the functions $s_n$ of the last step converge to $f$ in $L^p$ and in $L^r$.
:::

## The Hausdorff-Young inequality

N8 used @thm:plch-hausdorff-young without a proof. Here is the proof.

::: corollary cor:hip-hausdorff-young (Hausdorff-Young inequality) {lean="none: Mathlib has the transform on L1 and on L2, but not this inequality"}
Let $1 \le p \le 2$ and $f \in L^p(\mathbb{R}^n)$. Then $\lVert \mathcal{F} f \rVert_{p'} \le \lVert f \rVert_p$.
:::

::: proof
The transform $\mathcal{F}$ is linear on $L^1(\mathbb{R}^n) + L^2(\mathbb{R}^n)$. It satisfies $\lVert \mathcal{F} f \rVert_\infty \le \lVert f \rVert_1$ and $\lVert \mathcal{F} f \rVert_2 = \lVert f \rVert_2$. These are the cases $p = 1$ and $p = 2$. Let $1 < p < 2$, and apply @thm:hip-riesz-thorin with $p_0 = 1$, $q_0 = \infty$, $p_1 = q_1 = 2$, $M_0 = M_1 = 1$ and $\theta = 2 - \frac2p$. Then $\frac{1 - \theta}{1} + \frac{\theta}{2} = 1 - \frac{\theta}{2} = \frac1p$ and $\frac{1 - \theta}{\infty} + \frac{\theta}{2} = 1 - \frac1p = \frac{1}{p'}$. So $\lVert \mathcal{F} f \rVert_{p'} \le \lVert f \rVert_p$.
:::

The same lines work for Fourier series. The map $f \mapsto (\hat f(k))_k$ has norm $1$ from $L^1(\mathbb{T})$ to $\ell^\infty$ and from $L^2(\mathbb{T})$ to $\ell^2$, so it has norm at most $1$ from $L^p(\mathbb{T})$ to $\ell^{p'}$. The constant function $1$ shows that this norm is $1$. On $\mathbb{R}^n$ the constant $1$ is not the best one.

::: example ex:hip-gaussian (Gaussians)
Let $f(x) = e^{-\pi |x|^2}$ on $\mathbb{R}^n$. Then $\hat f = f$ (@thm:ftr-gaussian), and $\lVert f \rVert_p = p^{-n/(2p)}$. So
$$ \frac{\lVert \hat f \rVert_{p'}}{\lVert f \rVert_p} = \bigg( \frac{p^{1/p}}{(p')^{1/p'}} \bigg)^{n/2} . $$
For $n = 1$ this is $0.9367$ at $p = \frac43$ and $0.9532$ at $p = \frac32$. The block of the opening gave $0.9036$ at $p = \frac43$, which is less. Beckner proved that no function does better than the Gaussian [@beckner1975]: the ratio above is the norm of $\mathcal{F}$ from $L^p(\mathbb{R}^n)$ to $L^{p'}(\mathbb{R}^n)$. @exr:hip-beckner is about this theorem.
:::

## Real scalars are not enough

Let $T$ be a real operator: it takes real functions to real functions. Suppose that we know its two bounds for real functions only. For $f = u + iv$ we have $\lVert Tf \rVert_{q_j} \le \lVert Tu \rVert_{q_j} + \lVert Tv \rVert_{q_j} \le 2 M_j \lVert f \rVert_{p_j}$, so the theorem holds for $T$ with the constant $2 M_0^{1-\theta} M_1^{\theta}$. The next example shows that some extra factor is needed.

::: example ex:hip-real-complex (A matrix of size 2)
Let $A = \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$, so that $Ax = (x_1 + x_2, x_1 - x_2)$.

*From $\ell^\infty$ to $\ell^1$.* For real numbers $|x_1 + x_2| + |x_1 - x_2| = 2 \max(|x_1|, |x_2|)$, so the norm is $2$ with real scalars. With complex scalars the vector $(1, i)$ gives $2 |1 + i| = 2 \sqrt2$. This is the norm, because $|x_1 + x_2| + |x_1 - x_2| \le \sqrt2 \, (|x_1 + x_2|^2 + |x_1 - x_2|^2)^{1/2} = 2 \, (|x_1|^2 + |x_2|^2)^{1/2}$.

*From $\ell^2$ to $\ell^2$.* Here $\lVert Ax \rVert_2 = \sqrt2 \, \lVert x \rVert_2$ in both cases. *From $\ell^1$ to $\ell^\infty$* the norm is $1$, the largest modulus of an entry.

*From $\ell^4$ to $\ell^{4/3}$.* This is the midpoint of the first two. With complex scalars the theorem gives the bound $(2 \sqrt2)^{1/2} (\sqrt2)^{1/2} = 2$, and the vector $(1, i)$ attains it. If the theorem were true for real scalars, it would give $2^{1/2} (\sqrt2)^{1/2} = 2^{3/4} = 1.6818$. Now let $\varphi = \frac{1 + \sqrt5}{2}$ and $x = (\varphi, 1)$. Then $Ax = (\varphi^2, \varphi^{-1})$. Since $\varphi^4 + 1 = 3 \varphi^2$,
$$ \lVert x \rVert_4^4 = 3 \varphi^2 , \qquad \lVert Ax \rVert_{4/3}^{4/3} = \varphi^{8/3} + \varphi^{-4/3} = \varphi^{-4/3} (\varphi^4 + 1) = 3 \varphi^{2/3} , $$
and $\lVert Ax \rVert_{4/3} / \lVert x \rVert_4 = 3^{3/4} \varphi^{1/2} / (3^{1/4} \varphi^{1/2}) = \sqrt3 = 1.7321$. This is above $1.6818$.

The number $\sqrt3$ is the real norm. By symmetry it is enough to take $x = (1, a)$ with $0 \le a \le 1$. With $u = (1 + a)^{1/3}$ and $v = (1 - a)^{1/3}$ the derivative of the ratio in $a$ vanishes for $0 < a < 1$ only if $u - v = a^3 (u + v)$. For $r = \frac vu$ this says $(1 - r)(1 + r^3)^3 = (1 + r)(1 - r^3)^3$, and for $s = r + \frac1r$ it says $(s + 2)(s - 1)^3 = (s - 2)(s + 1)^3$, that is, $s^2 = 5$. So there is one critical point, $a = \frac{1}{\varphi}$. At $a = 0$ and $a = 1$ the ratio is $2^{3/4}$.
:::

@fig:hip-real-complex follows the two norms on the whole segment from $\ell^\infty \to \ell^1$ to $\ell^2 \to \ell^2$.

::: figure fig:hip-real-complex {fig=n13-hip-real-complex width=0.75}
The norm of the matrix from $\ell^p$ to $\ell^{p'}$ for $0 \le \frac1p \le \frac12$, on a logarithmic scale. With complex scalars the norm is $2^{3/2 - 2/p}$, a straight line. With real scalars it lies above its own chord. At $\frac1p = \frac14$ the three values are $2$, $\sqrt3$ and $2^{3/4}$.
:::

::: check chk:hip-riesz-thorin
1. A linear operator maps $L^1$ to $L^2$ with norm at most $8$ and $L^3$ to $L^6$ with norm at most $1$. Which bound follows for $\theta = \frac13$?
2. In which place does the proof use that $T$ is linear, and not only that $|T(f + g)| \le |Tf| + |Tg|$?
3. Why does the proof treat simple functions first and not $f \in L^p$ at once?
:::
