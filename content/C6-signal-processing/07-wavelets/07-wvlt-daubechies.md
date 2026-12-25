---
title: Daubechies's filters
---

Which filters give a wavelet with $p$ vanishing moments? By @prop:wvlt-strang-fix the factor $\big( \frac{1 + e^{-i\omega}}{2} \big)^p$ must divide $m_0$. The rest is a question about one polynomial. Ingrid Daubechies answered it in 1988.

::: theorem thm:wvlt-daubechies (Daubechies) {lean="none: Daubechies's theorem needs the Bezout identity for the polynomials of the filter, spectral factorization and the infinite product of Cohen, which Mathlib does not have"}
Let $p \ge 1$.

1. Let $h$ be a real conjugate mirror filter with finitely many taps and the sum $\sqrt2$, and let $m_0$ have a zero of order at least $p$ at $\pi$. If $h[N_1]$ and $h[N_2]$ are the first and the last nonzero tap, then $N_2 - N_1 + 1 \ge 2p$.
2. There is such a filter with exactly $2p$ taps $h[0], \dots, h[2p - 1]$. It satisfies the conditions of @thm:wvlt-cohen. Its functions $\varphi$ and $\psi$ live on intervals of length $2p - 1$, the wavelet $\psi$ has $p$ vanishing moments, and the $\psi_{j, k}$ are an orthonormal basis of $L^2(\mathbb{R})$.
:::

::: proof
*Step 1: one polynomial.* Let $h$ be as in part 1. Then $m_0(\omega) = \big( \frac{1 + e^{-i\omega}}{2} \big)^p r(\omega)$, where $r$ is a trigonometric polynomial with real coefficients and $N_2 - N_1 - p + 1$ taps. Since $r(-\omega) = \overline{r(\omega)}$, the function $|r|^2$ is even. So it is a polynomial in $\cos \omega$, of the degree $N_2 - N_1 - p$, because the product of the first and the last tap of $r$ is not $0$. Put
$$ y = \sin^2 \tfrac\omega2 = \tfrac12 (1 - \cos \omega) , \qquad \Big| \frac{1 + e^{-i\omega}}{2} \Big|^2 = \cos^2 \tfrac\omega2 = 1 - y , \qquad |r(\omega)|^2 = B(y) , $$ {#eq:wvlt-y}
with a real polynomial $B$ of degree $N_2 - N_1 - p$. When $\omega$ grows by $\pi$, $y$ changes to $1 - y$. So @eq:wvlt-cmf becomes
$$ (1 - y)^p B(y) + y^p B(1 - y) = 1 . $$ {#eq:wvlt-bezout}
It holds for $0 \le y \le 1$, and hence for all $y$.

*Step 2: the smallest solution.* Let $B$ be any polynomial with @eq:wvlt-bezout. The second term begins with $y^p$, so the Taylor series of $B(y)$ and of $(1 - y)^{-p} = \sum_k \binom{p - 1 + k}{k} y^k$ at $0$ agree up to the power $y^{p - 1}$. So
$$ B(y) = B_p(y) + y^p R(y) , \qquad B_p(y) = \sum_{k=0}^{p - 1} \binom{p - 1 + k}{k} \, y^k , $$ {#eq:wvlt-smallest}
with some polynomial $R$. The coefficient of $y^{p - 1}$ in $B$ is $\binom{2p - 2}{p - 1} \ne 0$. So the degree of $B$ is at least $p - 1$, which gives $N_2 - N_1 \ge 2p - 1$. This is part 1.

*Step 3: $B_p$ is a solution.* The polynomials $(1 - y)^p$ and $y^p$ have no common factor. By Bézout's identity (@prop:minp-bezout) there are polynomials $U$ and $V$ with $(1 - y)^p U(y) + y^p V(y) = 1$. We divide $U$ by $y^p$ with remainder and add the multiple of $(1 - y)^p$ to $V$. So we may take $U$ of degree below $p$, and then $V$ has degree below $p$ too. This pair is unique: for two pairs $y^p$ divides the difference of the two $U$, which is then $0$. Exchange $y$ and $1 - y$. The pair $V(1 - y)$, $U(1 - y)$ solves the same equation, so $V(y) = U(1 - y)$. Hence $U$ solves @eq:wvlt-bezout. Its degree is below $p$, and Step 2 gives $U = B_p$.

*Step 4: the square root.* All coefficients of $B_p$ are positive, so $B_p(y) \ge 1$ for $0 \le y \le 1$. So $B_p\big( \sin^2 \frac\omega2 \big)$ is a positive trigonometric polynomial of degree $p - 1$. By the theorem of Fejér and Riesz (@thm:ztrf-fejer-riesz) it is $|r(\omega)|^2$ with $r(\omega) = \sum_{n=0}^{p - 1} r_n e^{-in\omega}$. The factor whose zeros lie in the unit disc is unique up to a constant, so for a power spectrum with real coefficients we can take the $r_n$ real. Since $B_p(0) = 1$, we can also choose the sign with $r(0) = 1$. Put
$$ m_0(\omega) = \Big( \frac{1 + e^{-i\omega}}{2} \Big)^p r(\omega) , \qquad h[n] = \sqrt2 \cdot (\text{coefficient of } e^{-in\omega} \text{ in } m_0) . $$ {#eq:wvlt-factor}
This is a polynomial of degree $2p - 1$ in $e^{-i\omega}$, so $h$ has the taps $h[0], \dots, h[2p - 1]$, and none before or after. It satisfies @eq:wvlt-cmf by Step 3, and its sum is $\sqrt2 \, m_0(0) = \sqrt2$. In $[-\pi, \pi]$ the only zeros of $m_0$ are $\pm\pi$, because $|r|^2 \ge 1$. So @thm:wvlt-cohen applies, and @thm:wvlt-mallat-meyer gives the basis. @prop:wvlt-strang-fix gives the vanishing moments.
:::

These are the **Daubechies wavelets**. For $p = 1$ we have $B_1 = 1$ and get Haar again. By part 1 no real filter with fewer taps has as many vanishing moments.

::: example ex:wvlt-daubechies-four (The filter with four taps)
For $p = 2$ we have $B_2(y) = 1 + 2y = 2 - \cos \omega$. We look for $r(\omega) = \alpha + \beta e^{-i\omega}$ with $|r|^2 = \alpha^2 + \beta^2 + 2\alpha\beta \cos \omega$ and $r(0) = 1$. So
$$ \alpha^2 + \beta^2 = 2 , \quad 2\alpha\beta = -1 , \quad \alpha + \beta = 1 , \qquad \text{hence} \quad \alpha = \frac{1 + \sqrt3}{2} , \quad \beta = \frac{1 - \sqrt3}{2} . $$ {#eq:wvlt-r-four}
The product with $\big( \frac{1 + e^{-i\omega}}{2} \big)^2 = \frac14 (1 + 2 e^{-i\omega} + e^{-2i\omega})$ has the coefficients $\frac14 (\alpha, \, 2\alpha + \beta, \, \alpha + 2\beta, \, \beta)$. Times $\sqrt2$ they are the taps @eq:wvlt-four. If we exchange $\alpha$ and $\beta$, we get the same filter in the reverse order.
:::

For larger $p$ the zeros of $B_p$ must be found by a computer. For $p = 3$ and $p = 4$ the taps are
$$ \begin{aligned} h &= (0.332671, \ 0.806892, \ 0.459878, \ -0.135011, \ -0.085441, \ 0.035226) , \\ h &= (0.230378, \ 0.714847, \ 0.630881, \ -0.027984, \ -0.187035, \ 0.030841, \ 0.032883, \ -0.010597) . \end{aligned} $$ {#eq:wvlt-longer}
Of each group of zeros we may take those inside or outside the circle, so there are several filters with $2p$ taps. All zeros inside the unit disc is the usual choice. By @prop:ztrf-energy-delay it puts the most energy into the first taps. @fig:wvlt-daubechies shows the functions.

::: figure fig:wvlt-daubechies {fig=c6-wvlt-daubechies width=0.95}
The scaling functions $\varphi$ (top) and the wavelets $\psi$ (bottom) for $p = 2, 3, 4$. They live on intervals of length $3$, $5$ and $7$. With $p$ the functions become longer and smoother.
:::

## Smoothness

The functions in @fig:wvlt-daubechies are continuous, but those for $p = 2$ have corners at every scale. For $p = 2$ the functions $\varphi$ and $\psi$ are Hölder of the order
$$ 2 - \log_2 (1 + \sqrt3) = 0.5500 , $$ {#eq:wvlt-holder}
and of no higher order. The two factors $\frac{1 + e^{-i\omega}}{2}$ give smoothness, and the rest $r$ takes a part of it away. For large $p$ the order of smoothness grows like $0.2075 \, p$. We state both results without proof [@daubechies1992, Chapter 7].

So there is a price. Each new vanishing moment costs two more taps, and the functions become longer, so more of them meet a jump. For large $p$ it gives only about a fifth of a derivative. In practice filters with $4$ to $20$ taps are used. Long filters suit smooth signals, and short ones suit signals with many jumps.

::: check chk:wvlt-daubechies
1. Find $B_3(y)$ and check @eq:wvlt-bezout for $p = 3$ at $y = \frac12$.
2. How many taps does a real filter need at least for $5$ vanishing moments, and how long is the support of $\psi$?
3. Why does the filter of @ex:wvlt-stretched not contradict part 2 of @thm:wvlt-daubechies?
:::
