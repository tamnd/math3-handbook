---
title: Exercises
---

$0 < \gamma < 1$, if nothing else is said, and $J$ is the oscillation integral @eq:esc-oscillation.

::: exercise exr:esc-root {level=1}
Show that $[\, |x|^\gamma \,]_\gamma = 1$ on $\mathbb{R}^n$. For which pairs $x$, $y$ is the quotient in the seminorm equal to $1$?
:::

::: exercise exr:esc-log {level=1}
Let $u(x) = x \log |x|$ on $[-1, 1]$ with $u(0) = 0$. Show that $u$ is in $C^{0,\gamma}$ for every $\gamma < 1$ and not in $C^{0,1}$. Use that $u'$ is in $L^p$ for each $p < \infty$.
:::

::: exercise exr:esc-composition {level=1}
Let $u \in C^{0,\gamma}(\bar U)$ and $f \in C^{0,\beta}(\mathbb{R})$ with $0 < \beta \le 1$. Show that $f(u)$ is Hölder continuous with the exponent $\beta\gamma$, and bound its seminorm. Give an example in which no larger exponent is possible.
:::

::: exercise exr:esc-not-dense {level=1}
Let $u = |x|^\gamma$ on $[-1, 1]$, and let $v \in C^1[-1, 1]$. Show $[u - v]_\gamma \ge 1$. What does this say about smooth functions in $C^{0,\gamma}$?
:::

::: exercise exr:esc-product-laplacian {level=2}
Let $H$ be a harmonic polynomial on $\mathbb{R}^n$ that is homogeneous of degree $m$, and let $g$ be of class $C^2$ on $(0, \infty)$. Show
$$ \Delta \big( H(x) \, g(r) \big) = H(x) \Big( g''(r) + \frac{n - 1 + 2m}{r} \, g'(r) \Big) , \qquad r = |x| . $$
Deduce @eq:esc-product-laplacian. Then find for each $n \ge 2$ a function that depends on all $n$ variables, has a continuous Laplacian, and has an unbounded second derivative.
:::

::: exercise exr:esc-no-solution {level=2}
Let $f$ be the continuous function of @prop:esc-counterexample. Show that for no $\rho > 0$ there is a function $v$ of class $C^2$ on $B_\rho$ with $-\Delta v = f$.
:::

::: exercise exr:esc-interpolation-line {level=2}
Let $I$ be an interval of length at least $\delta > 0$, and let $u \in C^{2,\gamma}(\bar I)$. Write $M_k = \sup_I |u^{(k)}|$.

1. Show $M_1 \le \frac2\delta M_0 + \delta M_2$ and $M_2 \le \frac2\delta M_1 + \delta^\gamma [u'']_\gamma$.
2. Conclude $M_2 \le \frac{32}{\delta^2} M_0 + 2 \delta^\gamma [u'']_\gamma$.
:::

::: exercise exr:esc-liouville {level=2}
Let $A$ be a constant symmetric positive definite matrix, and let $u \in C^2(\mathbb{R}^n)$ satisfy $\sum_{i,j} a_{ij} \, \partial_{ij} u = 0$ and $|u(x)| \le K (1 + |x|)^{2 + \beta}$ with $0 < \beta < 1$. Show that $u$ is a polynomial of degree at most $2$. First explain why @eq:esc-interior-scaled holds here for all $R > 0$.
:::

::: exercise exr:esc-harmonic-decay {level=2}
Let $n \ge 2$, and let $v$ be harmonic in $B_R$ and in $L^2(B_R)$. Prove @eq:esc-decay with $C = 1$ in both inequalities.

1. Show that $v^2$ is subharmonic, and deduce that $r^{-n} \int_{B_r} v^2 \, dx$ is increasing in $r$.
2. Let $w = v - v(0)$, and let $s(r)$ be the integral of $w(r\theta)^2$ over the unit sphere. Show $s'(r) = 2 r^{1-n} \int_{B_r} |\nabla v|^2 \, dx$, and that $\frac{s(r)}{r^2}$ is increasing.
3. Show that $r^{-n-2} J(v, B_r)$ is increasing. For which $v$ is it constant?
:::

::: exercise exr:esc-uniqueness-needed {level=2}
Let $U$ and $L$ be as in @thm:esc-global, without a condition on the sign of $c$.

1. Let $u_1 \in C^{2,\gamma}(\bar U)$, $u_1 \ne 0$, with $L u_1 = 0$ in $U$ and $u_1 = 0$ on $\partial U$. Show that @eq:esc-global without the term $\sup_U |u|$ is false for every $C$.
2. Suppose that $u = 0$ is the only function in $C^{2,\gamma}(\bar U)$ with $Lu = 0$ and boundary value $0$. Show that the term can be left out, with a constant that depends on $L$.
:::

::: exercise exr:esc-dini {level=3}
Let $f$ be continuous on $B_1$ with $|f(x) - f(y)| \le \omega(|x - y|)$, where $\omega$ is increasing on $(0, 2)$ and $\int_0^1 \frac{\omega(r)}{r} \, dr < \infty$. Let $u \in H^1(B_1)$ be a weak solution of $-\Delta u = f$. Show that $u$ is of class $C^2$ on $B_1$.

1. Show $J(D^2 u, B_r) \le C \big( \frac rR \big)^{n+2} J(D^2 u, B_R) + C R^n \omega(R)^2$ for balls with the same center $x_0$ in $B_1$.
2. Let $h_k$ be the root of $J(D^2 u, B_{\theta^k R}) / |B_{\theta^k R}|$. Choose $\theta$ with $h_{k+1} \le \frac12 h_k + C \omega(\theta^k R)$, and show that $\sum_k h_k$ converges.
3. Show that the means of $D^2 u$ over the balls $B_{\theta^k R}(x_0)$ converge uniformly for $x_0$ in a compact set.
:::

::: exercise exr:esc-fredholm {level=3}
Prove @cor:esc-fredholm. Let $\sigma \ge 0$ be a constant with $c + \sigma \ge 0$, and let $S$ be the solution operator of $L + \sigma$ with zero boundary values. Show that $S$ is a compact operator on $Y = C^{0,\gamma}(\bar U)$, write the problem as $u - \sigma S u = S f$, and use @thm:fred-alternative.
:::

::: exercise exr:esc-strong {level=3}
Let $a_{ij} = a_{ji}$ and $f$ be in $C^{0,\gamma}(\bar B_1)$ with $A \xi \cdot \xi \ge a_0 |\xi|^2$. Let $u \in H^2(B_1)$ satisfy $-\sum_{i,j} a_{ij} \, \partial_{ij} u = f$ almost everywhere. Show that $u \in C^{2,\gamma}(\bar B_{1/2})$ after a change on a null set. Follow the three steps in the proof of @thm:esc-divergence with $D^2 u$ in place of $\nabla u$.
:::

::: exercise exr:esc-neumann {level=3}
Let $v \in H^1(B_R^+)$ satisfy $\int_{B_R^+} \nabla v \cdot \nabla \varphi \, dx = 0$ for all $\varphi \in H^1(B_R^+)$ that vanish near the round part of the boundary. This is the weak form of $\Delta v = 0$ with $\partial_n v = 0$ on the flat side.

1. Show that the even extension $v(x', -x_n) = v(x', x_n)$ is harmonic in $B_R$.
2. Let $J'(\nabla v, E) = \sum_{i<n} J(\partial_i v, E) + \int_E |\partial_n v|^2 \, dx$. Prove $J'(\nabla v, B_r^+) \le C \big( \frac rR \big)^{n+2} J'(\nabla v, B_R^+)$.
3. Let $f \in C^{0,\gamma}(\bar B_1^+)$, and let $u \in C^2(\bar B_1^+)$ satisfy $-\Delta u = f$ and $\partial_n u = 0$ on the flat side. What must be changed in the proof of @lem:esc-half-ball to get the same estimate?
:::

::: exercise exr:esc-potential {level=4 source=schauder1934}
Schauder worked with potentials, not with integrals over balls. This is the central estimate. Let $n \ge 2$, $f \in C_c^\infty(\mathbb{R}^n)$ and $u = \Phi * f$ with the fundamental solution $\Phi$ of $-\Delta$. Let $K = \partial_{ij} \Phi$ outside $0$.

1. Show that $K$ is homogeneous of degree $-n$ and has the integral $0$ over each sphere around $0$.
2. Show $\displaystyle \partial_{ij} u(x) = \lim_{R \to \infty} \int_{B_R(x)} K(x - y) \big( f(y) - f(x) \big) \, dy - \frac{\delta_{ij}}{n} f(x)$.
3. Prove $[D^2 u]_\gamma \le C [f]_\gamma$, where $C$ depends only on $n$ and $\gamma$. For two points at the distance $\rho$ split the integral at the radius $2\rho$. Where do $\gamma > 0$ and $\gamma < 1$ enter?
:::

::: exercise exr:esc-kellogg {level=4 source=kellogg1931}
Kellogg studied the derivatives of harmonic functions at the boundary. Here is his question for the unit disc. Let $g$ be a function on the unit circle with $[g]_\gamma < \infty$ in the angle, and let $u$ be the harmonic function in the disc with the boundary values $g$. Let $F$ be holomorphic in the disc with the real part $u$, and let $d = 1 - |z|$.

1. Show $|F'(z)| = |\nabla u(z)| \le C [g]_\gamma \, d^{\gamma - 1}$ with Poisson's formula.
2. Deduce $|F(z) - F(z')| \le C [g]_\gamma |z - z'|^\gamma$ in the disc.
3. Let $g$ be of class $C^2$ with $[g'']_\gamma < \infty$. Show that $D^2 u$ is Hölder continuous with the exponent $\gamma$ up to the circle.
:::

::: exercise exr:esc-gradient-exponent {level=2 compute=true}
In the unit disc let $A = (1 + r^{1/2}) I$. The equation $\operatorname{div}(A \nabla u) = 0$ has a solution $u = g(r) \cos \theta$ with $g(r) = r \sum_{j \ge 0} \alpha_j r^{j/2}$ and $\alpha_0 = 1$.

1. Find a recursion for $\alpha_j$. What does $\alpha_1$ say about the exponent of $\nabla u$ at $0$?
2. Compute the exponent of $\partial_1 u$ with `Exponent` for $k = 2, 4, \dots, 12$. How far can you trust the value for $k = 4$?
:::

::: exercise exr:esc-lean-scales {level=2 lean=true}
Prove in Lean the recursion in @lem:esc-iteration. Let $0 \le \theta < \sigma$ and $B \ge 0$, and let $y_{k+1} \le \theta y_k + B \sigma^k$ for all $k$, with $y_0 \ge 0$. Then $y_k \le \big( y_0 + \frac{B}{\sigma - \theta} \big) \sigma^k$ for all $k$.
:::

## Talk about it

- Continuity is a natural condition and Hölder continuity looks artificial. Why does the equation prefer the second one?
- The a priori estimate is proved for functions that perhaps do not exist. Where else in mathematics does one first list the properties of an object and then find it?
- Freezing a coefficient is a model on a small scale. Which models in physics or economics are frozen in this sense, and when do they fail?
- Project: record a sound or a temperature curve, and measure its Hölder exponent on several time scales with the mean square distance to the mean. Is there one exponent?
