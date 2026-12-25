---
title: Spaces of details
---

Let $V_j$ be the space of the functions in $L^2(\mathbb{R})$ that are constant on each interval $[k 2^{-j}, (k + 1) 2^{-j})$. The orthogonal projection on $V_j$ takes mean values over these intervals. When $j$ grows by $1$ the space grows, and the step from $V_j$ to $V_{j + 1}$ adds the details of one scale (@fig:wvlt-spaces). Mallat and Meyer saw that a few properties of these spaces are enough for a theory.

::: definition def:wvlt-mra (Multiresolution analysis) {lean="none: Mathlib has no dilation and translation operators on L^2 of the line as maps on the closed subspaces, so a multiresolution analysis has no short definition there"}
A **multiresolution analysis** is a family of closed subspaces $V_j \subseteq L^2(\mathbb{R})$, $j \in \mathbb{Z}$, with these four properties.

1. $V_j \subseteq V_{j + 1}$ for all $j$.
2. $f(x)$ is in $V_j$ exactly when $f(2x)$ is in $V_{j + 1}$.
3. $\bigcap_j V_j = \{0\}$, and $\bigcup_j V_j$ is dense in $L^2(\mathbb{R})$.
4. There is a $\varphi \in V_0$ such that the functions $\varphi(x - k)$, $k \in \mathbb{Z}$, are an orthonormal basis of $V_0$.

The function $\varphi$ is a **scaling function** of the family.
:::

By property 2 the functions $\varphi_{j, k}$, $k \in \mathbb{Z}$, are an orthonormal basis of $V_j$. We write $P_j$ for the orthogonal projection on $V_j$.

::: figure fig:wvlt-spaces {fig=c6-wvlt-spaces width=0.95}
One function on $[0, 1]$ (thin) and its projections on $V_2$, $V_3$, $V_4$ and $V_5$ for the Haar scaling function (thick). Each projection has the mean values of the function on the intervals of length $2^{-j}$. Near the jump the error stays large on one interval of each scale.
:::

::: example ex:wvlt-shannon-spaces (Two families)
1. The step functions above, with $\varphi = \mathbf{1}_{[0, 1)}$. This is the multiresolution analysis of Haar.
2. Let $V_j$ be the space of the $f \in L^2(\mathbb{R})$ with $\hat f(\xi) = 0$ for almost all $|\xi| > 2^{j - 1}$. By @thm:smpl-orthonormal the functions $\operatorname{sinc}(x - k)$ are an orthonormal basis of $V_0$. So $\varphi = \operatorname{sinc}$ is a scaling function, and this is the multiresolution analysis of Shannon. The projection $P_j$ is the ideal filter before the sampling at the rate $2^j$.
:::

## The refinement equation

Since $\varphi \in V_0 \subseteq V_1$, the function $\varphi$ is a combination of the basis $\varphi_{1, n}(x) = \sqrt2 \, \varphi(2x - n)$ of $V_1$. So there is an $h \in \ell^2(\mathbb{Z})$ with
$$ \varphi(x) = \sqrt2 \sum_{n \in \mathbb{Z}} h[n] \, \varphi(2x - n) , \qquad h[n] = \langle \varphi_{1, n}, \varphi \rangle . $$ {#eq:wvlt-refinement}
This is the **refinement equation**. It says that $\varphi$ is made of smaller copies of itself. For Haar $h[0] = h[1] = \frac{1}{\sqrt2}$, because a box is two half boxes. The sequence $h$ is a filter, and we use its frequency response with the factor $\frac{1}{\sqrt2}$:
$$ m_0(\omega) = \frac{1}{\sqrt2} \, \hat h(\omega) = \frac{1}{\sqrt2} \sum_n h[n] \, e^{-in\omega} . $$ {#eq:wvlt-m0}
The transform of $\varphi(2x - n)$ is $\frac12 e^{-i\pi n \xi} \hat\varphi(\frac\xi2)$ by the rules for moves and for changes of scale (@prop:ftr-rules). They hold on $L^2(\mathbb{R})$ too, because both sides depend continuously on $\varphi$ in $L^2$, as for @eq:plch-rules. So @eq:wvlt-refinement becomes a product:
$$ \hat\varphi(\xi) = m_0(\pi\xi) \, \hat\varphi\big( \tfrac\xi2 \big) . $$ {#eq:wvlt-refinement-hat}

::: proposition prop:wvlt-refinement (Orthonormal translates) {lean="none: the orthonormal translates and the refinement equation need the periodization of the Fourier transform on L^2 and the dilation operator, which Mathlib does not have"}
Let $\varphi \in L^2(\mathbb{R})$.

1. The translates $\varphi(x - k)$, $k \in \mathbb{Z}$, are orthonormal exactly when
$$ \sum_{k \in \mathbb{Z}} |\hat\varphi(\xi + k)|^2 = 1 \quad \text{for almost every } \xi . $$ {#eq:wvlt-orthonormal}
2. If they are orthonormal and $\varphi$ satisfies @eq:wvlt-refinement with an $h \in \ell^2(\mathbb{Z})$, then
$$ |m_0(\omega)|^2 + |m_0(\omega + \pi)|^2 = 1 \quad \text{for almost every } \omega . $$ {#eq:wvlt-cmf}
3. If, in addition, $\varphi \in L^1(\mathbb{R})$ and $|\hat\varphi(0)| = 1$, then the closed spans $V_j$ of the $\varphi_{j, k}$, $k \in \mathbb{Z}$, are a multiresolution analysis with the scaling function $\varphi$.
:::

::: proof
*Part 1.* The translate $\varphi(x - k)$ has the transform $e^{-2\pi i k \xi} \hat\varphi(\xi)$. By Plancherel's theorem
$$ \int_{\mathbb{R}} \overline{\varphi(x)} \, \varphi(x - k) \, dx = \int_{\mathbb{R}} |\hat\varphi(\xi)|^2 e^{-2\pi i k\xi} \, d\xi = \int_0^1 F(\xi) \, e^{-2\pi i k \xi} \, d\xi , \qquad F(\xi) = \sum_l |\hat\varphi(\xi + l)|^2 . $$
The function $F$ has the period $1$ and is integrable on $[0, 1]$. The translates are orthonormal exactly when the Fourier coefficient of index $k$ of $F$ is $1$ for $k = 0$ and $0$ for $k \ne 0$. By @thm:fser-uniqueness this means $F = 1$ almost everywhere.

*Part 2.* Put $2\xi$ into $F$ and use @eq:wvlt-refinement-hat. The function $m_0$ has the period $2\pi$, so the terms with even $l$ have the factor $|m_0(2\pi\xi)|^2$ and those with odd $l$ the factor $|m_0(2\pi\xi + \pi)|^2$:
$$ 1 = F(2\xi) = \sum_l \big| m_0(2\pi\xi + \pi l) \big|^2 \, \big| \hat\varphi\big( \xi + \tfrac l2 \big) \big|^2 = |m_0(2\pi\xi)|^2 F(\xi) + |m_0(2\pi\xi + \pi)|^2 F\big( \xi + \tfrac12 \big) . $$
Both values of $F$ on the right are $1$.

*Part 3.* The functions $\varphi_{j, k}$ are an orthonormal basis of $V_j$, so properties 2 and 4 hold. By @eq:wvlt-refinement $\varphi_{j, k} = \sum_n h[n] \, \varphi_{j + 1, 2k + n}$, so property 1 holds. For property 3 it is enough to show that $P_j f \to f$ as $j \to \infty$ and $P_j f \to 0$ as $j \to -\infty$ for all $f$ in a dense set, because $\lVert P_j \rVert \le 1$. A function $f$ in all $V_j$ then has $f = P_j f \to 0$.

First let $\hat f$ be bounded with $\hat f(\xi) = 0$ for $|\xi| > R$, and let $2^j \ge 2R$. By Plancherel's theorem
$$ \langle \varphi_{j, k}, f \rangle = 2^{-j/2} \int_{|\xi| \le 2^{j - 1}} \overline{\hat\varphi(2^{-j} \xi)} \, \hat f(\xi) \, e^{2\pi i k 2^{-j} \xi} \, d\xi . $$
These are the Fourier coefficients of a function on an interval of length $2^j$. So Parseval's identity gives
$$ \lVert P_j f \rVert^2 = \sum_k |\langle \varphi_{j, k}, f \rangle|^2 = \int_{\mathbb{R}} |\hat\varphi(2^{-j} \xi)|^2 \, |\hat f(\xi)|^2 \, d\xi . $$ {#eq:wvlt-projection}
Here $|\hat\varphi| \le 1$ by part 1, and $\hat\varphi$ is continuous with $|\hat\varphi(0)| = 1$. By dominated convergence $\lVert P_j f \rVert^2 \to \lVert f \rVert^2$ as $j \to \infty$, so $\lVert f - P_j f \rVert^2 = \lVert f \rVert^2 - \lVert P_j f \rVert^2 \to 0$.

Now let $f$ be $0$ outside $[-R, R]$, and let $2^j R < \frac12$. By the Cauchy-Schwarz inequality
$$ \lVert P_j f \rVert^2 \le \lVert f \rVert^2 \sum_k \int_{-R}^R |\varphi_{j, k}(x)|^2 \, dx = \lVert f \rVert^2 \sum_k \int_{-2^j R}^{2^j R} |\varphi(y - k)|^2 \, dy . $$
The sum is the integral of $|\varphi|^2$ over the points whose distance to $\mathbb{Z}$ is at most $2^j R$. It tends to $0$ as $j \to -\infty$, by dominated convergence.
:::

Both classes of functions in part 3 are dense in $L^2(\mathbb{R})$. The equation @eq:wvlt-cmf is a condition on the filter only. Such filters were known to engineers before wavelets.

::: definition def:wvlt-conjugate-mirror (Conjugate mirror filter)
A sequence $h \in \ell^2(\mathbb{Z})$ is a **conjugate mirror filter** if $m_0 = \frac{1}{\sqrt2} \hat h$ satisfies @eq:wvlt-cmf.
:::

::: lean def:wvlt-conjugate-mirror
:::

In terms of the taps, @eq:wvlt-cmf says that $h$ is orthogonal to its moves by even numbers:
$$ \sum_n \overline{h[n]} \, h[n + 2k] = \begin{cases} 1 & k = 0 , \\ 0 & k \ne 0 . \end{cases} $$ {#eq:wvlt-cmf-taps}
Indeed the left side is the Fourier coefficient of index $2k$ of $|\hat h|^2$, up to the sign of the index. The sum $|\hat h(\omega)|^2 + |\hat h(\omega + \pi)|^2$ keeps exactly the coefficients of even index and doubles them.

If $h$ is a conjugate mirror filter with finitely many taps and $\hat\varphi$ is continuous with $\hat\varphi(0) \ne 0$, then @eq:wvlt-refinement-hat at $\xi = 0$ gives
$$ m_0(0) = 1 , \qquad \sum_n h[n] = \sqrt2 , \qquad m_0(\pi) = 0 , $$ {#eq:wvlt-sum}
where the last value comes from @eq:wvlt-cmf. So $h$ passes slow signals and stops the frequency $\pi$. It is a low-pass filter.

::: example ex:wvlt-hat (The hat function)
Let $\varphi(x) = \max(0, 1 - |x - 1|)$, a hat on $[0, 2]$. A drawing shows that it is made of three hats of half the width:
$$ \varphi(x) = \tfrac12 \varphi(2x) + \varphi(2x - 1) + \tfrac12 \varphi(2x - 2) , \qquad h = \tfrac{1}{2\sqrt2} \, (1, 2, 1) . $$
So $\varphi$ satisfies a refinement equation, with $m_0(\omega) = \big( \frac{1 + e^{-i\omega}}{2} \big)^2$. But
$$ |m_0(\omega)|^2 + |m_0(\omega + \pi)|^2 = \cos^4 \tfrac\omega2 + \sin^4 \tfrac\omega2 = 1 - \tfrac12 \sin^2 \omega , $$
so the translates are not orthonormal. Indeed $\lVert \varphi \rVert^2 = \frac23$ and $\int \varphi(x) \varphi(x - 1) \, dx = \frac16$. The sum $F(\xi) = \frac23 + \frac13 \cos 2\pi\xi$ lies between $\frac13$ and $1$. The function with the transform $\hat\varphi/\sqrt F$ has orthonormal translates by part 1, but there is no bounded interval outside which it is $0$.
:::

::: check chk:wvlt-mra
1. In the family of Haar, for which $j$ is $\mathbf{1}_{[1/4, 1)}$ in $V_j$?
2. What are $m_0$ and $h$ for the scaling function $\operatorname{sinc}$?
3. Is $h = (\frac12, \frac12, \frac12, -\frac12)$ a conjugate mirror filter? Is $\sum_n h[n] = \sqrt2$?
:::
