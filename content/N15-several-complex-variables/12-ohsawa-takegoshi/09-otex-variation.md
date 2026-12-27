---
title: Kernels that move
---

How does the Bergman kernel change if the domain moves with a complex parameter $t$? Let $\Omega \subseteq \mathbb{C}^n \times \mathbb{C}$ be pseudoconvex and $\varphi \in \operatorname{PSH}(\Omega)$. For $t \in \mathbb{C}$ let
$$ \Omega_t = \{ z \in \mathbb{C}^n : (z, t) \in \Omega \} , \qquad \varphi_t(z) = \varphi(z, t) , $$
and let $K_t$ be the reproducing kernel of $A^2(\Omega_t, \varphi_t)$, if $\Omega_t$ is not empty.

::: theorem thm:otex-berndtsson (Variation of Bergman kernels) {lean="none: not in Mathlib"}
The function $k(z, t) = \log K_t(z, z)$, with $\log 0 = -\infty$, is plurisubharmonic on $\Omega$.
:::

Part 4 of @prop:berg-weight is the case of a fixed $t$. Berndtsson proved the theorem in 2006 [@berndtsson2006] without the extension theorem. Guan and Zhou saw that it also follows from the sharp constant $\pi r^2$ [@guanzhou2015], and we take this way. Our estimates give means over discs, so we need a criterion with such means.

::: lemma lem:otex-area-means (Means over discs) {lean="none: not in Mathlib"}
Let $U \subseteq \mathbb{C}$ be open and $v \colon U \to [-\infty, \infty)$ upper semicontinuous. Suppose that each $b \in U$ has a number $r_b > 0$ with
$$ v(b) \le \frac{1}{\pi r^2} \int_{D(b, r)} v \, d\lambda \qquad \text{for } 0 < r < r_b . $$
Then $v$ is subharmonic.
:::

::: proof
Let $\overline{D}(a, R) \subset U$, and let $h$ be continuous on this disc, harmonic inside, and $h \ge v$ on the circle. We claim that $v \le h$. Otherwise the upper semicontinuous function $v - h$ has a maximum $m > 0$ on the closed disc. It takes this value on a compact set $E$ inside the open disc. Let $b \in E$ have the greatest distance from $a$. For small $r$ the mean of $v - h$ over $D(b, r)$ is at least $m$, so $v - h = m$ almost everywhere on $D(b, r)$. By upper semicontinuity $D(b, r) \subseteq E$. This disc contains points that are farther from $a$ than $b$, a contradiction.

By @eq:plsh-regular and @thm:harm-dirichlet-disc there are such functions $h_k$ whose values on the circle decrease to $v$. So $v(a) \le h_k(a) = M_{h_k}(a, R) \to M_v(a, R)$.
:::

::: proof thm:otex-berndtsson
**Step 1: upper semicontinuity.** Let $(z_j, t_j) \to (z_0, t_0)$ in $\Omega$ with $K_{t_j}(z_j, z_j) \to L > 0$, where $L = \infty$ is allowed for the moment. By part 4 of @thm:berg-kernel there are $f_j$ of norm at most 1 in $A^2(\Omega_{t_j}, \varphi_{t_j})$ with $\lvert f_j(z_j) \rvert^2 = K_{t_j}(z_j, z_j)$. A compact subset of $\Omega_{t_0}$ has a neighborhood $W$ with $W \times \{t_j\} \subset \Omega$ and $\varphi \le C$ there, for large $j$. By @eq:hsev-l2-bound the $f_j$ are bounded near the compact set. So $L < \infty$. By @thm:hsev-montel we may assume that $f_j$ converges to $f \in \mathcal{O}(\Omega_{t_0})$ locally uniformly. Since $\varphi$ is upper semicontinuous, $\limsup_j \varphi(z, t_j) \le \varphi(z, t_0)$. So @thm:mct-fatou gives
$$ \int_{\Omega_{t_0}} \lvert f \rvert^2 e^{-\varphi_{t_0}} \, d\lambda \le \liminf_{j \to \infty} \int_{\Omega_{t_j}} \lvert f_j \rvert^2 e^{-\varphi_{t_j}} \, d\lambda \le 1 . $$
Hence $K_{t_0}(z_0, z_0) \ge \lvert f(z_0) \rvert^2 = L$.

**Step 2: directions.** On complex lines with fixed $t$ the claim is part 4 of @prop:berg-weight. Any other line through $(z_0, t_0)$ consists of the points $(z_0 + (t - t_0) b, t)$ with some $b \in \mathbb{C}^n$. The map $(z, t) \mapsto (z + (t - t_0) b, t)$ is biholomorphic on $\mathbb{C}^{n+1}$ and moves each slice by a translation. So we may replace $\Omega$ and $\varphi$ by their preimages and assume $b = 0$. We may also assume $t_0 = 0$. By @lem:otex-area-means it is enough to show
$$ k(z_0, 0) \le \frac{1}{\pi r^2} \int_{D(0, r)} k(z_0, t) \, d\lambda(t) $$ {#eq:otex-area}
for all small $r$. Let $\{z_0\} \times \overline{D}(0, r) \subset \Omega$ and $K_0(z_0, z_0) > 0$.

**Step 3: extension.** Let $f \in A^2(\Omega_0, \varphi_0)$ have norm 1 and $\lvert f(z_0) \rvert^2 = K_0(z_0, z_0)$. We apply @thm:otex-extension to $\Omega \cap (\mathbb{C}^n \times D(0, r))$, with $t$ as the last coordinate. By @ex:otex-disc there is a holomorphic $F$ with $F(z, 0) = f(z)$ and
$$ \int_{D(0, r)} N(t) \, d\lambda(t) \le \pi r^2 , \qquad N(t) = \int_{\Omega_t} \lvert F(z, t) \rvert^2 e^{-\varphi_t(z)} \, d\lambda(z) . $$ {#eq:otex-mean-norm}

**Step 4: logarithms.** The set $\{z_0\} \times \overline{D}(0, r)$ is compact. So there are a polydisc $P$ with center $z_0$ and a number $C$ with $P \times \overline{D}(0, r) \subset \Omega$ and $\varphi \le C$ on this set. By @eq:hsev-l2-mean on $P$
$$ \lvert F(z_0, t) \rvert^2 \le C' \, N(t) \quad \text{for } \lvert t \rvert < r , \qquad C' = \frac{e^C}{\lambda(P)} . $$ {#eq:otex-point-norm}
Let $u(t) = \log \lvert F(z_0, t) \rvert^2$. This is subharmonic on $D(0, r)$, and $u(0) = k(z_0, 0)$ is finite. By @eq:plsh-area-mean $\pi \varrho^2 u(0) \le \int_{D(0, \varrho)} u \, d\lambda$ for $0 < \varrho < r$. The positive part of $u$ is at most $\lvert F(z_0, t) \rvert^2$, which is integrable by @eq:otex-point-norm and @eq:otex-mean-norm. So the integrals of $\lvert u \rvert$ over $D(0, \varrho)$ are bounded. Hence $u$ is integrable on $D(0, r)$, and $\varrho \to r$ shows that its mean over $D(0, r)$ is at least $u(0)$.

The function $\log N$ is integrable too, since $u - \log C' \le \log N \le N$. For almost all $t$ we have $0 < N(t) < \infty$, and then
$$ k(z_0, t) \ge u(t) - \log N(t) . $$
We take the mean over $D(0, r)$. The mean of $u$ is at least $k(z_0, 0)$. By Jensen's inequality the mean of $\log N$ is at most the logarithm of the mean of $N$, and this is at most $\log 1 = 0$. This proves @eq:otex-area.
:::

::: example ex:otex-slices (Slices of a ball)
Let $\Omega = B_2$ and $\varphi = 0$. The slice $\Omega_t$ is the disc with the radius $\sqrt{1 - \lvert t \rvert^2}$. So
$$ \log K_{\Omega_t}(0, 0) = - \log \bigl( \pi (1 - \lvert t \rvert^2) \bigr) , $$
and this is subharmonic for $\lvert t \rvert < 1$. @fig:otex-slices shows a domain with the slices $\lvert z \rvert^2 < e^{-\lvert t \rvert^2}$, where $\log K_{\Omega_t}(0, 0) = \lvert t \rvert^2 - \log \pi$.
:::

::: figure fig:otex-slices {fig=n15-otex-slices width=0.95 panels=2}
Left: the domain $\lvert z \rvert^2 < e^{-\lvert t \rvert^2}$ in the plane of $\lvert t \rvert$ and $\lvert z \rvert$, with three slices. Right: $\log K_{\Omega_t}(0, 0)$ against $\lvert t \rvert$ for this domain (solid) and for the ball (dashed).
:::

## A vector bundle

Let $\Omega = \Omega_0 \times U$ with a bounded pseudoconvex $\Omega_0 \subset \mathbb{C}^n$ and an open $U \subseteq \mathbb{C}^m$, and let $\varphi$ be plurisubharmonic and smooth up to the boundary. Then the spaces $A^2(\Omega_0, \varphi_t)$ are equal as sets, and only the norm depends on $t$. Berndtsson proved that this bundle of Hilbert spaces over $U$ has curvature at least 0 in the sense of Nakano, and positive curvature if $\varphi$ is strictly plurisubharmonic [@berndtsson2009]. One consequence needs no curvature: if functionals $\xi_t$ on $A^2(\Omega_0, \varphi_t)$ depend holomorphically on $t$, then $\log \lVert \xi_t \rVert$ is plurisubharmonic. For $f \mapsto f(z)$ this is our theorem, since the square of the norm is $K_t(z, z)$.

There is also a way back. Berndtsson and Lempert proved the extension theorem with the best constant from results on variation [@berndtssonlempert2016]. @exr:otex-sublevel uses their idea for one inequality.

::: check chk:otex-variation
1. Why does the proof of @thm:otex-berndtsson need the constant $\pi r^2$ and not only some $C r^2$?
2. Let $\Omega = \{ (z, t) \in \mathbb{C}^2 : \lvert z \rvert < \lvert e^{t} \rvert \}$. Compute $\log K_{\Omega_t}(0, 0)$. Is it harmonic?
3. Let $\Omega = \{ (z, t) \in \mathbb{C}^2 : \lvert z \rvert^2 < 1 + \lvert t \rvert^2 \}$. Is $\log K_{\Omega_t}(0, 0)$ subharmonic? What does this say about $\Omega$?
:::
