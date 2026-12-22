---
title: Which bounds can hold?
---

For $f \in L^2(\mathbb{R})$ the [[hilbert-transform|Hilbert transform]] $Hf$ is the function in $L^2(\mathbb{R})$ with
$$ \widehat{Hf}(\xi) = -i \operatorname{sgn}(\xi) \, \hat f(\xi) . $$ {#eq:hht-symbol}
The function $-i \operatorname{sgn} \xi$, by which we multiply $\hat f$, is the *symbol* of $H$; N8 calls it the multiplier. By @thm:plch-hilbert-unitary, $\lVert Hf \rVert_2 = \lVert f \rVert_2$, $H^2 = -I$, and $Hf$ is real for real $f$. The last fact gives $H \overline f = \overline{Hf}$, and with it the formula $\langle Hf, g \rangle = - \langle f, Hg \rangle$ of N8 becomes
$$ \int_{\mathbb{R}} (Hf) \, g \, dx = - \int_{\mathbb{R}} f \, (Hg) \, dx \qquad (f, g \in L^2(\mathbb{R})) . $$ {#eq:hht-transpose}

::: example ex:hht-pairs (Two pairs)
1. For $a < b$, $H 1_{[a, b]}(x) = \frac1\pi \log \big| \frac{x - a}{x - b} \big|$, by @exr:plch-hilbert-interval. The function is positive near $b$ and negative near $a$.
2. The Hilbert transform of $\frac{1}{1 + x^2}$ is $\frac{x}{1 + x^2}$, by the example after @thm:plch-hilbert-unitary. The first function is in $L^1$. The second is in $L^p$ for each $p > 1$, but it is not in $L^1$.
:::

The symbol $-i \operatorname{sgn} \xi$ does not change if we replace $\xi$ by $\xi / r$ with $r > 0$, and it changes its sign if we replace $\xi$ by $-\xi$. So
$$ H\big( f(r \, \cdot) \big)(x) = (Hf)(rx) , \qquad H\big( f(- \, \cdot) \big)(x) = -(Hf)(-x) , $$ {#eq:hht-symmetry}
and $H$ commutes with translations (@exr:hht-scaling). Let us look at a bound $\lVert Hf \rVert_q \le C \lVert f \rVert_p$ with $f(rx)$ in the place of $f(x)$. The left side gets the factor $r^{-1/q}$ and the right side the factor $r^{-1/p}$. For $p \ne q$ we can choose $r$ so that the bound fails. So $q = p$ is the only case.

The block excludes $p = \infty$ and $p = 1$. In fact $Hf$ is never integrable for $f \in L^1$ with $\int f \ne 0$, by @exr:hht-mean-zero, with the extension of $H$ to $L^1$ from @sec:hht-weak. The reason is again the tail $\frac{1}{\pi x} \int f$.

Until now $H$ is defined on $L^2(\mathbb{R})$. Let $f \in L^p$. At almost every $x$ with $f(x) \ne 0$ the integral $\frac1\pi \int \frac{f(y)}{x - y} \, dy$ does not converge absolutely, so it does not define $Hf$. We go on in three steps:

1. The bound $\lVert Hf \rVert_p \le C \lVert f \rVert_p$ on $L^2 \cap L^p$ extends $H$ to $L^p$ for $1 < p < \infty$ (@sec:hht-riesz).
2. A weak bound on $L^1 \cap L^2$ extends $H$ to $L^1$, with limits in measure (@sec:hht-weak).
3. For $1 \le p < \infty$ the truncated integrals converge to $Hf(x)$ for almost every $x$ (@sec:hht-truncations).

::: check chk:hht-opening
1. For which $x$ is $H 1_{[0,1]}(x) = 0$?
2. The function $f$ is in $L^2(\mathbb{R})$ and $Hf = f$. What is $f$?
3. A linear operator $T$ satisfies $T(f(r \, \cdot)) = r^{-1} (Tf)(r \, \cdot)$ for $r > 0$. Which exponents can satisfy $\lVert Tf \rVert_q \le C \lVert f \rVert_p$ with $f, Tf \neq 0$?
:::
