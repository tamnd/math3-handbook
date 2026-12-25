---
title: Exercises
---

::: exercise exr:hcz-block {level=1}
Find the decomposition of $f = 1_{[0, 1]}$ on the line at the height $\alpha = \frac18$.
:::

::: exercise exr:hcz-mean-zero {level=1}
Which of these kernels in the plane have mean $0$ on the unit circle: $\frac{x_1}{|x|^3}$, $\frac{x_1^2}{|x|^4}$, $\frac{x_1^2 x_2}{|x|^5}$, $\frac{x_1^4 - x_2^4}{|x|^6}$? Which multiple of $\frac{1}{|x|^2}$ repairs the others?
:::

::: exercise exr:hcz-r1r2 {level=1}
Find the symbol of $R_1 R_2$ on $\mathbb{R}^n$, and its kernel in the plane.
:::

::: exercise exr:hcz-scaling {level=1}
Let $1 < p, q < \infty$. Let $T$ be the singular integral of a kernel with $K(rx) = r^{-n} K(x)$, and suppose that $\lVert Tf \rVert_q \le C \lVert f \rVert_p$ for all $f \in C^1(\mathbb{R}^n)$ with compact support. Show that $p = q$ or $T = 0$.
:::

::: exercise exr:hcz-gradient {level=2}
Let $k \in C^1(\mathbb{R}^n \setminus \{0\})$ with $|k(x)| \le A |x|^{-n}$ and $|\nabla k(x)| \le A |x|^{-n-1}$. Show that $k(x - y)$ is a Calderón-Zygmund kernel with the constants $2^{n+1} A$ and $\delta = 1$. So it satisfies Hörmander's condition.
:::

::: exercise exr:hcz-riesz-lower {level=2}
Let $1 < p < \infty$. Show that $\lVert f \rVert_p \le C_p \sum_{j=1}^n \lVert R_j f \rVert_p$ for $f \in L^p(\mathbb{R}^n)$, with a constant that does not depend on $n$.
:::

::: exercise exr:hcz-ball {level=2}
Let $B$ be the unit ball in the plane. Show that $R_1 1_B$ is not bounded.
:::

::: exercise exr:hcz-not-l1 {level=2}
Let $f \in L^1(\mathbb{R}^n)$ with $f \ge 0$ and $\int f \, dx > 0$. Show that $R_1 f$ is not in $L^1(\mathbb{R}^n)$. Compare $R_1 f$ with $|x|^{-n}$ far from $0$ in a cone.
:::

::: exercise exr:hcz-cauchy-riemann {level=2}
Let $1 < p < \infty$. Show that $\lVert \partial_j u \rVert_p \le C_p \lVert \partial_1 u + i \partial_2 u \rVert_p$ for $u \in \mathcal{S}(\mathbb{R}^2)$ and $j = 1, 2$.
:::

::: exercise exr:hcz-l2 {level=3}
Prove @lem:hcz-l2 along the lines of Section 4.4.
:::

::: exercise exr:hcz-riesz-rotation {level=3}
Prove @prop:hcz-riesz-rotation.
:::

::: exercise exr:hcz-sequence {level=3}
1. Let $K$ satisfy @eq:hcz-size, @eq:hcz-smooth and @eq:hcz-cancel. Show that there is a sequence $\varepsilon_k \to 0$ such that $T_{\varepsilon_k} f$ converges in $L^p$ for all $f \in L^p$ and $1 < p < \infty$.
2. Let $K(x) = |x|^{-n+is}$ with $s > 0$. Show that $\varepsilon_k = e^{-2\pi k/s}$ is such a sequence. Compare its limit with the one for $\varepsilon_k' = e^{-(2\pi k + \psi)/s}$.
:::

::: exercise exr:hcz-holder {level=3}
Let $T$ be as in @cor:hcz-pointwise, with the constants $A$ and $\delta$, and let $0 < a < \delta$. Let $f$ have compact support and $|f(x) - f(y)| \le |x - y|^a$ for all $x$ and $y$. Show that, after a change on a null set, $|Tf(x) - Tf(w)| \le C |x - w|^a$, where $C$ depends only on $n$, $A$, $\delta$ and $a$.
:::

::: exercise exr:hcz-doubling {level=3}
Let $\mu \ne 0$ be a Radon measure on $\mathbb{R}^n$ with $\mu(2Q) \le A \mu(Q)$ for all cubes $Q$, where $2Q$ has the same center and twice the side. Let $f \in L^1(\mu)$ and $\alpha > 0$. Find a decomposition $f = g + \sum_k b_k$ as in parts 1 to 3 of @thm:hcz-decomposition, for the measure $\mu$. Which constant takes the place of $2^n$?
:::

::: exercise exr:hcz-dini {level=4 source=calderonzygmund1952}
Let $\Omega$ be continuous on $S^{n-1}$ with mean $0$, let $w(t)$ be the largest value of $|\Omega(\theta) - \Omega(\theta')|$ for $|\theta - \theta'| \le t$, and suppose that $\int_0^1 w(t) \frac{dt}{t} < \infty$. Calderón and Zygmund proved for these kernels bounds on $L^p$, the weak bound, and convergence almost everywhere. Prove the two bounds.
:::

::: exercise exr:hcz-llogl {level=4 source=calderonzygmund1956}
Let $n \ge 2$, and let $\Omega$ be even with mean $0$ and $\int |\Omega| \log(2 + |\Omega|) \, d\sigma < \infty$. No smoothness is given.

1. Show that the formula @eq:hcz-symbol gives a bounded $m$, and that the truncations $T_{\varepsilon,R} f$ converge in $L^2$ to the operator $T$ with the multiplier $m$.
2. The paper shows that $R_j T$ has a kernel $\Omega_j(x / |x|) |x|^{-n}$ with $\Omega_j$ odd and integrable. Use this to bound $T$ on $L^p$ for $1 < p < \infty$.
:::

::: exercise exr:hcz-compute {level=2 compute=true}
On the torus let $s = \sin^2 \pi x_1 + \sin^2 \pi x_2$. Let $f_\varepsilon$ be $(\varepsilon^2 + s)^{-2}$ minus its mean, and $h_\varepsilon = \frac{\sin 2\pi x_1 \, \sin 2\pi x_2}{\varepsilon^2 + s}$. Let $\Delta u = f_\varepsilon$ or $\Delta u = h_\varepsilon$. Compute $\lVert \partial_1 \partial_2 u \rVert_p / \lVert \Delta u \rVert_p$ for $p = 1.1$, $2$, $8$ and $\varepsilon = 0.4$, $0.2$, $0.1$. Which bound holds for $p = 2$? Compare with @ex:hcz-endpoints.
:::

::: exercise exr:hcz-lean {level=3 lean=true}
A table of rational numbers $a_j \ge 0$ is given. Write in Lean a recursive function that finds the largest dyadic blocks in a block of length $2^m$ whose mean is above $\alpha$. Prove that each mean is above $\alpha$, that it is at most $2\alpha$ if the mean over the whole block is at most $\alpha$, and that $a_j \le \alpha$ outside the blocks. Test it on @ex:hcz-one-cube.
:::

::: lean exr:hcz-lean
:::

## Talk about it

- Explain to a friend why a bad part with integral $0$ is easier for $T$ than its absolute value.
- Discuss: where does each of the three conditions on $K$ enter, and what fails without it?
- Teach the method of rotations with a drawing of lines in the plane. Why does it need an odd kernel?
- Project: change the program of Section 4.9 so that it solves $\Delta u = f$ on the torus, and draw $u$ and its second derivatives for a function $f$ with a jump.
