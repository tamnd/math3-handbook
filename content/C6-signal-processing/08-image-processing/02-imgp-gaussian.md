---
title: Smoothing
---

Which weights should a smoothing filter have? We ask for two properties. The filter should be a product, so that it is fast. And it should not prefer a direction.

::: theorem thm:imgp-gaussian (Product and rotation) {lean="none: the characterization of the Gaussian by product form and rotation invariance needs a functional equation for continuous functions on the plane, which has no short proof from Mathlib"}
Let $h \colon \mathbb{R}^2 \to \mathbb{R}$ be continuous and integrable. Suppose that $h(x, y) = p(x) \, q(y)$ for two functions $p, q \colon \mathbb{R} \to \mathbb{R}$, and that $h$ does not change under rotations about $0$. Then $h = 0$, or there are $c \ne 0$ and $a > 0$ with
$$ h(x, y) = c \, e^{-a(x^2 + y^2)} . $$
:::

::: proof
Suppose that $h(0,0) = p(0) q(0) = 0$. If $p(0) = 0$, then $h(0, y) = 0$ for all $y$, and if $q(0) = 0$, then $h(x, 0) = 0$ for all $x$. In both cases $h$ is $0$ on a line through $0$. This line meets every circle about $0$, and $h$ is constant on each circle. So $h = 0$.

Now let $c = h(0,0) \ne 0$ and $g = h/c$. Since $p(x) q(y) \, p(0) q(0) = p(x) q(0) \, p(0) q(y)$, we have $g(x, y) = g(x, 0) \, g(0, y)$. Let $\psi(t) = g(\sqrt t, 0)$ for $t \ge 0$. The function $g$ depends only on the distance from $0$, so $g(x, y) = \psi(x^2 + y^2)$. The product becomes
$$ \psi(s + t) = \psi(s) \, \psi(t) \qquad (s, t \ge 0) , \qquad \psi(0) = 1 . $$ {#eq:imgp-functional}
The function $\psi$ is continuous. It is nowhere $0$: if $\psi(t) = 0$, then $\psi(\frac t2)^2 = 0$, and so $\psi(2^{-n} t) = 0$ for all $n$, against $\psi(0) = 1$ and the continuity. So $\psi(t) = \psi(\frac t2)^2 > 0$.

Thus $\ell = \log \psi$ is continuous with $\ell(s + t) = \ell(s) + \ell(t)$. This gives $\ell(nt) = n \ell(t)$ for whole $n$, then $\ell(r) = r \ell(1)$ for rational $r \ge 0$, and by continuity for all real $r \ge 0$. With $a = -\ell(1)$ we get $h(x, y) = c \, e^{-a(x^2 + y^2)}$. If $a \le 0$, then $|h| \ge |c|$ everywhere, and $h$ is not integrable. So $a > 0$.
:::

The theorem speaks of functions in the plane. On the grid the rotation has no exact meaning, and we sample the Gaussian. The **Gaussian filter** of width $s$ has the weights $e^{-k^2/(2s^2)}$ for the whole numbers $|k| \le r$, where $r$ is $3s$ rounded up to a whole number. We divide them by their sum and filter along the rows and along the columns. For $s = 1$ they are
$$ 0.0044, \quad 0.0540, \quad 0.2420, \quad 0.3991, \quad 0.2420, \quad 0.0540, \quad 0.0044 . $$

## All widths at once

In the plane let $G_s(x) = \frac{1}{2\pi s^2} e^{-|x|^2/(2s^2)}$ for $s > 0$. Its integral is $1$, and its transform is $e^{-2\pi^2 s^2 |\xi|^2}$ by @thm:ftr-gaussian. The product of two such transforms is again one, with $s^2 = s_1^2 + s_2^2$. So
$$ G_{s_1} * G_{s_2} = G_{\sqrt{s_1^2 + s_2^2}} $$ {#eq:imgp-semigroup}
by @thm:ftr-convolution and @cor:ftr-injective, first almost everywhere, and then everywhere since both sides are continuous. Smoothing with the widths $3$ and $4$ in turn is smoothing with the width $5$. The squares of the widths add, so $t = \frac12 s^2$ is a natural clock.

::: proposition prop:imgp-scale-space (Smoothing solves the heat equation) {lean="none: the heat equation for the Gaussian smoothing needs differentiation under the integral sign on the plane and the limit as t tends to 0, which Mathlib does not give as a short proof"}
Let $f \colon \mathbb{R}^2 \to \mathbb{R}$ be bounded and continuous, and let $u(x, t) = (G_s * f)(x)$ with $s = \sqrt{2t}$ for $t > 0$. Then:

1. $\frac{\partial u}{\partial t} = \Delta u$ for $t > 0$, and $u(x, t) \to f(x)$ as $t \to 0$ for every $x$;
2. the smallest upper bound of $u(\cdot, t)$ is at most that of $f$, and it does not increase with $t$.
:::

::: proof
Let $H_t = G_{\sqrt{2t}} = \frac{1}{4\pi t} e^{-|x|^2/(4t)}$. Differentiating, we get
$$ \frac{\partial H_t}{\partial t} = \Big( \frac{|x|^2}{4t^2} - \frac1t \Big) H_t = \Delta H_t . $$ {#eq:imgp-heat}
For $t$ in a compact interval of $(0, \infty)$ and $x$ in a bounded set, the derivatives of $H_t(x - y)$ of first and second order are bounded by one integrable function of $y$. Since $f$ is bounded, we may differentiate under the integral. So $u$ solves the equation. The substitution $y = x - \sqrt t \, z$ gives
$$ u(x, t) = \int_{\mathbb{R}^2} f(x - \sqrt t \, z) \, H_1(z) \, dz , $$ {#eq:imgp-mean-value}
which tends to $f(x)$ by @thm:mct-dominated.

In part 2, $u(x, t)$ is a mean of values of $f$ with positive weights of total $1$, so it is at most the smallest upper bound of $f$. For $t' > t$ the function $u(\cdot, t')$ is a smoothing of $u(\cdot, t)$ by @eq:imgp-semigroup and @thm:fub-fubini, since $f$ is bounded, and the same argument applies.
:::

The family $u(\cdot, t)$, $t \ge 0$, with $u(\cdot, 0) = f$, is the **scale space** of the image $f$. Fine detail disappears first. With part 2 for $f$ and for $-f$, smoothing makes no point brighter than the brightest one or darker than the darkest one. The proposition says nothing on smaller local maxima.

::: check chk:imgp-gaussian
1. The function $e^{-|x| - |y|}$ is a product. Which hypothesis of @thm:imgp-gaussian does it break?
2. An image was smoothed with the width $5$. Which further width gives the total width $13$?
3. What does @prop:imgp-scale-space say about $u$ if $f$ is constant?
:::
