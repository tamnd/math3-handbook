---
title: Exercises
---

::: exercise exr:hrs-end-points {level=1}
Give the end point $p = \frac{2(n+1)}{n+3}$ of the Stein-Tomas theorem and its dual exponent for $n = 5$ and $n = 7$.
:::

::: exercise exr:hrs-cap {level=1}
Let $n = 3$ and let $S_\delta$ be the cap of the unit sphere with $|\xi - e_3| \le \delta$, $0 < \delta \le 1$. Show that $\sigma(S_\delta) = \pi\delta^2$, and that $1 - \xi_3 \le \frac{\delta^2}{2}$ on the cap. Compute the volume of the tube $|x'| \le \frac{1}{12\delta}$, $|x_3| \le \frac{1}{6\delta^2}$ of Section 11.3.
:::

::: exercise exr:hrs-radius {level=1}
Let $C$ be the best constant in @eq:hrs-restriction for the unit sphere. Let $\sigma_r$ be the surface measure of the sphere $|\xi| = r$. Show that the best constant for $\sigma_r$ is $r^{(n-1)/q - n/p'} \, C$. For which $p$ is it independent of $r$ if $q = 2$?
:::

::: exercise exr:hrs-antipodes {level=1}
Write down all pairs $\{k, l\}$ of the $12$ integer points on $|k| = 5$ with $k + l = 0$. Find $b_m$ for $m = (8, 4)$ and for $m = (8, 6)$, if all coefficients are $1$.
:::

::: exercise exr:hrs-hyperplane {level=2}
Prove @prop:hrs-hyperplane.
:::

::: exercise exr:hrs-tt-star {level=2}
Prove @lem:hrs-tt-star.
:::

::: exercise exr:hrs-constant {level=2}
Let $n \ge 2$. Use @eq:hos-sphere to show that the extension $E1$ of the constant $1$ on the unit sphere is in $L^q(\mathbb{R}^n)$ if and only if $q > \frac{2n}{n-1}$.
:::

::: exercise exr:hrs-knapp {level=2}
Prove @prop:hrs-knapp. Use a function $f$ for which $\hat f$ is a product of bumps, one at the scale $\delta$ in the tangent directions and one at the scale $\delta^2$ in the normal direction.
:::

::: exercise exr:hrs-scaling {level=2}
Let $q \in [1, \infty)$, and suppose that $\lVert u \rVert_{L^q(\mathbb{R}^{n+1})} \le C \lVert f \rVert_2$ for all $f \in \mathcal{S}(\mathbb{R}^n)$, where $u$ is the solution of $\partial_t u = i\Delta u$ with $u(\cdot, 0) = f$. Show that $q = \frac{2(n+2)}{n}$.
:::

::: exercise exr:hrs-gaussian {level=3}
Let $n = 1$ and $f(x) = e^{-\alpha x^2}$ with $\alpha \in \mathbb{C}$, $\operatorname{Re} \alpha > 0$. Compute both sides of @eq:hrs-strichartz with $C = 1$, and show that their ratio is $12^{-1/12}$ for every such $\alpha$.
:::

::: exercise exr:hrs-paraboloid {level=3}
Let $S = \{(\xi, -2\pi|\xi|^2) : \xi \in \mathbb{R}^n\}$. Use @thm:hrs-stein-tomas for the part of $S$ with $|\xi| \le 1$ in $\mathbb{R}^{n+1}$ to give a second proof of @thm:hrs-strichartz.
:::

::: exercise exr:hrs-cone {level=3}
Let $S = \{\xi \in \mathbb{R}^3 : \xi_3 = |(\xi_1, \xi_2)|, \ 1 < \xi_3 < 2\}$, a piece of a cone, and let $\mu = \psi\sigma$ with $\psi \ge 0$ smooth with compact support in $S$, not $0$. Show that $|\hat\mu(\xi)| \le C(1 + |\xi|)^{-1/2}$. For which $p$ does the proof of @thm:hrs-stein-tomas give a bound from $L^p(\mathbb{R}^3)$ to $L^2(\mu)$?
:::

::: exercise exr:hrs-equal {level=3}
Let $\Lambda$ be the set of all integer points on a circle around $0$ with a radius $\rho > 0$. Let $N$ be their number, and suppose that $N \ge 2$. Show that $\lVert P \rVert_4^4 = 3N^2 - 3N$ for $P = \sum_{k \in \Lambda} e^{2\pi i k \cdot x}$. What changes for a circle with a center $z$ for which $2z \notin \mathbb{Z}^2$?
:::

::: exercise exr:hrs-critical {level=3}
Let $n \ge 2$, $a \ge 0$ and $1 \le p < 2$, and suppose that $\lVert B_1^a f \rVert_p \le C \lVert f \rVert_p$ for all $f \in \mathcal{S}(\mathbb{R}^n)$. Show that $K_a \in L^p$, and that $a > \frac np - \frac{n+1}{2}$. For the second part bound $\int_{|x| > \varepsilon R} |K_a|^2 \, dx$ from below by differences of $m_a$ of an order $M > a + \frac12$.
:::

::: exercise exr:hrs-foschi {level=4 source=foschi2007}
Show that $12^{-1/12}$ for $n = 1$ and $2^{-1/2}$ for $n = 2$ are the best constants in @eq:hrs-strichartz. Write $u^3$ or $u^2$ as an integral over the frequencies. Then use Plancherel's theorem in space and time.
:::

::: exercise exr:hrs-carleson-sjolin {level=4 source=carlesonsjolin1972}
Let $n = 2$. Suppose that $B_1^a$ is bounded on $L^4(\mathbb{R}^2)$ for every $a > 0$, as Carleson and Sjölin proved. Show that $B_1^a$ is bounded on $L^p(\mathbb{R}^2)$ for all $1 \le p \le \infty$ and $a > \max(a(p), 0)$.
:::

::: exercise exr:hrs-compute {level=2 compute=true}
For $1 \le M \le 10^4$ let $N(M)$ be the number of integer points on the circle $|k|^2 = M$. Compute $\lVert P \rVert_4^4 / \lVert P \rVert_2^4$ for all these circles with all coefficients equal to $1$, and compare with $3 - \frac3N$. What is the largest value, and for which $M$? Can other coefficients give a larger value on one of these circles?
:::

::: exercise exr:hrs-lean {level=2 lean=true}
Show in Lean that two different circles in $\mathbb{R}^2$ with the same radius have at most two common points. Use this form: if $k$ and $l$ lie on both circles and $k \ne l$, then every common point is $k$ or $l$. Then compute the number $396$ of @ex:hrs-circle-five by `decide`.
:::

::: lean exr:hrs-lean
:::

## Talk about it

- The restriction of $\hat f$ to a sphere makes sense for $f \in L^p$ with some $p > 1$, but not for a hyperplane. What is different for the two surfaces, first in words for a small piece of the surface and then in the proof?
- The proofs of @thm:hrs-plane and @thm:hrs-zygmund both take a square. Which exponents can be reached in this way, and why does the method not work for $p' = 5$ in the same form on the torus?
- Someone says that a wave that spreads must lose mass. What do $\lVert u(\cdot, t) \rVert_2$ and @thm:hrs-strichartz say about this?
