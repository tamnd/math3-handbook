---
title: Morera's theorem and limits
---

Goursat's theorem says that the integral of a holomorphic function over the boundary of each triangle is $0$. The converse holds for continuous functions, and it is the tool that shows that limits of holomorphic functions are holomorphic.

## Morera's theorem

::: theorem thm:cif-morera (Morera's theorem)
Let $U$ be open and $f \colon U \to \mathbb{C}$ continuous. Suppose that $\oint_{\partial T} f(z) \, dz = 0$ for each closed triangle $T \subseteq U$. Then $f$ is holomorphic on $U$.
:::

::: proof
Holomorphy is a property at each point, so it is enough to prove it on each disc $D \subseteq U$. A disc is star-shaped about its centre, so by @cor:cint-primitive-star the function $f$ has a primitive $F$ on $D$, with $F' = f$. Then $F$ is holomorphic on $D$, and by @cor:cif-smooth its derivative $f$ is holomorphic as well.
:::

::: lean thm:cif-morera
:::

This is **Morera's theorem**. With Goursat's theorem it says that a continuous function is holomorphic exactly when its integrals over small triangles vanish. Unlike complex differentiability, this condition is about integrals, and integrals behave well under limits.

::: example ex:cif-morera-line (A line does not matter)
Let $f$ be continuous on a disc $D$ about a real point and holomorphic on $D \setminus \mathbb{R}$. Then $f$ is holomorphic on $D$. Let $T \subseteq D$ be a closed triangle that meets the real axis, and let $T_\varepsilon^{\pm}$ be the parts of $T$ with $\pm \operatorname{Im} z \ge \varepsilon$. Each part is a convex polygon inside the convex open set $D \cap \{ \pm \operatorname{Im} z > 0 \}$, where $f$ is holomorphic, so its boundary integral is $0$ by @thm:cint-cauchy-disc. As $\varepsilon \to 0$, these integrals tend to the integrals over the parts of $T$ above and below the axis, by the uniform continuity of $f$ on $T$. Their sum is $\oint_{\partial T} f$, since the two runs along the axis cancel. So Morera's theorem applies. Chapter 8 uses this fact for the reflection principle.
:::

## Locally uniform convergence

The geometric series $\sum_n z^n$ converges to $1/(1 - z)$ on $\mathbb{D}$, but not uniformly: for each $n$ the error $|z|^n / |1 - z|$ is unbounded on $\mathbb{D}$. On each smaller disc $\bar D(0, \rho)$ with $\rho < 1$ the error is at most $\rho^n/(1 - \rho)$, which tends to $0$. @fig:cif-weierstrass shows this on the real segment. Convergence of this kind is the natural one for holomorphic functions.

::: figure fig:cif-weierstrass {fig=n5-cif-weierstrass width=0.62}
The error $x^n/(1 - x)$ of the partial sum $1 + x + \dots + x^{n-1}$ of the geometric series at $x \in [0, 1)$, for $n = 4$, $8$ and $16$. On the shaded part $[0, 0.8]$ the largest error is $0.8^n/0.2$, which tends to $0$. Near $1$ the error is unbounded for every $n$.
:::

::: definition def:cif-locally-uniform (Locally uniform convergence)
Let $U \subseteq \mathbb{C}$ be open, and let $f_n$ and $f$ be functions on $U$. The sequence $(f_n)$ has **locally uniform convergence** to $f$ on $U$ if it converges uniformly to $f$ on each compact set $K \subseteq U$ (@def:nsp-uniform-convergence). A series converges locally uniformly when its partial sums do.
:::

::: lean def:cif-locally-uniform
:::

It is enough to check uniform convergence on a closed disc about each point. A compact set $K \subseteq U$ is covered by the open discs about its points whose closures lie in $U$ and on which the sequence converges uniformly. Finitely many of them cover $K$, and uniform convergence on finitely many sets is uniform convergence on their union.

::: theorem thm:cif-weierstrass (Weierstrass's theorem on limits)
Let $U$ be open, let $f_n$ be holomorphic on $U$, and let $f_n \to f$ locally uniformly on $U$. Then $f$ is holomorphic on $U$, and for each $k \ge 1$ the derivatives $f_n^{(k)}$ converge to $f^{(k)}$ locally uniformly on $U$.
:::

::: proof
The limit $f$ is continuous on each closed disc in $U$, as a uniform limit of continuous functions (@thm:nsp-uniform-limit), so it is continuous on $U$. Let $T \subseteq U$ be a closed triangle. Its boundary is compact, so $f_n \to f$ uniformly on it, and by @prop:cint-uniform-limit and @thm:cint-goursat,
$$ \oint_{\partial T} f(z) \, dz = \lim_{n \to \infty} \oint_{\partial T} f_n(z) \, dz = 0 . $$
By @thm:cif-morera, $f$ is holomorphic.

For the derivatives, let $\bar D(a, 2\rho) \subseteq U$, and let $\varepsilon_n$ be the largest value of $|f_n - f|$ on that closed disc. For $|z - a| \le \rho$, the closed disc $\bar D(z, \rho)$ lies in $\bar D(a, 2\rho)$. Cauchy's estimate @eq:cif-estimates for $f_n - f$ on $C(z, \rho)$ gives
$$ |f_n'(z) - f'(z)| \le \frac{\varepsilon_n}{\rho} \to 0 . $$
So $f_n' \to f'$ uniformly on $\bar D(a, \rho)$, and so locally uniformly on $U$. Apply this to $f_n'$ in place of $f_n$ and use induction on $k$.
:::

::: lean thm:cif-weierstrass
:::

The theorem has no analogue on the real line. By the theorem of Weierstrass in N3 (@thm:sw-weierstrass), the function $|x|$ on $[-1, 1]$ is a uniform limit of polynomials, and it has no derivative at $0$. Uniform limits of real differentiable functions can be nowhere differentiable. For holomorphic functions the limit keeps all the structure.

::: corollary cor:cif-series (Series of holomorphic functions)
Let $f_n$ be holomorphic on $U$, and suppose that each point of $U$ has a closed disc $\bar D \subseteq U$ with $\sum_n \max_{\bar D} |f_n| < \infty$. Then $f = \sum_n f_n$ is holomorphic on $U$, and $f^{(k)} = \sum_n f_n^{(k)}$ for each $k$.
:::

::: proof
By the M-test the series converges uniformly on each such disc, so locally uniformly. Apply @thm:cif-weierstrass to the partial sums.
:::

::: lean cor:cif-series
:::

::: example ex:cif-zeta (The zeta function)
For an integer $n \ge 1$ put $n^{-z} = e^{-z \ln n}$, an entire function with $|n^{-z}| = n^{-\operatorname{Re} z}$. On the half plane $\operatorname{Re} z \ge \sigma$ with $\sigma > 1$, the terms are bounded by $n^{-\sigma}$, and $\sum_n n^{-\sigma} < \infty$. Each point of the half plane $\operatorname{Re} z > 1$ has a closed disc inside some such half plane. So by @cor:cif-series,
$$ \zeta(z) = \sum_{n = 1}^{\infty} \frac{1}{n^z} $$
is holomorphic for $\operatorname{Re} z > 1$, with $\zeta'(z) = -\sum_n (\ln n) \, n^{-z}$. Chapter 12 extends $\zeta$ to $\mathbb{C} \setminus \{1\}$.
:::

## Functions defined by integrals

Many functions are integrals that depend on a parameter: the Laplace and Fourier transforms, and the gamma function of Chapter 12. Morera's theorem shows that they are holomorphic in the parameter.

::: proposition prop:cif-integral-holomorphic (Integrals with a holomorphic parameter)
Let $U$ be open, let $[\alpha, \beta]$ be a compact interval, and let $\varphi \colon [\alpha, \beta] \times U \to \mathbb{C}$ be continuous, with $z \mapsto \varphi(t, z)$ holomorphic on $U$ for each $t$. Then
$$ F(z) = \int_\alpha^\beta \varphi(t, z) \, dt $$
is holomorphic on $U$.
:::

::: proof
On a closed disc $\bar D \subseteq U$, the function $\varphi$ is uniformly continuous on the compact set $[\alpha, \beta] \times \bar D$ (@thm:mcont-heine-cantor), so $F$ is continuous on $\bar D$, and so on $U$. Let $T \subseteq U$ be a closed triangle. Each side of $\partial T$ is a segment $z(s)$, $0 \le s \le 1$, and on the square $[\alpha, \beta] \times [0, 1]$ the function $\varphi(t, z(s)) z'(s)$ is continuous. By Fubini's theorem (@thm:fubini-box), applied to its real and imaginary parts, the order of the integrals can be changed:
$$ \oint_{\partial T} F(z) \, dz = \int_\alpha^\beta \oint_{\partial T} \varphi(t, z) \, dz \, dt = 0 , $$
by @thm:cint-goursat for each $t$. So $F$ is holomorphic by @thm:cif-morera.
:::

::: lean prop:cif-integral-holomorphic
:::

For example, $F(z) = \int_0^1 e^{tz} \, dt$ is entire. For $z \neq 0$ it equals $(e^z - 1)/z$, so this quotient extends to an entire function with the value $1$ at $0$.

::: check chk:cif-morera
1. Does $f_n(z) = z^n$ converge locally uniformly on $\mathbb{D}$? On $\bar{\mathbb{D}}$? What is the limit on $\mathbb{D}$?
2. Show that $\sum_{n \ge 1} z^n / n^2$ is holomorphic on $\mathbb{D}$, and write its derivative as a series.
3. Let $f(x) = \sum_{n \ge 1} 2^{-n} \cos(4^n x)$ on $\mathbb{R}$. Why does @thm:cif-weierstrass not show that $f$ is differentiable?
:::
