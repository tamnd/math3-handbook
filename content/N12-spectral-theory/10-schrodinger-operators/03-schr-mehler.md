---
title: Mehler's formula
---

By @cor:schr-oscillator-spectrum, $e^{-t \bar H} u = \sum_n e^{-(2n+1)t} \langle \varphi_n, u \rangle \varphi_n$ for $t > 0$. Its kernel is explicit. The tool is the generating function of the $\varphi_n$: for $s \in \mathbb{C}$ let
$$ g_s(x) = \pi^{-1/4} \exp\Big( -\frac{x^2}{2} + \sqrt 2 \, s x - \frac{s^2}{2} \Big) . $$ {#eq:schr-coherent}

::: lemma lem:schr-generating (The generating function)
For every $s \in \mathbb{C}$, $g_s = \sum_{n \ge 0} \frac{s^n}{\sqrt{n!}} \varphi_n$ in $L^2(\mathbb{R})$.
:::

::: proof
$g_s \in \mathcal{S}(\mathbb{R})$, and $g_s' = (-x + \sqrt 2 s) g_s$, so $a g_s = s g_s$. By @eq:schr-phi, $\langle \varphi_n, g_s \rangle = \langle \varphi_0, a^n g_s \rangle / \sqrt{n!} = s^n \langle \varphi_0, g_s \rangle / \sqrt{n!}$. Finally $\langle \varphi_0, g_s \rangle = \pi^{-1/2} \int e^{-x^2 + \sqrt 2 s x - s^2/2} \, dx = 1$, since $\int e^{-x^2 + bx} \, dx = \sqrt\pi \, e^{b^2/4}$ for real $b$, and both sides are entire functions of $b$. Since the $\varphi_n$ form a basis, the expansion holds.
:::

::: theorem thm:schr-mehler (Mehler's formula)
For $t > 0$, $e^{-t \bar H}$ is the integral operator $(e^{-t \bar H} u)(x) = \int K_t(x, y) u(y) \, dy$ with
$$ K_t(x, y) = \frac{1}{\sqrt{2\pi \sinh 2t}} \exp\Big( -\frac{(x^2 + y^2) \cosh 2t - 2xy}{2 \sinh 2t} \Big) . $$ {#eq:schr-mehler}
:::

::: proof
Let $c = \cosh 2t$, $\sigma = \sinh 2t$ and $w = e^{-2t}$. As $c > 1$, the quadratic form in the exponent is positive definite, so $K_t \in L^2(\mathbb{R}^2)$ defines a bounded operator $T$. We show that $T$ and $e^{-t \bar H}$ agree on every $g_s$.

By @lem:schr-generating and @cor:schr-oscillator-spectrum,
$$ e^{-t \bar H} g_s = \sum_n \frac{s^n e^{-(2n+1)t}}{\sqrt{n!}} \varphi_n = e^{-t} g_{ws} . $$
On the other side, the exponent of $K_t(x, y) g_s(y)$ is $-A y^2 + B y + C$ with
$$ A = \frac{c + \sigma}{2\sigma} = \frac{e^{2t}}{2\sigma} , \qquad B = \frac{x}{\sigma} + \sqrt 2 s , \qquad C = -\frac{c x^2}{2\sigma} - \frac{s^2}{2} . $$
So $(T g_s)(x) = (2\pi\sigma)^{-1/2} \pi^{-1/4} \sqrt{\pi / A} \, e^{B^2/(4A) + C}$. Here $\sqrt{\pi/A} = \sqrt{2\pi\sigma} \, e^{-t}$, and $1/(4A) = w\sigma/2$ gives
$$ \frac{B^2}{4A} + C = \frac{w - c}{2\sigma} x^2 + \sqrt 2 \, w s x + \Big( w \sigma - \frac12 \Big) s^2 = -\frac{x^2}{2} + \sqrt 2 (ws) x - \frac{(ws)^2}{2} , $$
because $c - w = \sigma$ and $w \sigma = \frac12 (1 - w^2)$. So $T g_s = e^{-t} g_{ws} = e^{-t \bar H} g_s$.

The $g_s$ span a dense subspace: if $\langle f, g_s \rangle = 0$ for all $s$, the entire function $\sum_n s^n \langle f, \varphi_n \rangle / \sqrt{n!}$ vanishes, so $f = 0$. Hence $T = e^{-t \bar H}$.
:::

This is **Mehler's formula** [@mehler1866]. Completing the square, the exponent is $-\frac{(x - y)^2}{2 \sinh 2t} - \frac{x^2 + y^2}{2} \tanh t$, since $(\cosh 2t - 1)/\sinh 2t = \tanh t$, and $K_t > 0$.

::: example ex:schr-heat-times (Small and large times)
*Small $t$.* By the form above, $K_t(x, y)$ is $(2\pi \sinh 2t)^{-1/2} e^{-(x - y)^2/(2 \sinh 2t)}$ times $e^{-(x^2 + y^2) (\tanh t)/2}$. As $t \to 0$, $\sinh 2t = 2t (1 + O(t^2))$, so the first factor is the free heat kernel $(4\pi t)^{-1/2} e^{-(x - y)^2/(4t)}$ of $-\frac{d^2}{dx^2}$ up to a factor that tends to $1$ uniformly for $|x - y| \le 1$. The second factor tends to $1$ uniformly on bounded sets. For short times the particle does not feel the potential.

*Large $t$.* As $t \to \infty$, $\sinh 2t = \frac12 e^{2t} (1 + O(e^{-4t}))$ and $\tanh t \to 1$, so
$$ K_t(x, y) = e^{-t} \pi^{-1/2} e^{-(x^2 + y^2)/2} \big( 1 + O(e^{-2t}) \big) = e^{-t} \varphi_0(x) \varphi_0(y) + O(e^{-3t}) $$
for fixed $x, y$. At $t = 1$ the kernel is already close to this product (@fig:schr-mehler).
:::

::: figure fig:schr-mehler {fig=n12-schr-mehler width=0.95}
The kernel $K_t(x, y)$ of @eq:schr-mehler over $-3 \le x, y \le 3$. (a) At $t = 0.1$ it is a ridge along the diagonal, close to the free heat kernel. (b) At $t = 1$ it is close to $e^{-t} \varphi_0(x) \varphi_0(y)$, a round bump of height about $0.21$.
:::

::: proposition prop:schr-mehler-trace (The trace of the heat kernel)
For $t > 0$, $e^{-t \bar H}$ is trace class, and
$$ \operatorname{tr} e^{-t \bar H} = \sum_{n \ge 0} e^{-(2n+1)t} = \frac{1}{2 \sinh t} = \int K_t(x, x) \, dx . $$
:::

@exr:schr-mehler-trace proves it. As $t \to 0$ the trace is $\frac{1}{2t} + O(t)$, which reflects one eigenvalue in each interval of length $2$.

::: check chk:schr-mehler
1. Check that $K_t(x, y) = K_t(y, x)$, and that $\int K_t(x, y) \varphi_0(y) \, dy = e^{-t} \varphi_0(x)$ at $x = 0$.
2. Use @eq:schr-mehler to show $K_t(x, x) \le (2\pi \sinh 2t)^{-1/2}$.
:::
