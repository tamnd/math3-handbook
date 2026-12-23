---
title: The theorem of Stein and Tomas
---

The condition of Knapp is sufficient for $q = 2$ if the surface has curvature.

::: theorem thm:hrs-stein-tomas (Stein-Tomas theorem) {lean="none: Mathlib has no surface measures on graphs and no restriction estimates"}
Let $S$ be a smooth hypersurface in $\mathbb{R}^n$, $n \ge 2$. Let $\psi \ge 0$ be a smooth function on $S$ with compact support, such that $S$ has nonzero Gauss curvature at each point of $\operatorname{supp} \psi$, and let $\mu = \psi\sigma$. Then for $1 \le p \le \frac{2(n+1)}{n+3}$ there is a constant $C$ with
$$ \lVert \hat f \rVert_{L^2(\mu)} \le C \, \lVert f \rVert_p \qquad (f \in \mathcal{S}(\mathbb{R}^n)) . $$ {#eq:hrs-stein-tomas}
:::

This is the **Stein-Tomas theorem**. For the unit sphere we take $\psi = 1$. By @lem:hrs-tt-star it also says that $\lVert Eg \rVert_{s} \le C \lVert g \rVert_{L^2(\mu)}$ for $s \ge \frac{2(n+1)}{n-1}$.

::: example ex:hrs-exponents (The exponents for small $n$)
The largest $p$ is $\frac65$ for $n = 2$, $\frac43$ for $n = 3$ and $\frac{10}{7}$ for $n = 4$. The dual exponents are $6$, $4$ and $\frac{10}{3}$. For $n \to \infty$ both tend to $2$.
:::

## Where the exponent comes from

This paragraph is not a part of the proof. We cut the kernel into rings, $\check\mu = \sum_j K_j$, where $K_j$ is the part of $\check\mu$ near $|x| = 2^j$ (@fig:hrs-pieces). Two bounds are at hand for $f \mapsto f * K_j$. From $L^1$ to $L^\infty$ its norm is at most $\sup |K_j| \le C 2^{-j(n-1)/2}$. From $L^2$ to $L^2$ its norm is $\sup |\hat K_j|$. The function $\hat K_j$ is the measure $\mu$ spread over a shell of thickness $2^{-j}$, so its size is about $2^j$. Interpolation between the two gives a power $2^{j e(p)}$ from $L^p$ to $L^{p'}$, and $e(p) < 0$ if and only if $p < \frac{2(n+1)}{n+3}$. At the end point $e(p) = 0$, and all rings have bounds of the same size. We cannot add them.

::: figure fig:hrs-pieces {fig=n13-hrs-pieces width=0.95}
Left: the rings $2^j \le |x| < 2^{j+1}$ in the plane for $j = 0, 1, 2$. Right: the exponent $e(p) = 1 - \frac{n+1}{2} (\frac{2}{p} - 1)$ of the bound for the ring $j$ against $\frac1p$, for $n = 2$ and $n = 3$. It is $0$ at $\frac1p = \frac{n+3}{2(n+1)}$, so at $\frac56$ and at $\frac34$.
:::

So the end point needs another cut. We cut along one variable only. Then the bound in $L^2$ in the other variables has no loss, and the Hardy-Littlewood-Sobolev inequality adds the parts.

## The proof

::: proof thm:hrs-stein-tomas
*Reduction to a graph.* We cover $\operatorname{supp} \psi$ by finitely many open sets in which $S$ is a graph @eq:hos-graph after a rotation, and take functions $\eta_j$ as in @eq:hos-partition. Then $\lVert \hat f \rVert_{L^2(\mu)}^2$ is the sum of the numbers $\lVert \hat f \rVert_{L^2(\eta_j \mu)}^2$. A rotation of $f$ rotates $\hat f$, and it does not change $\lVert f \rVert_p$. So we can suppose that $S$ is one graph $\{(y, h(y)) : y \in V\}$. The direction of the last axis can be a different one for each piece. Let $w(y) = \psi(y, h(y)) \, (1 + |\nabla h(y)|^2)^{1/2}$. This is a function in $C_c^\infty(V)$, and
$$ \check\mu(x', t) = \int_V e^{2\pi i x' \cdot y} \, e^{2\pi i t h(y)} \, w(y) \, dy \qquad (x' \in \mathbb{R}^{n-1}, \ t \in \mathbb{R}) . $$ {#eq:hrs-slice}

*One slice.* For fixed $t$ let $K_t(x') = \check\mu(x', t)$, and let $T_t F = F * K_t$ for functions $F$ on $\mathbb{R}^{n-1}$. By @eq:hrs-slice the function $K_t$ is in $\mathcal{S}(\mathbb{R}^{n-1})$, and its transform is $e^{2\pi i t h} \, w$. This is a bounded density times a factor of modulus $1$. So Plancherel's theorem gives
$$ \lVert T_t F \rVert_2 \le \max |w| \, \lVert F \rVert_2 , \qquad \lVert T_t F \rVert_\infty \le \sup |K_t| \, \lVert F \rVert_1 \le C \, |t|^{-(n-1)/2} \, \lVert F \rVert_1 . $$ {#eq:hrs-slice-bounds}
The first bound does not depend on $t$. The second one is @thm:hos-surface-decay, because $\check\mu(x) = \hat\mu(-x)$ and $|(x', t)| \ge |t|$.

*Interpolation.* Let $p = \frac{2(n+1)}{n+3}$ and $a = \frac{2}{n+1}$. Then $\frac1p = \frac{1 - a}{2} + a$ and $\frac{1}{p'} = \frac{1-a}{2}$. By @thm:hip-riesz-thorin with $\theta = a$,
$$ \lVert T_t F \rVert_{p'} \le C \, |t|^{-a(n-1)/2} \, \lVert F \rVert_p = C \, |t|^{-(1 - a)} \, \lVert F \rVert_p \qquad (t \ne 0) . $$ {#eq:hrs-slice-p}

*Sum over the slices.* Let $f \in \mathcal{S}(\mathbb{R}^n)$, $f_s(x') = f(x', s)$ and $\varphi(s) = \lVert f_s \rVert_p$. Then $(f * \check\mu)(\cdot, t) = \int_{\mathbb{R}} T_{t-s} f_s \, ds$. By Minkowski's inequality and @eq:hrs-slice-p
$$ \lVert (f * \check\mu)(\cdot, t) \rVert_{L^{p'}(\mathbb{R}^{n-1})} \le C \int_{\mathbb{R}} |t - s|^{-(1-a)} \, \varphi(s) \, ds . $$
On the right we see the fractional integral of order $a$ in dimension $1$. The exponents fit @thm:hip-hls: we have $\frac1p - \frac{1}{p'} = a$, and $1 < p < \frac1a$, because $\frac{2}{n+3} < \frac12$. So
$$ \lVert f * \check\mu \rVert_{p'} \le C \, \lVert \varphi \rVert_{L^p(\mathbb{R})} = C \, \lVert f \rVert_p , $$
and @lem:hrs-tt-star gives @eq:hrs-stein-tomas at the end point.

*Smaller exponents.* For $p = 1$ the bound holds with $C = \mu(\mathbb{R}^n)^{1/2}$. The map $f \mapsto \hat f$ is defined on $L^1$ and extends to $L^p$ for the end point $p$, and the two maps agree on the intersection by Section 11.1. The Riesz-Thorin theorem gives all $p$ between them.
:::

The proof uses curvature only through the exponent of the decay. A surface with a slower decay has a theorem with a smaller $p$, and we work this out for a cone in @exr:hrs-cone.

::: check chk:hrs-stein-tomas
1. The proof gives the first bound in @eq:hrs-slice-bounds by Plancherel's theorem in $\mathbb{R}^{n-1}$. Why can we not take $p = 2$ there and integrate over $s$?
2. Which step fails for a piece of a hyperplane?
3. Let $\hat f = 1$ on $S^2 \subset \mathbb{R}^3$. What does the theorem say about $\lVert f \rVert_{4/3}$?
:::
