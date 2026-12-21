---
title: The transform on Lp
---

We now have two bounds for the transform. For $f \in L^1(\mathbb{R}^n)$, $\lVert \hat f \rVert_\infty \le \lVert f \rVert_1$, since $|e^{-2\pi i x \cdot \xi}| = 1$. For $f \in L^2(\mathbb{R}^n)$, $\lVert \mathcal{F} f \rVert_2 = \lVert f \rVert_2$. The exponents between $1$ and $2$ are joined by the conjugate exponent $p' = \frac{p}{p - 1}$, with $\frac1p + \frac{1}{p'} = 1$.

A function $f \in L^p(\mathbb{R}^n)$ with $1 < p < 2$ has a transform. Split $f = f_1 + f_2$, where $f_1 = f \mathbf{1}_{\{|f| > 1\}}$ and $f_2 = f \mathbf{1}_{\{|f| \le 1\}}$. Then $|f_1| \le |f|^p$ and $|f_2|^2 \le |f|^p$, so $f_1 \in L^1$ and $f_2 \in L^2$, and we set $\mathcal{F} f = \hat f_1 + \mathcal{F} f_2$. Another splitting gives the same function, because the two definitions agree on $L^1 \cap L^2$ by part 2 of @thm:plch-plancherel. The next theorem says how large $\mathcal{F} f$ is.

::: theorem thm:plch-hausdorff-young (Hausdorff-Young inequality)
Let $1 \le p \le 2$ and $f \in L^p(\mathbb{R}^n)$. Then $\mathcal{F} f \in L^{p'}(\mathbb{R}^n)$ and
$$ \lVert \mathcal{F} f \rVert_{p'} \le \lVert f \rVert_p . $$
:::

The inequality is the **Hausdorff-Young inequality**. Its proof is not given here. It interpolates between the two cases $p = 1$ and $p = 2$, and the theorem that does this, due to M. Riesz and Thorin, is proved in Volume N13. For Fourier series, W. H. Young proved the inequality for the coefficients when $p'$ is an even integer [@young1912], and Hausdorff proved it for every $p'$ [@hausdorff1923]. Titchmarsh carried it over to Fourier integrals, and his book gives a proof [@titchmarsh1937].

For the Gaussian $g(x) = e^{-\pi x^2}$ on $\mathbb{R}$, $\hat g = g$ and $\lVert g \rVert_p = p^{-1/(2p)}$. With $p = \frac43$ and $p' = 4$,
$$ \frac{\lVert \hat g \rVert_4}{\lVert g \rVert_{4/3}} = \frac{4^{-1/8}}{(4/3)^{-3/8}} = \frac{0.840896}{0.897735} = 0.936687 . $$
So for $p = \frac43$ the inequality is strict for the Gaussian, unlike the case $p = 2$.

## Only the exponent $p'$

Suppose that $\lVert \hat f \rVert_q \le C \lVert f \rVert_p$ for all $f \in \mathcal{S}(\mathbb{R}^n)$. Let $f_\lambda(x) = f(\lambda x)$ for $\lambda > 0$. Then $\lVert f_\lambda \rVert_p = \lambda^{-n/p} \lVert f \rVert_p$, and $\hat f_\lambda(\xi) = \lambda^{-n} \hat f(\xi / \lambda)$ gives $\lVert \hat f_\lambda \rVert_q = \lambda^{-n + n/q} \lVert \hat f \rVert_q$. Both sides scale in the same way for all $\lambda$ only if $-n + \frac{n}{q} = -\frac{n}{p}$, that is, $q = p'$.

The pairs with $q = p'$ and $p > 2$ fail as well. Take the chirp $f_t(x) = e^{-\pi (1 - i t) x^2}$ on $\mathbb{R}$, with $t$ real. Its modulus is $g$, so $\lVert f_t \rVert_p = \lVert g \rVert_p$. By the Gaussian transform of Chapter 5 and analytic continuation in the parameter, $\hat f_t(\xi) = (1 - i t)^{-1/2} e^{-\pi \xi^2 / (1 - i t)}$, whose modulus is $(1 + t^2)^{-1/4} e^{-\pi \xi^2 / (1 + t^2)}$. A computation gives
$$ \frac{\lVert \hat f_t \rVert_{p'}}{\lVert f_t \rVert_p} = c_p \, (1 + t^2)^{\frac14 - \frac{1}{2p}} , $$ {#eq:plch-chirp}
with $c_p$ independent of $t$. For $p > 2$ the exponent is positive, so the ratio is unbounded. For $p = 4$ it equals $1.9008$, $3.3761$ and $6.0035$ at $t = 10$, $100$ and $1000$. The chirp spreads its transform over a wide band without changing $|f_t|$. @fig:plch-lp shows the exponents.

::: figure fig:plch-lp {fig=n8-plch-lp width=0.55}
The square of pairs $(\frac1p, \frac1q)$. A bound $\lVert \hat f \rVert_q \le C \lVert f \rVert_p$ can hold only on the line $\frac1p + \frac1q = 1$. It holds on the solid half, from $L^1 \to L^\infty$ to Plancherel's theorem at $(\frac12, \frac12)$, and fails on the dashed half.
:::

So for $p > 2$ there is no bound in the norm of $L^{p'}$. In fact, the transform of a function in $L^p$ with $p > 2$ need not be a function at all. Chapter 8 treats such functions as tempered distributions, where the transform is always defined.

::: check chk:plch-lp
1. What does the Hausdorff-Young inequality say for $p = 1$ and for $p = 2$?
2. Use the scaling argument to show that no bound $\lVert \hat f \rVert_2 \le C \lVert f \rVert_1$ holds on $\mathcal{S}(\mathbb{R})$.
3. Why does the chirp not contradict the theorem for $p = \frac43$?
:::
