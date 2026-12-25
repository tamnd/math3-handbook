---
title: Exercises
---

::: exercise exr:tdis-delta-pairs {level=1}
Let $a > 0$. Find the transforms of $\frac12(\delta_a + \delta_{-a})$, $\delta_a - \delta_{-a}$ and $\delta_a'$ on $\mathbb{R}$.
:::

::: exercise exr:tdis-square {level=1}
Find the transform of $(x - 1)^2$ on $\mathbb{R}$. Check it on the test function $e^{-\pi x^2}$.
:::

::: exercise exr:tdis-sign {level=1}
Show from the definition that $|x|' = \operatorname{sgn}$ and $|x|'' = 2\delta$ in $\mathcal{S}'(\mathbb{R})$. Deduce that the transform $U$ of $|x|$ satisfies $\xi^2 U = -\frac{1}{2\pi^2}$.
:::

::: exercise exr:tdis-not-tempered {level=2}
1. Show that $e^x \cos(e^x)$ defines a tempered distribution on $\mathbb{R}$, as the derivative of a bounded function.
2. Show that $\sum_{k \ge 1} k^5 \delta_k$ is tempered, and that the distribution $\sum_{k \ge 1} e^k \delta_k$ is not.
:::

::: exercise exr:tdis-cos {level=2}
Let $a > 0$. Find the transforms of $\cos 2\pi a x$, $\cos^2 2\pi a x$ and $\operatorname{sgn}(x) \cos 2\pi a x$ on $\mathbb{R}$.
:::

::: exercise exr:tdis-pv {level=2}
Find the transform of $\operatorname{pv} \frac1x$ without the sign function. For $0 < \varepsilon < R$ write $\int_{\varepsilon \le |x| \le R} \frac{\hat \varphi(x)}{x} \, dx$ as $\int m_{\varepsilon, R}(\xi) \varphi(\xi) \, d\xi$, and use the Dirichlet integral (@prop:res-dirichlet-integral).
:::

::: exercise exr:tdis-delta-h {level=2}
For which $s$ do $\delta^{(m)}$, $m \ge 0$, and $\operatorname{pv} \frac1x$ lie in $H^s(\mathbb{R})$? Show that $\operatorname{sgn}$ lies in no $H^s(\mathbb{R})$.
:::

::: exercise exr:tdis-division {level=2}
1. Let $T \in \mathcal{S}'(\mathbb{R})$ with $xT = 0$. Show that $T = c \, \delta$ for a constant $c$.
2. Find all $T \in \mathcal{S}'(\mathbb{R})$ with $xT = 1$. Which of them are odd?
3. Deduce the transform of $\operatorname{sgn}$ from $\operatorname{sgn}' = 2\delta$.
:::

::: exercise exr:tdis-chirp {level=2}
For $\operatorname{Re} z > 0$ the transform of $e^{-\pi z x^2}$ is $z^{-1/2} e^{-\pi \xi^2 / z}$, with the root of positive real part. Prove this from the case $z > 0$, and let $z \to -i$ to show that the transform of $e^{i\pi x^2}$ is $e^{i\pi/4} e^{-i\pi \xi^2}$.
:::

::: exercise exr:tdis-isomorphism {level=3}
1. Let $T \in \mathcal{S}'(\mathbb{R}^n)$. Find functions $f_j \in C_c^\infty(\mathbb{R}^n)$ with $f_j \to T$ in $\mathcal{S}'(\mathbb{R}^n)$.
2. Show that $T \mapsto \hat T$ is the only weak-star continuous map of $\mathcal{S}'(\mathbb{R}^n)$ into itself that is given by the integral on $C_c^\infty(\mathbb{R}^n)$.
:::

::: exercise exr:tdis-l2-restriction {level=3}
Give a second proof of @thm:tdis-l2-restriction, which uses @thm:plch-schwartz but not @thm:plch-plancherel. First show that $T \in \mathcal{S}'(\mathbb{R}^n)$ is a function $f \in L^2(\mathbb{R}^n)$ if and only if $|T(\varphi)| \le C \lVert \varphi \rVert_2$ for all $\varphi \in \mathcal{S}(\mathbb{R}^n)$, and that the least $C$ is $\lVert f \rVert_2$.
:::

::: exercise exr:tdis-comb {level=3}
Prove that $\hat \delta_{\mathbb{Z}} = \delta_{\mathbb{Z}}$ without the Poisson summation formula.

1. Let $T \in \mathcal{S}'(\mathbb{R})$ with $T(\cdot - 1) = T$ and $e^{2\pi i x} T = T$. Show that $T = c \, \delta_{\mathbb{Z}}$.
2. Show that $\hat \delta_{\mathbb{Z}}$ has both properties, and find $c$ with a Gaussian.
:::

::: exercise exr:tdis-sobolev-embedding {level=3}
1. Let $0 < \sigma < 1$ and $s = \frac n2 + \sigma$. Show that $|f(x) - f(y)| \le C |x - y|^\sigma \lVert f \rVert_{H^s}$ for $f \in H^s(\mathbb{R}^n)$.
2. Let $\hat T(\xi) = \frac{(1 + |\xi|^2)^{-n/2}}{\log(2 + |\xi|^2)}$. Show that $T \in H^{n/2}(\mathbb{R}^n)$, and that $T$ is not a bounded function.
:::

::: exercise exr:tdis-liouville {level=3}
Let $T \in \mathcal{S}'(\mathbb{R}^n)$ with $\Delta T = 0$. Show that $T$ is a polynomial. Deduce that a bounded harmonic function on $\mathbb{R}^n$ is constant.
:::

::: exercise exr:tdis-schwartz-structure {level=4 source=schwartz1950}
Prove @thm:tdis-structure on $\mathbb{R}$. Let $|T(\varphi)| \le C q_N(\varphi)$.

1. Show that $|T(\varphi)| \le C' \sum_{j \le N + 1} \int (1 + |x|)^N |\varphi^{(j)}(x)| \, dx$.
2. Deduce that $T = \sum_{j \le N + 1} g_j^{(j)}$ with measurable $g_j$ and $|g_j(x)| \le C''(1 + |x|)^N$.
3. Write $T$ as one derivative of a continuous function of polynomial growth.
:::

::: exercise exr:tdis-bochner {level=4 source=bochner1932}
Bochner gave transforms to functions of polynomial growth before there were distributions. Let $\int_{\mathbb{R}} \frac{|f(x)|}{1 + x^2} \, dx < \infty$ and
$$ E(\xi) = \int_{\mathbb{R}} f(x) \, \frac{e^{-2\pi i x \xi} - \ell(x, \xi)}{(-2\pi i x)^2} \, dx , \qquad \ell(x, \xi) = \begin{cases} 1 - 2\pi i x \xi , & |x| \le 1 , \\ 0 , & |x| > 1 . \end{cases} $$
Show that $E$ is continuous with $|E(\xi)| \le C(1 + \xi^2)$, and that $\hat f = E''$ in $\mathcal{S}'(\mathbb{R})$. Find $E$ for $f = 1$ up to a polynomial of degree $1$.
:::

::: exercise exr:tdis-delta-compute {level=2 compute=true}
Let $b(x) = e^{1 - 1/(1 - x^2)}$ for $|x| < 1$ and $b(x) = 0$ elsewhere. Compute the pairing of $\sum_{|k| \le N} e^{2\pi i k x}$ with $b$ for $N = 4, 8, 16, 32$. What is the limit, and why is the error smaller than any power of $\frac1N$ for large $N$?
:::

::: exercise exr:tdis-lean {level=2 lean=true}
State in Lean that the transform of the delta at $0$ on $\mathbb{R}$ is Lebesgue measure, as a tempered distribution. Prove it from Mathlib.
:::

## Talk about it

- Explain to a friend why the class of functionals gets smaller when the class of test functions gets larger. Use $e^x$ and the Gaussian.
- Discuss with your group: a pure wave has one frequency, and a delta has all frequencies in equal amounts. Which tempered distributions lie between the two?
- Teach the main idea in your own words: how can we transform an object by changing only the function that we test it with?
- Project: plot the partial sums $\sum_{|k| \le N} e^{2\pi i k x}$ and their averages over $N$, the Fejér kernels of Chapter 2. Show both, and explain which convergence each picture shows.
