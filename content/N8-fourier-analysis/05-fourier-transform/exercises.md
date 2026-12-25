---
title: Exercises
---

::: exercise exr:ftr-exp-scaled {level=1}
Let $a > 0$. Compute the transform of $e^{-a|x|}$ on $\mathbb{R}$ directly, and again from part 2 of @ex:ftr-four with part 3 of @prop:ftr-rules. Check that its value at $\xi = 0$ is $\int e^{-a|x|} \, dx$.
:::

::: exercise exr:ftr-gaussian-scaled {level=1}
Let $a > 0$. Use @thm:ftr-gaussian to find the transform of $e^{-\pi a x^2}$ and of $e^{-x^2/2}$ on $\mathbb{R}$. For which $a$ is $e^{-\pi a x^2}$ its own transform?
:::

::: exercise exr:ftr-interval {level=1}
Let $a < b$. Compute the transform of $\mathbf{1}_{[a, b]}$ directly. Then obtain it from the box $\chi$ with parts 1 and 3 of @prop:ftr-rules. Check that it is bounded by $b - a$ and tends to $0$, as @thm:ftr-riemann-lebesgue says.
:::

::: exercise exr:ftr-modulated {level=1}
Let $a > 0$. Find the transform of $e^{-\pi x^2} \cos 2\pi a x$ with part 2 of @prop:ftr-rules. Sketch it for $a = 2$, and say where its mass lies.
:::

::: exercise exr:ftr-triangle {level=2}
1. Compute $\hat \Lambda$ for $\Lambda(x) = \max(1 - |x|, 0)$ by integrating directly, and compare with Section 5.7.
2. Show that $\Lambda * \Lambda$ has the transform $\big( \frac{\sin \pi \xi}{\pi \xi} \big)^4$, and deduce $\int_{-\infty}^{\infty} \big( \frac{\sin \pi \xi}{\pi \xi} \big)^4 d\xi = \int \Lambda^2 = \frac23$.
:::

::: exercise exr:ftr-derivative-gaussian {level=2}
Let $g(x) = e^{-\pi x^2}$.

1. Show with part 2 of @prop:ftr-derivative that $x g$ has the transform $-i \xi \, e^{-\pi \xi^2}$.
2. Show that $x^2 g$ has the transform $\big( \frac{1}{2\pi} - \xi^2 \big) e^{-\pi \xi^2}$.
3. Deduce that $h(x) = \big( x^2 - \frac{1}{4\pi} \big) g(x)$ satisfies $\hat h = -h$, and that $x g$ satisfies $\widehat{xg} = -i \, x g$ as functions.
:::

::: exercise exr:ftr-slow-decay {level=2}
Let $0 < a \le 1$ and $f_a(x) = x^{a-1} e^{-x}$ for $x > 0$, with $f_a(x) = 0$ for $x \le 0$.

1. Show that $f_a \in L^1(\mathbb{R})$ and $\hat f_a(\xi) = \Gamma(a) (1 + 2\pi i \xi)^{-a}$, with the principal power. Prove the identity first for the real variable $s > 0$ in $\int_0^\infty x^{a-1} e^{-sx} \, dx = \Gamma(a) s^{-a}$, and extend it to $\operatorname{Re} s > 0$ by the identity theorem.
2. Deduce that $|\hat f_a(\xi)|$ is of order $|\xi|^{-a}$, so $\hat f_a \notin L^1$. Given $p > 0$, find an integrable $f$ whose transform is not $O(|\xi|^{-p})$.
:::

::: exercise exr:ftr-radial-plane {level=2}
Let $f(x) = g(|x|)$ be radial and integrable on $\mathbb{R}^2$, and let $J_0(z) = \frac{1}{2\pi} \int_0^{2\pi} e^{-iz\cos\theta} \, d\theta$.

1. Show with polar coordinates that $\hat f(\xi) = 2\pi \int_0^\infty g(r) J_0(2\pi |\xi| r) \, r \, dr$.
2. Apply part 1 to $e^{-\pi |x|^2}$ and to $e^{-|x|}$, and write down the two integrals of $J_0$ that @thm:ftr-gaussian and @eq:ftr-exp-rn evaluate.
:::

::: exercise exr:ftr-multiplication-check {level=2}
Apply @thm:ftr-multiplication to $f(x) = e^{-|x|}$ and the box $g = \chi$ to show that
$$ \int_{-\infty}^{\infty} e^{-|x|} \, \frac{\sin \pi x}{\pi x} \, dx = \frac{2}{\pi} \arctan \pi . $$
:::

::: exercise exr:ftr-heat {level=2}
Let $f \in \mathcal{S}(\mathbb{R})$. Suppose that $u(t, x)$ solves $\partial_t u = \partial_x^2 u$ for $t > 0$, with $u(t, \cdot) \in \mathcal{S}(\mathbb{R})$, derivatives under the integral allowed, and $u(t, \cdot) \to f$ in $L^1$ as $t \to 0$.

1. Show that $\hat u(t, \xi) = e^{-4\pi^2 t \xi^2} \hat f(\xi)$.
2. Deduce $u(t, \cdot) = K_t * f$ with $K_t(x) = \frac{1}{\sqrt{4\pi t}} e^{-x^2/(4t)}$, and relate $K_t$ to the kernel $G_\delta$ of @eq:ftr-gauss-kernel.
:::

::: exercise exr:ftr-lean {level=2 lean=true}
In Mathlib, `𝓕 f` is the transform of `f : ℝ → ℂ` with the kernel `𝐞 (-⟪x, ξ⟫)`, which is $e^{-2\pi i x\xi}$, and `Real.zero_at_infty_fourier` is the Riemann-Lebesgue lemma. State in Lean that `𝓕 f` tends to `0` along `cocompact ℝ`, prove it by applying the lemma, and explain why the lemma needs no hypothesis that `f` is integrable.
:::

::: exercise exr:ftr-trapezoid {level=2 compute=true}
Run `Transform` of `examples/N8/ftrans` on $e^{-|x|}$ with $A = 40$ and $M = 8000$, so $h = 0.01$, at $\xi = 0, 0.25, \dots, 2.25$. Check that the error is close to $\frac{h^2}{6} = 1.6667 \cdot 10^{-5}$ at every point. Then prove that the trapezoid sum over all of $h\mathbb{Z}$ equals $\frac{h(1 - q^2)}{1 - 2q\cos 2\pi h \xi + q^2}$ with $q = e^{-h}$, by summing two geometric series. Find its value $h \coth \frac{h}{2}$ at $\xi = 0$, and expand in $h$ to explain the error $\frac{h^2}{6}$.
:::

::: exercise exr:ftr-rl-translation {level=3}
Give a second proof of the limit in @thm:ftr-riemann-lebesgue. For $\xi \ne 0$ let $h = \frac{\xi}{2|\xi|^2}$.

1. Show that $e^{-2\pi i h \cdot \xi} = -1$, and deduce $\hat f(\xi) = -\int f(x - h) e^{-2\pi i x \cdot \xi} \, dx$.
2. Deduce $|\hat f(\xi)| \le \frac12 \lVert f - f(\cdot - h) \rVert_1$, and conclude with @prop:lsp-translation.
:::

::: exercise exr:ftr-schwartz-bounds {level=3}
Let $n = 1$ and $f \in \mathcal{S}(\mathbb{R})$.

1. Show that $\lVert f \rVert_1 \le \pi \big( \lVert f \rVert_{0,0} + \lVert f \rVert_{2,0} \big)$.
2. Use @eq:ftr-schwartz-rule to prove $\lVert \hat f \rVert_{1,1} \le \pi \big( \lVert f \rVert_{0,0} + \lVert f \rVert_{1,1} + \lVert f \rVert_{2,0} + \lVert f \rVert_{3,1} \big)$.
3. Compute both sides for $f(x) = e^{-\pi x^2}$.
:::

::: exercise exr:ftr-abel-inversion {level=3}
Prove part 2 of @thm:ftr-inversion for $n = 1$ with $e^{-2\pi t |\xi|}$ in place of the Gaussian factor. Let $P_t(x) = \frac{t}{\pi(t^2 + x^2)}$ for $t > 0$.

1. Show that $\hat P_t(\xi) = e^{-2\pi t |\xi|}$, and that the $P_t$ are good kernels as $t \to 0$.
2. Show that $\int \hat f(\xi) e^{-2\pi t|\xi|} e^{2\pi i x \xi} \, d\xi = (P_t * f)(x)$, and finish as in the proof of @thm:ftr-inversion.
:::

::: exercise exr:ftr-gaussian-ode {level=3}
Prove part 1 of @thm:ftr-gaussian without contours. Let $g(x) = e^{-\pi x^2}$.

1. Show that $g' = -2\pi x g$, and use both parts of @prop:ftr-derivative to get $\hat g\,' = -2\pi \xi \, \hat g$.
2. Deduce $\hat g(\xi) = \hat g(0) e^{-\pi \xi^2}$, and find $\hat g(0)$ from @thm:gaussian-integral.
3. Deduce part 2 of @thm:ftr-gaussian with @thm:fub-fubini and part 3 of @prop:ftr-rules.
:::

::: exercise exr:ftr-fourier-integral {level=4 source=fourier1822}
In Chapter IX of the Théorie analytique, Fourier wrote an even function $F$ on the line as
$$ \frac{\pi}{2} F(x) = \int_0^\infty \cos qx \Big( \int_0^\infty F(\alpha) \cos q\alpha \, d\alpha \Big) dq . $$
In Art. 346 he found it by replacing the outer integral by a sum with a small step in $q$, much as in @eq:ftr-riemann-sum.

1. Show that for even $F$ with $F, \hat F \in L^1$ the formula is part 2 of @thm:ftr-inversion.
2. Write the general form for $F$ neither even nor odd, as Fourier did by splitting $F$ into its even and odd parts.
3. Read Fourier's passage between sum and integral, and say which exchange of limits it uses without proof. Show that the formula holds at every point of the box $\chi$ in the improper sense of @prop:ftr-dirichlet-integral.
:::

::: exercise exr:ftr-schwartz-book {level=4 source=schwartz1950}
In Chapter VII of the second volume of his Théorie des distributions, Schwartz defines $\mathcal{S}$ by asking that $x^\alpha \partial^\beta f(x) \to 0$ as $|x| \to \infty$ for all $\alpha$ and $\beta$.

1. Show that this gives the same space as @def:ftr-schwartz, and the same convergence of sequences.
2. Show that if $f_k \to f$ in $\mathcal{S}(\mathbb{R}^n)$, then $f_k \to f$ in $L^p(\mathbb{R}^n)$ for $1 \le p \le \infty$. With @prop:ftr-schwartz-dense, $\mathcal{S}(\mathbb{R}^n)$ is a dense subspace of $L^p$ for $p < \infty$, with a finer convergence.
3. Schwartz proves that the transform maps $\mathcal{S}$ onto itself before he transforms distributions. Explain why the transform of a tempered distribution, $\hat T(\varphi) = T(\hat\varphi)$, needs both @thm:ftr-schwartz-invariant and @thm:ftr-multiplication.
:::

## Talk about it

- The transform of a function on the line was reached here as the limit of Fourier coefficients for longer and longer periods. Explain to a classmate why the sum over $n$ becomes an integral over $\xi$, and what plays the role of $\frac{1}{L}$.
- A narrow function has a wide transform, and a smooth function has a fast-decaying transform. Use @fig:ftr-dilation and @fig:ftr-smoothness to explain both trades in words, without formulas.
- The convolution theorem turns a hard operation into a product. Discuss why the Gaussian, which is its own transform, is the natural choice of smoothing kernel in the proof of inversion.
- The transform of the box is not integrable, yet the box is recovered at every point. Discuss what "recovered" means in @thm:ftr-inversion and in @prop:ftr-dirichlet-integral.
- Project: write a program that computes the transform of a function given by samples, with @alg:ftr-quadrature, and inverts it with @alg:ftr-inverse. Try the box, the triangle and $e^{-|x|}$, and present how the error of the round trip depends on $h$, $A$ and $R$.
