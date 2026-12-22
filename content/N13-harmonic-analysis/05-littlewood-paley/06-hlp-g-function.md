---
title: The Poisson kernel instead of cuts
---

The pieces depend on the choice of $\Phi$. The Poisson extension $u(x, t) = P_t * f(x)$ depends on no choice. It holds the frequencies of $f$ up to about $\frac1t$, and $t \, \partial_t u$ shows what changes at the scale $t$. So $t \, \partial_t u$ can take the part of a piece, with a continuous scale $t$ in place of $2^{-j}$.

::: definition def:hlp-g-function (Function $g(f)$ and area integral) {lean="none: Mathlib has no Poisson extension to the half-space"}
Let $f \in L^p(\mathbb{R}^n)$, $1 \le p < \infty$, and let $u$ be its Poisson extension. For $x \in \mathbb{R}^n$ let
$$ g(f)(x) = \Big( \int_0^\infty |\partial_t u(x, t)|^2 \, t \, dt \Big)^{1/2} , \qquad Af(x) = \Big( \int_0^\infty \! \int_{|y - x| < t} |\partial_t u(y, t)|^2 \, t^{1-n} \, dy \, dt \Big)^{1/2} . $$ {#eq:hlp-g-function}
:::

Both have values in $[0, \infty]$ and are defined at every $x$. The derivative $\partial_t u$ is continuous in the half-space, so by Tonelli's theorem both are Borel functions. The function $g(f)(x)$ reads $\partial_t u$ on the vertical line over $x$, and the area integral $Af(x)$ reads it in the cone over $x$ in which we took nontangential limits. The factor $t^{1-n}$ keeps the units: a slice of the cone at the height $t$ has the measure $\omega_n t^n$. @fig:hlp-g-function shows the size of $t^{1/2} |\partial_t u|$, whose square $g(f)$ integrates.

::: figure fig:hlp-g-function {fig=n13-hlp-g-function width=0.95}
Left: the Poisson extension $u(x, t)$ of $f = 1_{[-1, 1]}$. Right: $t^{1/2} |\partial_t u(x, t)|$, darker where it is larger. It is large near the two jumps of $f$, on both sides of the vertical lines over them. On the vertical line over $x$ the integral of its square is $g(f)(x)^2$.
:::

For $p = 2$ we can compute the norm. The transform of $\partial_t u(\cdot, t)$ is $-2\pi |\xi| e^{-2\pi t |\xi|} \hat f(\xi)$. Plancherel's theorem and Tonelli's theorem give
$$ \lVert g(f) \rVert_2^2 = \int |\hat f(\xi)|^2 \int_0^\infty 4 \pi^2 |\xi|^2 e^{-4\pi t |\xi|} \, t \, dt \, d\xi = \frac14 \lVert f \rVert_2^2 . $$ {#eq:hlp-g-l2}
In $\int (Af)^2 \, dx$ we integrate first over $x$. The set $|x - y| < t$ has the measure $\omega_n t^n$, so $\lVert Af \rVert_2^2 = \omega_n \lVert g(f) \rVert_2^2$.

::: theorem thm:hlp-g-function (Norms from the Poisson extension) {lean="none: new; Mathlib has no Poisson extension to the half-space"}
1. For $f \in L^2(\mathbb{R}^n)$, $\lVert g(f) \rVert_2 = \frac12 \lVert f \rVert_2$ and $\lVert Af \rVert_2 = \frac12 \sqrt{\omega_n} \, \lVert f \rVert_2$.
2. For $1 < p < \infty$ there are $c, C > 0$ that depend only on $n$ and $p$ with
$$ c \lVert f \rVert_p \le \lVert g(f) \rVert_p \le C \lVert f \rVert_p , \qquad c \lVert f \rVert_p \le \lVert Af \rVert_p \le C \lVert f \rVert_p \qquad (f \in L^p(\mathbb{R}^n)) . $$ {#eq:hlp-g-norms}
:::

Here the values are functions of $t$, or of $t$ and a point in the cone. They lie in a Hilbert space of infinite dimension. We replace the integrals by finite sums, use @lem:hlp-vector with a constant that does not depend on the number of terms, and pass to the limit.

::: proof
Part 1 is proved above.

*The kernels.* Let $k = \partial_t P_t |_{t=1}$. As $P_t(x) = t^{-n} P_1(\frac xt)$, we have $t \, \partial_t P_t = k_t$. By @eq:hmx-poisson $|k(x)| \le c (1 + |x|)^{-n-1}$ and $|\nabla k(x)| \le c (1 + |x|)^{-n-2}$. For $|z| \le 1$ let $k^z(x) = k(x + z)$. The factor $1 + |x|$ is at most $2(1 + |x + z|)$, so $k^z$ satisfies the same bounds with a larger $c$. We get $t \, \partial_t u(x + tz, t) = f * k^z_t(x)$. With $y = x + tz$ in the cone
$$ g(f)(x)^2 = \int_0^\infty |f * k^0_t(x)|^2 \, \frac{dt}{t} , \qquad Af(x)^2 = \int_0^\infty \! \int_{|z| < 1} |f * k^z_t(x)|^2 \, dz \, \frac{dt}{t} . $$ {#eq:hlp-g-kernel}

*Upper bound for $Af$.* Let $0 < a < b$. Take $N$ with $h = \frac1N \log \frac ba \le 1$, and let $t_i = a e^{ih}$ for $1 \le i \le N$. Divide $\mathbb{R}^n$ into cubes of side $\frac1N$, and let $z_1, \dots, z_L$ be the centers of those that lie in the unit ball. Then $L N^{-n} \le \omega_n$. We apply @lem:hlp-vector to the kernels
$$ K_{i,l} = (h N^{-n})^{1/2} \, k^{z_l}_{t_i} \qquad (1 \le i \le N, \ 1 \le l \le L) . $$
Let $m(s) = 2\pi s e^{-2\pi s}$, so $|\hat{k^z_t}(\xi)| = m(t|\xi|)$. For $t_{i-1} \le t \le t_i$ we have $t \le t_i \le et$. So $m(t_i |\xi|) \le 2 \pi e \, t|\xi| \, e^{-2\pi t|\xi|}$ and $t_i (t_i + |x|)^{-n-2} \le e \, t (t + |x|)^{-n-2}$. As $h = \int_{t_{i-1}}^{t_i} \frac{dt}{t}$, sums over $i$ become integrals:
$$ \sum_{i,l} |\hat K_{i,l}(\xi)|^2 \le \omega_n \int_0^\infty 4\pi^2 e^2 \, t^2 |\xi|^2 e^{-4\pi t|\xi|} \, \frac{dt}{t} = \frac{e^2 \omega_n}{4} , $$ {#eq:hlp-g-symbols}
$$ \sum_{i,l} |\nabla K_{i,l}(x)|^2 \le \omega_n \int_0^\infty \frac{c^2 e^2 \, t^2}{(t + |x|)^{2n+4}} \, \frac{dt}{t} = C |x|^{-2n-2} . $$ {#eq:hlp-g-gradients}
So the hypotheses of the lemma hold with a constant that depends only on $n$, and not on $a$, $b$ and $N$.

Fix $x$. By Hölder's inequality and dominated convergence $f * k^z_t(x)$ is continuous in $(t, z)$ for $a \le t \le b$ and $|z| \le 1$. So for $N \to \infty$ the sums $\sum_{i,l} |f * K_{i,l}(x)|^2$ converge to the part $a < t < b$ of the integral for $Af(x)^2$. Fatou's lemma gives the bound for this part. For $a \to 0$ and $b \to \infty$ the parts grow to $Af(x)^2$, and monotone convergence gives $\lVert Af \rVert_p \le C \lVert f \rVert_p$. For $g(f)$ we use only $z = 0$, without the sum over $l$.

*Lower bound.* Let $f \in L^2 \cap L^p$, let $h$ be a simple function that is $0$ outside a set of finite measure, and let $v$ be its Poisson extension. By @eq:hlp-g-l2 and polarization
$$ \int f \, \overline h \, dx = 4 \int \! \int_0^\infty \partial_t u \, \overline{\partial_t v} \, t \, dt \, dx \le 4 \int g(f) \, g(h) \, dx \le 4 C \lVert g(f) \rVert_p \lVert h \rVert_{p'} , $$ {#eq:hlp-g-duality}
where the first $\le$ is for the absolute value of the left side, and the last one is the upper bound for $p'$. So $\lVert f \rVert_p \le 4C \lVert g(f) \rVert_p$ by @lem:hip-converse. For all $f \in L^p$ the claim follows by density, as in the proof of @thm:hlp-sharp, because $g(f_1 + f_2) \le g(f_1) + g(f_2)$. The proof for $Af$ is the same with $\frac{4}{\omega_n}$ in place of $4$.
:::

The area integral measures more than $g(f)$ at each point: $g(f)(x) \le C_n Af(x)$ [@stein1970, Chapter IV]. For a harmonic $u$ that is not a Poisson extension, the area integral decides where $u$ has nontangential limits [@stein1970, Chapter VII].

::: check chk:hlp-g-function
1. Compute $\int_0^\infty 4\pi^2 s^2 e^{-4\pi s t} \, t \, dt$ for $s > 0$.
2. Find $g(f_\lambda)$ for $f_\lambda(x) = f(\lambda x)$, $\lambda > 0$.
3. The formula for $g(f)$ makes sense for bounded $f$ too. Find $g(\operatorname{sgn})(x)$ for $n = 1$ and all $x$.
:::
