---
title: Fourier multipliers and elliptic equations
---

Every solution so far has the same form: take the transform, multiply by a fixed function of $\xi$, and go back. We now give this operation a name.

::: definition def:fpde-multiplier (Fourier multiplier)
Let $m$ be a function on $\mathbb{R}^n$. The operator $T_m$ takes $u$ to the inverse transform of $m \hat u$. It is defined in two cases.

1. If $m$ is of temperate growth, then $T_m$ acts on all $u \in \mathcal{S}'(\mathbb{R}^n)$, and it maps $\mathcal{S}(\mathbb{R}^n)$ to itself.
2. If $m$ is bounded and measurable, then $T_m$ acts on $L^2(\mathbb{R}^n)$, with the transform $\mathcal{F}$.

The function $m$ is a **Fourier multiplier**, and $T_m$ is the operator with the multiplier $m$.
:::

If both cases apply to $m$, they agree on $L^2(\mathbb{R}^n)$ by @thm:tdis-l2-restriction. In both cases $T_m T_k = T_{mk}$, so operators with multipliers commute with each other. In the second case Plancherel's theorem gives $\lVert T_m f \rVert_2 \le \lVert m \rVert_\infty \lVert f \rVert_2$, and @exr:fpde-multiplier-norm shows that $\lVert m \rVert_\infty$ is the norm of $T_m$.

The heat, wave and Schrödinger factors are in case 1. The factor $e^{-2\pi y|\xi|}$ of the half-plane and the multiplier $-i \operatorname{sgn}(\xi)$ of the Hilbert transform are only in case 2. @fig:fpde-multiplier compares three of them.

::: figure fig:fpde-multiplier {fig=n8-fpde-multiplier width=0.85}
Three multipliers on the line at the time $0.1$: heat, $e^{-4\pi^2 t \xi^2}$, the half-plane at $y = 0.1$, $e^{-2\pi y|\xi|}$, and waves, $\cos(2\pi t|\xi|)$. At $\xi = 1$ their values are $0.019$, $0.533$ and $0.809$.
:::

::: proposition prop:fpde-laplacian-multiplier (Differential operators as multipliers)
1. The Laplacian is the operator $T_m$ on $\mathcal{S}'(\mathbb{R}^n)$ with $m(\xi) = -4\pi^2 |\xi|^2$.
2. The operator $\sum_\beta a_\beta \partial^\beta$ with constant coefficients (a finite sum) has the multiplier $\sum_\beta a_\beta (2\pi i \xi)^\beta$.
3. $\Delta$ maps $H^{s + 2}(\mathbb{R}^n)$ to $H^s(\mathbb{R}^n)$, with $\lVert \Delta u \rVert_{H^s} \le 4\pi^2 \lVert u \rVert_{H^{s + 2}}$.
:::

::: proof
Part 2 is the rule for derivatives (@prop:tdis-rules), and part 1 is the case $\sum_j (2\pi i \xi_j)^2 = -4\pi^2 |\xi|^2$. For part 3 use $|\xi|^2 \le 1 + |\xi|^2$ in @eq:tdis-sobolev.
:::

## An elliptic equation

To solve $u - \Delta u = f$ we divide by $1 + 4\pi^2 |\xi|^2$. This function has no zero. An operator like $1 - \Delta$, whose multiplier is at least a constant times $|\xi|^2$ for large $|\xi|$, is called *elliptic*. The next theorem says that nothing is lost: $u$ has two derivatives more than $f$, in every direction.

::: theorem thm:fpde-elliptic (Two derivatives gained)
Let $f \in \mathcal{S}'(\mathbb{R}^n)$. There is exactly one $u \in \mathcal{S}'(\mathbb{R}^n)$ with $u - \Delta u = f$. It is given by $\hat u = \frac{\hat f}{1 + 4\pi^2 |\xi|^2}$. If $f \in H^s(\mathbb{R}^n)$ for some $s \in \mathbb{R}$, then $u \in H^{s + 2}(\mathbb{R}^n)$ and
$$ \lVert u \rVert_{H^{s + 2}} \le \lVert f \rVert_{H^s} \le 4\pi^2 \lVert u \rVert_{H^{s + 2}} . $$ {#eq:fpde-elliptic}
If $f \in \mathcal{S}(\mathbb{R}^n)$, then $u \in \mathcal{S}(\mathbb{R}^n)$.
:::

::: proof
The equation is equivalent to $(1 + 4\pi^2 |\xi|^2) \hat u = \hat f$. The functions $1 + 4\pi^2 |\xi|^2$ and $m = \frac{1}{1 + 4\pi^2 |\xi|^2}$ are both of temperate growth, and their product is $1$. So the equation is equivalent to $\hat u = m \hat f$, which gives existence and uniqueness, and $u = T_m f \in \mathcal{S}(\mathbb{R}^n)$ for $f \in \mathcal{S}(\mathbb{R}^n)$. If $\hat f$ is a function, then so is $\hat u$, and
$$ 1 + |\xi|^2 \le 1 + 4\pi^2 |\xi|^2 \le 4\pi^2 (1 + |\xi|^2) $$
gives $(1 + |\xi|^2) |\hat u| \le |\hat f| \le 4\pi^2 (1 + |\xi|^2) |\hat u|$. We square, multiply by $(1 + |\xi|^2)^s$ and integrate.
:::

By the Sobolev embedding (@thm:tdis-sobolev-embedding) $u$ is of class $C^k$ as soon as $s + 2 > \frac n2 + k$. If $f$ is in $H^s$ for every $s$, then $u$ has derivatives of all orders.

::: example ex:fpde-elliptic-box (A right side with jumps)
Let $n = 1$ and $f = \mathbf{1}_{[-1, 1]}$. The kernel is $\frac12 e^{-|x|}$ (@ex:ftr-four), so $u(x) = \frac12 \int_{-1}^1 e^{-|x - y|} \, dy$, which is
$$ u(x) = 1 - e^{-1} \cosh x \quad (|x| \le 1) , \qquad u(x) = \sinh(1) \, e^{-|x|} \quad (|x| \ge 1) . $$
At $x = \pm 1$ both $u$ and $u'$ are continuous, and $u'' = u - f$ jumps where $f$ jumps. The transform falls like $|\xi|^{-1}$ for $f$ and like $|\xi|^{-3}$ for $u$ (@fig:fpde-elliptic).
:::

::: figure fig:fpde-elliptic {fig=n8-fpde-elliptic width=0.95}
Left: $f = \mathbf{1}_{[-1, 1]}$ (thin) and the solution $u$ of $u - u'' = f$, with $u(0) = 0.632$ and $u(1) = 0.432$. Right: $\hat f(\xi) = \frac{\sin 2\pi\xi}{\pi \xi}$ (thin) and $\hat u(\xi) = \frac{\hat f(\xi)}{1 + 4\pi^2 \xi^2}$. The division takes away the high frequencies.
:::

The same division solves equations with a convolution, which are not differential equations.

::: example ex:fpde-integral-equation (An integral equation of convolution type)
Let $f \in L^2(\mathbb{R})$, and look for $u \in L^2(\mathbb{R})$ with
$$ u(x) + \int_{-\infty}^{\infty} e^{-|x - y|} \, u(y) \, dy = f(x) . $$
The transform of $e^{-a|x|}$ is $\frac{2a}{a^2 + 4\pi^2 \xi^2}$ for $a > 0$. So $\big( 1 + \frac{2}{1 + 4\pi^2 \xi^2} \big) \hat u = \hat f$, and
$$ \hat u = \frac{1 + 4\pi^2 \xi^2}{3 + 4\pi^2 \xi^2} \, \hat f = \hat f - \frac{2}{3 + 4\pi^2 \xi^2} \, \hat f , \qquad u(x) = f(x) - \frac{1}{\sqrt 3} \int_{-\infty}^\infty e^{-\sqrt3 |x - y|} f(y) \, dy . $$
This is the only solution in $L^2(\mathbb{R})$, because the factor in front of $\hat u$ is at least $1$.
:::

## The Laplacian itself

For $-\Delta u = f$ the factor $4\pi^2 |\xi|^2$ vanishes at $\xi = 0$. Uniqueness fails: the solutions of $\Delta u = 0$ in $\mathcal{S}'(\mathbb{R}^n)$ are the harmonic polynomials (@exr:tdis-liouville). A solution of $-\Delta \Phi = \delta$ on $\mathbb{R}^3$ is $\Phi(x) = \frac{1}{4\pi|x|}$, by @eq:tdis-newton. The heat kernel finds it again. For $\xi \ne 0$ we have $\int_0^\infty e^{-4\pi^2 t|\xi|^2} \, dt = \frac{1}{4\pi^2 |\xi|^2}$. On the other side, the substitution $s = \frac{|x|^2}{4t}$ gives for $n = 3$
$$ \int_0^\infty K_t(x) \, dt = \frac{1}{4 \pi^{3/2} |x|} \int_0^\infty s^{-1/2} e^{-s} \, ds = \frac{1}{4\pi|x|} , $$ {#eq:fpde-heat-newton}
since the last integral is $\sqrt\pi$. So $\Phi$ is the temperature at $x$ added up over all times, after a unit of heat at $0$. For $n = 1$ and $n = 2$ the integral over large $t$ diverges, because $t^{-n/2}$ is not integrable there. This is the same obstacle as in Section 8.8.

::: check chk:fpde-multipliers
1. Which operator has the multiplier $e^{2\pi i h \cdot \xi}$ with $h \in \mathbb{R}^n$?
2. Let $u, f \in \mathcal{S}'(\mathbb{R}^n)$ and $\Delta u + u = f$. Why does the division fail? Give a bounded $u \ne 0$ with $\Delta u + u = 0$.
3. Is $\delta$ in some $H^s(\mathbb{R}^3)$? What does @thm:fpde-elliptic say for $f = \delta$?
:::
