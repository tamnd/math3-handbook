---
title: The Riesz transforms
---

The simplest odd functions on the sphere are the coordinates $\theta_j$. They give one operator for each direction.

::: definition def:hcz-riesz-transform (Riesz transforms) {lean="none: Mathlib has no singular integrals"}
Let $c_n = \Gamma(\frac{n+1}{2}) \, \pi^{-(n+1)/2}$. For $j = 1, \dots, n$ the **Riesz transform** $R_j$ is
$$ R_j f(x) = \lim_{\varepsilon \to 0} \, c_n \int_{|y| > \varepsilon} \frac{y_j}{|y|^{n+1}} \, f(x - y) \, dy , $$ {#eq:hcz-riesz-transform}
with the limit in $L^p$ for $f \in L^p(\mathbb{R}^n)$, $1 < p < \infty$, and in measure for $f \in L^1(\mathbb{R}^n)$.
:::

The kernel is $K(x) = \Omega(x / |x|) |x|^{-n}$ with $\Omega(\theta) = c_n \theta_j$, so the limits exist by @thm:hcz-main. For $n = 1$, $2$, $3$ the constants are $c_1 = \frac1\pi = 0.3183$, $c_2 = \frac{1}{2\pi} = 0.1592$ and $c_3 = \frac{1}{\pi^2} = 0.1013$. For $n = 1$ the operator $R_1$ is the Hilbert transform.

::: proposition prop:hcz-riesz-symbol (The symbols of the Riesz transforms) {lean="none: new; Mathlib has the multipliers of tempered distributions, but no Riesz transforms"}
On $L^2(\mathbb{R}^n)$ the operator $R_j$ has the multiplier $-i \xi_j / |\xi|$. For $1 < p < \infty$ and $f \in L^p(\mathbb{R}^n)$
$$ \sum_{j=1}^n R_j^2 f = -f . $$ {#eq:hcz-riesz-squares}
:::

::: proof
By @prop:hcz-symbol the multiplier is $-\frac{i\pi}{2} c_n V_j(\omega)$ with the vector $V(\omega) = \int \theta \operatorname{sgn}(\omega \cdot \theta) \, d\sigma$. Each orthogonal map that fixes $\omega$ also fixes $V(\omega)$, by the invariance of $\sigma$. So $V(\omega) = a_n \omega$, where $a_n = \omega \cdot V(\omega) = \int |\omega \cdot \theta| \, d\sigma = \int |\theta_1| \, d\sigma$. To find $a_n$ we integrate $|x_1| e^{-\pi |x|^2}$ over $\mathbb{R}^n$ in two ways:
$$ \frac1\pi = 2 \int_0^\infty t e^{-\pi t^2} dt = a_n \int_0^\infty r^n e^{-\pi r^2} dr = a_n \, \frac{\Gamma(\frac{n+1}{2})}{2 \pi^{(n+1)/2}} = \frac{a_n c_n}{2} . $$ {#eq:hcz-riesz-constant}
So $a_n c_n = \frac2\pi$, and the multiplier is $-i \omega_j$. The sum of the squares of the multipliers is $-1$. This gives @eq:hcz-riesz-squares on $L^2$, and by continuity on $L^p$, where $L^2 \cap L^p$ is dense.
:::

::: corollary cor:hcz-riesz-norm (Norms that do not depend on the dimension) {lean="none: new; Mathlib has no Riesz transforms and no bound for the Hilbert transform on Lp"}
Let $1 < p < \infty$. For all $n$ and $j$, $\lVert R_j f \rVert_p \le \lVert H \rVert_p \lVert f \rVert_p$ for $f \in L^p(\mathbb{R}^n)$. For $u \in \mathcal{S}(\mathbb{R}^n)$ and all $i$ and $j$
$$ \partial_i \partial_j u = -R_i R_j \Delta u , \qquad \lVert \partial_i \partial_j u \rVert_p \le \lVert H \rVert_p^2 \, \lVert \Delta u \rVert_p . $$ {#eq:hcz-second-derivatives}
:::

::: proof
By @eq:hcz-riesz-constant $\int |c_n \theta_j| \, d\sigma = c_n a_n = \frac2\pi$, and @thm:hcz-rotations gives the factor $\frac\pi2 \cdot \frac2\pi = 1$. The multiplier of $-R_i R_j$ is $\xi_i \xi_j / |\xi|^2$, so the identity is @eq:hcz-second-symbol. Now use the first bound twice.
:::

This answers @eq:hcz-question. For each $p$ with $1 < p < \infty$ all second derivatives are bounded by the Laplacian, with one constant for all dimensions. For $p = 2$ the constant is $1$, as in @eq:hcz-second-l2.

The Riesz transforms are the right analogue of $H$ in $\mathbb{R}^n$, because they turn like the coordinates. Recall that $f_\rho(x) = f(\rho x)$.

::: proposition prop:hcz-riesz-rotation (The operators that turn with the coordinates) {lean="none: new; Mathlib has no Riesz transforms"}
Let $n \ge 2$, and let $T_1, \dots, T_n$ be operators on $L^2(\mathbb{R}^n)$ with bounded multipliers. Suppose that $T_j (f_r) = (T_j f)_r$ for each number $r > 0$ and all $f$, and that for each orthogonal matrix $\rho = (\rho_{jk})$
$$ T_j (f_\rho) = \sum_{k=1}^n \rho_{kj} \, (T_k f)_\rho \qquad (j = 1, \dots, n) . $$ {#eq:hcz-covariance}
Then there is a $c \in \mathbb{C}$ with $T_j = c R_j$ for all $j$. The Riesz transforms satisfy these conditions.
:::

A bounded operator on $L^2(\mathbb{R}^n)$ has a bounded multiplier exactly if it commutes with translations, as Chapter 3 used on the line. The proof of the proposition is @exr:hcz-riesz-rotation. In terms of the multipliers, @eq:hcz-covariance says $m(\rho\xi) = \rho \, m(\xi)$ for $m = (m_1, \dots, m_n)$. So $m(\xi)$ is fixed by all $\rho$ that fix $\xi$, and it is a multiple of $\xi$. In the plane the reflections are needed: the pair $(-R_2, R_1)$ satisfies @eq:hcz-covariance for all rotations.

::: example ex:hcz-square (The Riesz transform of a square)
Let $f$ be the indicator function of $Q = [0, 1]^2$. Since $\frac{x_1 - y_1}{|x - y|^3} = \partial_{y_1} \frac{1}{|x - y|}$, we can integrate over $y_1$ first. For $x$ outside $Q$ and $x_1 \ne 0, 1$
$$ R_1 f(x) = \frac{1}{2\pi} \big( S(x_1 - 1) - S(x_1) \big) , \qquad S(a) = \operatorname{arsinh} \frac{x_2}{|a|} + \operatorname{arsinh} \frac{1 - x_2}{|a|} . $$ {#eq:hcz-square}
The same formula holds inside $Q$: on the circle $|x - y| = \varepsilon$ that we cut out, $\frac{1}{|x - y|}$ is constant, so the circle contributes $0$. Let $a = |x_1 - 1|$ be small and $0 < x_2 < 1$. By $\operatorname{arsinh} t = \log 2t + o(1)$ for $t \to \infty$, $R_1 f(x) = \frac1\pi \log \frac1a + O(1)$. So $R_1 f$ is unbounded at two sides of the square, though $f$ is bounded. At $(0.99, 0.5)$ the value is $1.31$, and at the center it is $0$. @fig:hcz-riesz shows it.
:::

::: figure fig:hcz-riesz {fig=n13-hcz-riesz width=0.95}
The Riesz transform $R_1 f$ of the indicator function $f$ of the unit square. Left: the values in the plane, blue for positive and red for negative. The color changes at the heights $\pm 0.05$, $\pm 0.1$, $\pm 0.2$, $\pm 0.4$ and $\pm 0.8$. The values are odd about the line $x_1 = \frac12$. Right: the values on the line $x_2 = \frac12$. At the sides $x_1 = 0$ (the vertical axis) and $x_1 = 1$ (dashed) they tend to $-\infty$ and $\infty$ like a logarithm.
:::

::: check chk:hcz-riesz
1. Show that $\langle R_j f, g \rangle = -\langle f, R_j g \rangle$ on $L^2$, and that $R_j f$ is real for real $f$.
2. Let $u \in \mathcal{S}(\mathbb{R}^n)$ and let $\Lambda u$ have the transform $2\pi |\xi| \, \hat u(\xi)$. Show that $\partial_j u = -R_j \Lambda u$ and $\Lambda u = \sum_j R_j \partial_j u$.
3. Compute $\lVert R_1 f \rVert_2^2 + \dots + \lVert R_n f \rVert_2^2$ for $f \in L^2$.
:::
