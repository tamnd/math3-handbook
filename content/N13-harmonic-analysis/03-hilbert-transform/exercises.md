---
title: Exercises
---

::: exercise exr:hht-two-blocks {level=1}
Let $E = [0, 1] \cup [2, 3]$. Find $H 1_E$, and its value at $x = \frac32$.
:::

::: exercise exr:hht-scaling {level=1}
Prove @eq:hht-symmetry for $f \in L^2(\mathbb{R})$, and prove that $H$ commutes with translations.
:::

::: exercise exr:hht-even {level=1}
Let $f \in L^2(\mathbb{R})$ be even. Show that $Hf$ is odd. What holds for odd $f$?
:::

::: exercise exr:hht-sine {level=1}
Let $u$ be a tempered distribution whose transform is a finite sum of point masses at points $\xi_j \ne 0$. We define $Hu$ by $\widehat{Hu} = -i \operatorname{sgn}(\xi) \, \hat u$. Find $H \cos$ and $H \sin$.
:::

::: exercise exr:hht-transpose {level=2}
Prove that $\int (Hf) \, g \, dx = - \int f \, (Hg) \, dx$ for $f \in L^p(\mathbb{R})$ and $g \in L^{p'}(\mathbb{R})$ with $1 < p < \infty$.
:::

::: exercise exr:hht-mean-zero {level=2}
Let $f \in L^1(\mathbb{R})$ and $Hf \in L^1(\mathbb{R})$. Prove that $\int f \, dx = 0$. If $I = \int f \ne 0$, compare $Hf$ with $\frac{I}{\pi x}$ on the sets $T < |x| < 2T$.
:::

::: exercise exr:hht-square {level=2}
Prove @lem:hht-square. Let $m(\eta) = -i \operatorname{sgn} \eta$. Show first that $m(\eta) m(\xi - \eta) = 1 + m(\xi) \big( m(\eta) + m(\xi - \eta) \big)$ if $\xi$, $\eta$ and $\xi - \eta$ are not $0$.
:::

::: exercise exr:hht-dual-norm {level=2}
Let $1 < p < \infty$. Prove that the norm of $H$ on $L^p(\mathbb{R})$ is the same as on $L^{p'}(\mathbb{R})$.
:::

::: exercise exr:hht-l1-divergence {level=2}
Show that there is $f \in L^1(\mathbb{T})$ for which the partial sums $S_N f$ do not converge in $L^1(\mathbb{T})$. Apply $S_N$ to Fejér kernels.
:::

::: exercise exr:hht-characterization {level=3}
Prove @prop:hht-characterization. Let $g(x) = e^{-\pi x^2}$, and show that $T$ is the multiplication of the transform by $m = \widehat{Tg} / \hat g$.
:::

::: exercise exr:hht-growth {level=3}
Let $E$ have finite measure and let $1 < p < \infty$. Prove that
$$ \lVert H 1_E \rVert_p^p = \frac{4 \, \Gamma(p + 1)}{\pi^p} \, |E| \sum_{j \ge 0} \frac{1}{(2j + 1)^p} . $$
Deduce that $N_p \ge \frac{p}{e \pi}$. Which value do you get for $p = 2$ and $p = 4$?
:::

::: exercise exr:hht-two-intervals {level=3}
Let $E = [0, 1] \cup [2, 3]$ and $k = e^{\pi \alpha}$ with $\alpha > 0$. Find the four intervals of $\{ H 1_E > \alpha \}$ explicitly. Count the roots of each equation by the signs at the end points, and check @thm:hht-stein-weiss for $E$.
:::

::: exercise exr:hht-cotangent {level=3}
Let $f$ be twice continuously differentiable on $\mathbb{T}$. Prove that
$$ \tilde f(x) = \lim_{\varepsilon \to 0} \int_{\varepsilon < |y| < 1/2} f(x - y) \cot(\pi y) \, dy . $$
:::

::: exercise exr:hht-rademacher {level=3}
Let $r_j(x) = \operatorname{sgn} \sin(2^j \pi x)$ on $(0, 1)$ for $j \ge 1$, and let $\sum |a_j|^2 < \infty$. Prove that $\sum_j a_j r_j$ converges almost everywhere. Compare with @thm:hht-rademacher-menshov.
:::

::: exercise exr:hht-best-constants {level=4 source=pichorides1972}
Prove that $N_p \ge \tan \frac{\pi}{2p}$ for $1 < p < 2$ and $N_p \ge \cot \frac{\pi}{2p}$ for $p > 2$. For $0 < a < \frac1p$ use the boundary values of $G(z) = \big( i \frac{z + 1}{z - 1} \big)^a - i^a$ on the real line, with the principal power.
:::

::: exercise exr:hht-kolmogorov-proof {level=4}
This is a proof of @eq:hht-weak by analytic functions. Let $f \ge 0$ be bounded with compact support, $F(z) = \frac{i}{\pi} \int \frac{f(y)}{z - y} \, dy$ for $\operatorname{Im} z > 0$, and $\Phi = \frac{F}{F + \alpha}$. Show that $\operatorname{Re} \Phi \ge 0$, and that $\operatorname{Re} \Phi \ge \frac12$ where $|F| \ge \alpha$. Integrate $\Phi$ over a horizontal line, and prove $|\{ |Hf| > \alpha \}| \le \frac2\alpha \lVert f \rVert_1$. Which constant follows for real $f$?
:::

::: exercise exr:hht-compute {level=2 compute=true}
For $n = 16, 64, 256$ choose random numbers $a_1, \dots, a_n$ with $|a_k| = n^{-1/2}$ and random arguments, and let $f = \sum_{k=1}^n a_k e_k$. Compute the norm in $L^2(\mathbb{T})$ of the maximal function $\max_{j \le n} \big| \sum_{k \le j} a_k e_k \big|$ on a grid. Compare with the bound of @lem:hht-dyadic-max.
:::

::: exercise exr:hht-lean {level=2 lean=true}
Prove in Lean that for distinct real $x, y, z$
$$ \frac{1}{(x - y)(y - z)} + \frac{1}{(y - z)(z - x)} + \frac{1}{(z - x)(x - y)} = 0 . $$
How does this identity lead to the term $2 H(f \, Hf)$ of @lem:hht-square?
:::

::: lean exr:hht-lean
:::

## Talk about it

- Teach a classmate why the integral $0$ of a bad piece is worth more than a bound for its size.
- Discuss: this chapter has several proofs of @thm:hht-riesz. Which of them can work in $\mathbb{R}^n$?
- Project: plot the level sets of $H 1_E$ for a set $E$ that you draw by hand, and check their measure.
