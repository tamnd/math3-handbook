---
title: Exercises
---

::: exercise exr:hml-symbols {level=1}
Which of these symbols in the plane satisfy Mikhlin's condition @eq:hml-mikhlin: $\frac{\xi_1}{|\xi|}$, $\frac{1}{1 + |\xi|^2}$, $\sin \xi_1$, $\operatorname{sgn} \xi_1$, $\cos(\log |\xi|)$? Which are $L^p$ multipliers for all $1 < p < \infty$?
:::

::: exercise exr:hml-translation {level=1}
Let $a \in \mathbb{R}^n$, $a \ne 0$. Find the norms of $e^{2\pi i a \cdot \xi}$, $\cos(2\pi a \cdot \xi)$ and $\sin(2\pi a \cdot \xi)$ in $\mathcal{M}_p(\mathbb{R}^n)$ for $1 \le p \le \infty$.
:::

::: exercise exr:hml-fejer {level=1}
Let $S_N$ be the partial sum of order $N$ of a Fourier series on the circle, and let $\sigma_N$ be the mean of $S_0, \dots, S_{N-1}$. Find functions on $\mathbb{R}$ that are continuous at the integers and have the multipliers of $S_N$ and $\sigma_N$ as values there. Which bounds on $L^p(\mathbb{T})$ follow?
:::

::: exercise exr:hml-resolvent {level=1}
Find the symbol of $\partial_1 \partial_2 (I - \Delta)^{-1}$ on $\mathbb{R}^n$, $n \ge 2$, and its norm for $p = 2$. For which $p$ is it a multiplier?
:::

::: exercise exr:hml-rules {level=2}
Prove rules 1, 2, 4 and 5 of @prop:hml-rules.
:::

::: exercise exr:hml-between {level=2}
Let $1 \le p \le \infty$, $p \ne 2$, and let $q$ be between $p$ and $2$. Show that
$$ \lVert m \rVert_{\mathcal{M}_q} \le \lVert m \rVert_\infty^{1 - \theta} \lVert m \rVert_{\mathcal{M}_p}^\theta , \qquad \theta = \frac{|\frac1q - \frac12|}{|\frac1p - \frac12|} , $$
and prove rule 3 of @prop:hml-rules.
:::

::: exercise exr:hml-one {level=2}
Prove @prop:hml-one.
:::

::: exercise exr:hml-mixed {level=2}
Let $1 < p < \infty$ and $n \ge 2$. Show that $\lVert \partial_1 \partial_2 u \rVert_p \le C_p (\lVert \partial_1^2 u \rVert_p + \lVert \partial_2^2 u \rVert_p)$ for $u \in \mathcal{S}(\mathbb{R}^n)$, where $C_p$ does not depend on $n$.
:::

::: exercise exr:hml-homogeneous {level=2}
Let $m$ be smooth on $\mathbb{R}^n \setminus \{0\}$ with $m(t\xi) = m(\xi)$ for $t > 0$. Show that $m \in \mathcal{M}_p$ for $1 < p < \infty$. Show that $m \in \mathcal{M}_1$ only if $m$ is constant.
:::

::: exercise exr:hml-chirp {level=3}
Prove @prop:hml-chirp.
:::

::: exercise exr:hml-imaginary {level=3}
1. Prove @eq:hml-imaginary.
2. Let $k = [\frac n2] + 1$, $1 < p < \infty$ and $\varepsilon > 0$. Show that $\lVert \, |\xi|^{is} \rVert_{\mathcal{M}_p} \le C (1 + |s|)^{2k |\frac1p - \frac12| + \varepsilon}$, where $C$ does not depend on $s$.
:::

::: exercise exr:hml-l1 {level=3}
Let $n \ge 2$. Show that there is no constant $C$ with $\lVert \partial_1^2 u \rVert_1 \le C \lVert \Delta u \rVert_1$ for all $u \in \mathcal{S}(\mathbb{R}^n)$.
:::

::: exercise exr:hml-heat {level=3}
Let $1 < p < \infty$ and $\kappa > 0$. Show that for $u \in \mathcal{S}(\mathbb{R}^n \times \mathbb{R})$ and $1 \le i, j \le n$
$$ \lVert \partial_t u \rVert_p + \kappa \lVert \partial_i \partial_j u \rVert_p \le C \lVert \partial_t u - \kappa \Delta u \rVert_p , $$
where $C$ depends only on $p$ and $n$.
:::

::: exercise exr:hml-boxes {level=3}
Let $1 < p < \infty$ and $f \in L^p(\mathbb{T}^n)$.

1. For $N \in \mathbb{N}^n$ let $S_N f$ be the sum of $\hat f(k) e_k$ over all $k$ with $|k_i| \le N_i$ for all $i$. Show that $S_N f \to f$ in $L^p$ when $\min_i N_i \to \infty$.
2. Let $P$ be a compact convex polygon in the plane with $0$ in its interior, and $n = 2$. Show that the sums over $k \in RP$ converge to $f$ in $L^p$ for $R \to \infty$.
:::

::: exercise exr:hml-sharp {level=4 source=hormander1960}
Let $\chi \ne 0$ be a smooth function with compact support in $\mathbb{R}^n \setminus \{0\}$, and let $m_t(\xi) = e^{it|\xi|^2} \chi(\xi)$ for $t \ge 1$.

1. Show that $\lVert m_t \rVert_{\mathcal{M}_p} \ge c \, t^{n |\frac1p - \frac12|}$ with $c > 0$ independent of $t$.
2. Suppose that the condition @eq:hml-mikhlin for all $|\beta| \le k$ implies $\lVert m \rVert_{\mathcal{M}_p} \le C_{p,n} A$ for all $1 < p < \infty$. Show that $k \ge \frac n2$. For which $n$ does this show that the number $[\frac n2] + 1$ is the best possible?
:::

::: exercise exr:hml-subspace {level=4 source=deleeuw1965}
Let $1 < p < \infty$, and let $m \in \mathcal{M}_p(\mathbb{R}^n \times \mathbb{R}^l)$ be bounded and continuous at $(\xi, 0)$ for almost all $\xi \in \mathbb{R}^n$.

1. Show that $m_0(\xi) = m(\xi, 0)$ is in $\mathcal{M}_p(\mathbb{R}^n)$ with $\lVert m_0 \rVert_{\mathcal{M}_p} \le \lVert m \rVert_{\mathcal{M}_p}$.
2. Suppose that for some $p$ the indicator function of the unit disc is not in $\mathcal{M}_p(\mathbb{R}^2)$. What follows for the unit ball of $\mathbb{R}^n$, $n \ge 3$?
:::

::: exercise exr:hml-compute {level=2 compute=true}
Run @alg:hml-lower-bound with $20$ steps for the square and for the disc in the plane, for $p = 4$, $6$, $8$ and $N = 2$, $4$, $8$. Choose $M > 2pN$. Which upper bounds do you know for the square? Which of the results are lower bounds for the norm of the indicator function of the unit disc?
:::

::: exercise exr:hml-lean {level=2 lean=true}
Mathlib has the operator $T_g$ on Schwartz functions as `SchwartzMap.fourierMultiplierCLM`. Prove in Lean that $T_g T_h = T_{gh}$ for two symbols of temperate growth, and that $T_g$ and $T_h$ commute.
:::

::: lean exr:hml-lean
:::

## Talk about it

- Explain to a friend why $e^{i\xi^2}$ is worse than a jump, although it is smooth.
- Discuss: at which places in the proof of Mikhlin's theorem is the number of derivatives used?
- Teach the way from the line to the circle with the partial sum of order $1$. Why must the cut avoid the integers?
- Project: change the program so that it cuts with a regular polygon of $k$ sides, and compare the results with the disc for growing $k$.
