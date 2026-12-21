---
title: Exercises
---

::: exercise exr:plch-exp-norms {level=1}
Let $a > 0$ and $f(x) = e^{-a|x|}$ on $\mathbb{R}$. Show that $\lVert f \rVert_2^2 = \frac1a$ and $\hat f(\xi) = \frac{2a}{a^2 + 4\pi^2 \xi^2}$. Deduce that $\int_{-\infty}^{\infty} \frac{d\xi}{(a^2 + 4\pi^2 \xi^2)^2} = \frac{1}{4a^3}$.
:::

::: exercise exr:plch-sinc-square {level=1}
Let $a > 0$. Find the transform of $\mathbf{1}_{[-a, a]}$, and deduce that $\int_{-\infty}^{\infty} \big( \frac{\sin 2\pi a \xi}{\pi \xi} \big)^2 \, d\xi = 2a$.
:::

::: exercise exr:plch-h2 {level=1}
Show that $h_2(x) = (8\pi x^2 - 2) e^{-\pi x^2}$, and use the derivative rules of Chapter 5 to check that $\mathcal{F} h_2 = -h_2$.
:::

::: exercise exr:plch-double {level=2}
Show that $\mathcal{F}(\mathcal{F} f)(x) = f(-x)$ for almost every $x$, for every $f \in L^2(\mathbb{R}^n)$. Do not use Hermite functions. Start from the inversion theorem on $\mathcal{S}(\mathbb{R}^n)$ and use the density of $\mathcal{S}(\mathbb{R}^n)$.
:::

::: exercise exr:plch-oscillator {level=2}
Show that $-h_n'' + 4\pi^2 x^2 h_n = 2\pi (2n + 1) h_n$. Let $C$ be the operator of Section 6.4 and $D g = x g + \frac{1}{2\pi} g'$. Check that $D h_n = \frac{2n}{\sqrt{2\pi}} h_{n-1}$, and compute $C D + D C$ in two ways.
:::

::: exercise exr:plch-sinc-cube {level=2}
Let $B = \pi \mathbf{1}_{[-1/(2\pi), 1/(2\pi)]}$. Show that $\hat B(x) = \frac{\sin x}{x}$, compute $B * B$, and use Plancherel's theorem to show that $\int_{-\infty}^{\infty} \big( \frac{\sin x}{x} \big)^3 \, dx = \frac{3\pi}{4}$.
:::

::: exercise exr:plch-hilbert-cos {level=2}
Let $H_\varepsilon$ be as in @prop:plch-principal-value. Show that $H_\varepsilon \cos(x) \to \sin x$ for every $x$ as $\varepsilon \to 0$, although $\cos \notin L^2(\mathbb{R})$. Compare with the conjugate function on the circle.
:::

::: exercise exr:plch-hilbert-interval {level=2}
Let $a < b$. Show that $H \mathbf{1}_{[a, b]}(x) = \frac{1}{\pi} \ln \big| \frac{x - a}{x - b} \big|$ for $x \ne a, b$, and that $\int_{-\infty}^{\infty} \frac{1}{\pi^2} \ln^2 \big| \frac{x - a}{x - b} \big| \, dx = b - a$.
:::

::: exercise exr:plch-chirp {level=2}
Prove @eq:plch-chirp, and find $c_p$. Show that $c_4 = 1.0676$, and that $\lVert \hat f_t \rVert_{4/3} / \lVert f_t \rVert_4 \to \infty$ like $t^{1/4}$.
:::

::: exercise exr:plch-schwartz-second {level=3}
Give a second proof of @thm:plch-schwartz. For $f \in \mathcal{S}(\mathbb{R}^n)$, show that the autocorrelation $A_f$ of @eq:plch-autocorrelation lies in $\mathcal{S}(\mathbb{R}^n)$ and that $\hat A_f = |\hat f|^2$. Then evaluate the inversion formula for $A_f$ at $0$.
:::

::: exercise exr:plch-gauss-proof {level=3}
Prove part 2 of @thm:plch-plancherel without @thm:plch-schwartz. Let $f \in L^1(\mathbb{R}^n) \cap L^2(\mathbb{R}^n)$ and $g = A_f$.

1. Show that $g$ is continuous and integrable, and that $\hat g = |\hat f|^2$.
2. With the Gaussian $G_\delta(\xi) = e^{-\pi \delta |\xi|^2}$, show that $\int |\hat f|^2 G_\delta = \int g(x) \, \delta^{-n/2} e^{-\pi |x|^2 / \delta} \, dx$.
3. Let $\delta \to 0$ and conclude that $\lVert \hat f \rVert_2 = \lVert f \rVert_2$.
:::

::: exercise exr:plch-generating {level=3}
Prove @prop:plch-hermite-transform with the generating function $\sum_{n \ge 0} H_n(y) \frac{t^n}{n!} = e^{2yt - t^2}$. Show this identity from @eq:plch-rodrigues and Taylor's formula. Deduce a closed form for $\sum_n h_n(x) \frac{t^n}{n!}$, take the transform, and compare the coefficients of $t^n$.
:::

::: exercise exr:plch-conjugate {level=3}
For $f \in L^2(\mathbb{T})$, let $\tilde f \in L^2(\mathbb{T})$ have the coefficients $-i \operatorname{sgn}(n) \hat f(n)$.

1. Show that $\lVert \tilde f \rVert_2^2 = \lVert f \rVert_2^2 - |\hat f(0)|^2$ and $\tilde{\tilde f} = -f + \hat f(0)$.
2. Show that $\tilde f$ is real when $f$ is real, and that $f + i \tilde f$ has no negative frequencies.
3. Find $\tilde f$ for $f(\theta) = \frac{1 - r^2}{1 - 2r \cos \theta + r^2}$, $0 \le r < 1$.
:::

::: exercise exr:plch-uncertainty {level=3}
Let $f \in \mathcal{S}(\mathbb{R})$. Prove that $\lVert f \rVert_2^2 \le 4\pi \lVert x f \rVert_2 \, \lVert \xi \hat f \rVert_2$. Integrate $|f|^2 = \frac{d}{dx}(x) |f|^2$ by parts, use the Cauchy-Schwarz inequality and Plancherel's theorem for $f'$. Show that the Gaussian $e^{-\pi x^2}$ gives equality.
:::

::: exercise exr:plch-plancherel-1910 {level=4 source=plancherel1910}
Plancherel defined the transform of $f \in L^2(\mathbb{R})$ through the derivative of an integral. Show that for almost every $\xi$,
$$ \mathcal{F} f(\xi) = \frac{d}{d\xi} \int_{-\infty}^{\infty} f(x) \, \frac{e^{-2\pi i x \xi} - 1}{-2\pi i x} \, dx . $$
Write the kernel as the transform of $\mathbf{1}_{[0, \xi]}$, apply the multiplication formula in $L^2$, and use the Lebesgue differentiation theorem.
:::

::: exercise exr:plch-wiener {level=4 source=wiener1933}
Wiener built the transform on $L^2(\mathbb{R})$ from the Hermite functions. Let $e_n = h_n / \lVert h_n \rVert_2$, and define $W f = \sum_n (-i)^n \langle e_n, f \rangle e_n$.

1. Use @thm:plch-hermite-basis and @thm:hilb-parseval to show that $W$ is unitary and $W^4 = I$.
2. Let $a$ be real and $g(x) = e^{-\pi (x - a)^2}$. Expand $g$ by the generating function of @exr:plch-generating, and show that $W g = \hat g$.
3. Let $f \in L^1(\mathbb{R}) \cap L^2(\mathbb{R})$. Show that $f$ is a limit in $L^1$ and in $L^2$ of linear combinations of such Gaussians. Deduce that $W f = \hat f$, and hence part 2 of @thm:plch-plancherel for $n = 1$.
:::

::: exercise exr:plch-hermite-compute {level=2 compute=true}
Use `Hermite` of `examples/N8/plancherel` to compute $e_0, \dots, e_{19}$ on $[-10, 10]$ with the step $0.001$.

1. Compute the matrix of the inner products $\langle e_j, e_k \rangle$ by the trapezoid rule, and its largest distance from the identity.
2. Compute $\mathcal{F} e_5$ with `Transform` for $\xi \in [-3, 3]$, and compare with $-i e_5$.
3. Explain why the sums of part 1 are accurate far beyond the order $h^2$ of the trapezoid rule.
:::

::: exercise exr:plch-lean {level=2 lean=true}
In Mathlib, `MeasureTheory.Lp.norm_fourier_eq` says that the Fourier transform on $L^2$ keeps the norm. State in Lean that $\lVert \mathcal{F} f \rVert = \lVert f \rVert$ for every `f : Lp (α := ℝ) ℂ 2`, and prove it by applying the lemma. Which part of @thm:plch-plancherel is this?
:::

## Talk about it

- The integral $\int f(x) e^{-2\pi i x \xi} \, dx$ may diverge for every $\xi$ when $f \in L^2$, yet $\mathcal{F} f$ is defined. Explain to a classmate in what sense $\mathcal{F} f$ is the transform of $f$.
- The transform has the four eigenvalues $1, -i, -1, i$. Discuss what $\mathcal{F}^2$ does to a function, and why $\mathcal{F}^4 = I$ follows.
- The Hilbert transform keeps the $L^2$ norm but turns a bounded box into an unbounded function. Discuss which norms it keeps under control.
- Project: compute the transforms of the truncations of $e^{-\pi (1 - i t) x^2}$ for a few $t$, and plot $|\hat f_t|$ next to $|f_t|$.
