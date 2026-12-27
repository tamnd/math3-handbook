---
title: Displacement energy
---

This section answers the third question of the opening. To move a ball of capacity $\pi r^2$ off itself, a Hamiltonian flow needs an energy of at most $\pi r^2$ and of at least $\frac12\pi r^2$. The lower bound shows that the Hofer distance on $\operatorname{Ham}(\mathbb{R}^{2n})$ is a metric.

## The energy of a set

::: definition def:hofr-displacement-energy (Displacement energy) {lean="none: Mathlib has no flows of time-dependent fields on manifolds"}
Let $A \subseteq \mathbb{R}^{2n}$. A map $\varphi$ *displaces* $A$ if $\varphi(A) \cap A = \emptyset$. The **displacement energy** of $A$ is
$$ e(A) = \inf\{ \lVert \varphi \rVert : \varphi \in \operatorname{Ham}(\mathbb{R}^{2n}),\ \varphi(A) \cap A = \emptyset \} , $$ {#eq:hofr-energy}
with $e(A) = \infty$ if no element of $\operatorname{Ham}(\mathbb{R}^{2n})$ displaces $A$.
:::

If $A \subseteq B$, then each map that displaces $B$ displaces $A$, so $e(A) \le e(B)$. If $\psi \in \operatorname{Ham}(\mathbb{R}^{2n})$, then $\varphi$ displaces $\psi(A)$ exactly if $\psi^{-1}\varphi\psi$ displaces $A$, and the two maps have the same norm. So $e(\psi(A)) = e(A)$. A bounded set has a finite energy: a translation that is cut off far away displaces it. An unbounded set has the energy $\infty$. Indeed $\varphi_H$ fixes each point outside the support of $H$, and an unbounded set has such points.

## An upper bound for the ball

The opening moved the ball $B^{2n}(r)$ by a translation with the energy $4r^2$. A shear does better. It moves each line $p_1 = \text{const}$ by the length that is needed to clear the ball on that line, and the ball is thin near its top and bottom.

::: proposition prop:hofr-displace-ball (Displacing a ball) {lean="none: Mathlib has no flows of time-dependent fields on manifolds"}
For each $r > 0$ we have $e(B^{2n}(r)) \le \pi r^2$.
:::

::: proof
Let $\eta > 0$ and $r_1 = r + \eta$. Choose a smooth function $\chi$ on $\mathbb{R}$ with values in $[0, 1]$, with $\chi = 1$ on $[-r, r]$ and $\chi = 0$ outside $(-r - \frac{\eta}{2}, r + \frac{\eta}{2})$. Such a function exists by @prop:pou-cutoff. Let
$$ f(p) = \int_{-\infty}^{p} 2\sqrt{r_1^2 - v^2}\,\chi(v) \, dv . $$ {#eq:hofr-shear-profile}
The integrand is smooth, because $\chi$ is $0$ near $v = \pm r_1$, and it is not negative. So $f$ is smooth and increasing, and $0 \le f \le \int_{-r_1}^{r_1} 2\sqrt{r_1^2 - v^2}\,dv = \pi r_1^2$.

Write $z = (q_1, p_1, z')$ with $z' \in \mathbb{R}^{2n-2}$. Choose cutoffs $\chi_2(q_1)$, $\chi_3(p_1)$ and $\chi_4(z')$ with values in $[0, 1]$ and compact supports, with $\chi_2 = 1$ for $|q_1| \le 4r_1$, $\chi_3 = 1$ for $|p_1| \le r_1$ and $\chi_4 = 1$ for $|z'| \le r_1$. Let
$$ H(z) = f(p_1)\,\chi_2(q_1)\,\chi_3(p_1)\,\chi_4(z') . $$ {#eq:hofr-shear-hamiltonian}
Then $0 \le H \le \pi r_1^2$, so $\lVert \varphi_H \rVert \le \operatorname{osc} H \le \pi r_1^2$.

On the box where the three cutoffs are $1$, the field of $H$ is $f'(p_1)\,\partial_{q_1}$. Here we use $X_H = (\partial H/\partial p, -\partial H/\partial q)$, which follows from $i_{X_H}\omega_0 = dH$. Let $z \in B^{2n}(r)$, and let $c = \sqrt{r^2 - p_1^2}$. Then $|q_1| < c$, $|p_1| < r$ and $|z'| < r$. The curve $t \mapsto (q_1 + t f'(p_1), p_1, z')$ stays in the box for $0 \le t \le 1$, because $|q_1| + f'(p_1) < r + 2r_1 < 4r_1$. So it is the orbit of $z$, and
$$ \varphi_H(z) = (q_1 + f'(p_1), p_1, z') , \qquad q_1 + f'(p_1) > -c + 2\sqrt{r_1^2 - p_1^2} > c . $$ {#eq:hofr-shear-image}
A point of the ball with the coordinate $p_1$ has $|q_1| < c$. So $\varphi_H(z)$ is not in the ball, and $\varphi_H$ displaces $B^{2n}(r)$. Let $\eta \to 0$.
:::

@fig:hofr-displace shows the shear in the plane of $(q_1, p_1)$. The disc moves to the right, and each horizontal chord moves by twice the half chord of a slightly larger disc.

::: figure fig:hofr-displace {fig=g16-hofr-displace width=0.95}
(a) The disc $q^2 + p^2 < 1$, gray, and its image under the shear $(q, p) \mapsto (q + f'(p), p)$ with $r_1 = 1.1$, outlined. The image lies to the right of the disc. (b) The functions $f'$, dashed, and $f$, solid, on the interval $-1.2 \le p \le 1.2$. The largest value of $f$ is a little below $\pi r_1^2$.
:::

## Two areas that agree

The lower bound needs a symplectic map from a disc onto a region of another shape. In dimension $2$ a symplectic map is a map that keeps the area and the orientation, and the next lemma gives such maps for the regions between two graphs.

::: lemma lem:hofr-graph-region (Regions between graphs) {lean="none: Mathlib has no symplectic embeddings"}
Let $J$ be an open interval, and let $f_1 < f_2$ be smooth functions on $J$ with $\int_J (f_2 - f_1) = A < \infty$. Let $V = \{ (t, s) : t \in J,\ f_1(t) < s < f_2(t) \}$. Then $V$ and the open disc of the area $A$ are symplectomorphic for the form $dt \wedge ds$.
:::

::: proof
Let $\alpha$ be the left end of $J$, possibly $-\infty$. The map
$$ \Lambda(t, s) = \Bigl( \int_\alpha^t (f_2 - f_1) ,\ \frac{s - f_1(t)}{f_2(t) - f_1(t)} \Bigr) $$ {#eq:hofr-region-map}
is a smooth bijection of $V$ onto the rectangle $(0, A) \times (0, 1)$. Its first component $u$ has $du = (f_2 - f_1)\,dt$. Its second component $v$ has $dv = ds/(f_2 - f_1) + g\,dt$ for some function $g$. So $du \wedge dv = dt \wedge ds$. The inverse is smooth, because the derivative is invertible. The open disc of the area $A$ and the center $0$ is the region between $-\sqrt{\rho^2 - t^2}$ and $\sqrt{\rho^2 - t^2}$ on $(-\rho, \rho)$, with $\pi\rho^2 = A$. So both $V$ and the disc are symplectomorphic to the rectangle.
:::

## The energy capacity inequality

::: theorem thm:hofr-energy-capacity (Energy capacity inequality) {lean="none: Mathlib has no flows of time-dependent fields on manifolds"}
For each $A \subseteq \mathbb{R}^{2n}$ we have $w_G(A) \le 2e(A)$.
:::

::: proof
We may assume $e(A) < \infty$. Let $\varphi \in \operatorname{Ham}(\mathbb{R}^{2n})$ displace $A$, let $\psi \colon U \to \mathbb{R}^{2n}$ be a symplectic embedding with $\psi(B^{2n}(r)) \subseteq A$, and let $\delta > 0$. We show $\pi r^2 \le 2\lVert \varphi \rVert + 4\delta$. This gives the theorem.

*Step 1: the region.* Take $K$ from @lem:hofr-flat-time, and extend it by $0$ to all $t \in \mathbb{R}$. Then $K$ is smooth on $\mathbb{R} \times \mathbb{R}^{2n}$, its flow $\varphi^t$ is defined for all $t$, $\varphi^t = \mathrm{id}$ for $t \le 0$ and $\varphi^t = \varphi$ for $t \ge 1$. Let $\Delta = \lVert \varphi \rVert + 2\delta$, and let $\delta' = \frac{\delta}{6}$. There is $t_0 > 0$ with $K_t = 0$ for $t \le t_0$ and $t \ge 1 - t_0$. Let $M(t) = \max K_t \ge 0$ and $m(t) = \min K_t \le 0$. These functions are continuous, and they are $0$ outside $[t_0, 1 - t_0]$.

By @thm:weierstrass-approximation there are polynomials $p_1$ and $p_2$ with $M + \delta' < p_1 < M + 3\delta'$ and $-m + \delta' < p_2 < -m + 3\delta'$ on $[0, 1]$. Let $\sigma$ be a smooth function on $\mathbb{R}$ with values in $[0, 1]$, $\sigma = 1$ on $[t_0, 1 - t_0]$, and $\sigma = 0$ for $t \le \frac{t_0}{2}$ and $t \ge 1 - \frac{t_0}{2}$. Let $a = \sigma p_1$ and $b = -\sigma p_2$, both continued by $0$. Then $a$ and $b$ are smooth, and
$$ b \le m \le 0 \le M \le a , \qquad a - b < M - m + 6\delta' < \lVert \varphi \rVert + \delta + \delta = \Delta . $$ {#eq:hofr-envelope}
Here $M - m = \operatorname{osc} K_t < \lVert \varphi \rVert + \delta$ by @lem:hofr-flat-time. Let $I = \int_0^1 (a - b) \, dt < \Delta$.

If $\pi r^2 \le 2\Delta$, there is nothing to prove. Otherwise let $T = (\pi r^2 + I - \Delta)/(2\Delta) > 0$, and let
$$ V = \{ (t, s) : -T < t < 1 + T,\ a(t) < s < \Delta + b(t) \} . $$ {#eq:hofr-fold-region}
Its area is $(1 + 2T)\Delta - I = \pi r^2$. By @lem:hofr-graph-region there is a symplectomorphism $\beta$ of the disc $D(r)$ of the radius $r$ onto $V$.

*Step 2: the suspension.* On $\mathbb{R}^{2n} \times \mathbb{R}^2$ with the form $\omega_0 + dt \wedge ds$ let
$$ \Phi(w, t, s) = \bigl( \varphi^t(w),\ t,\ s - K_t(\varphi^t(w)) \bigr) . $$ {#eq:hofr-suspension}
The map $\Phi$ is a diffeomorphism, with the inverse $(y, t, s) \mapsto ((\varphi^t)^{-1}(y), t, s + K_t(y))$. We check that it is symplectic. Let $y = \varphi^t(w)$. The differential of the first component is $d\varphi^t(dw) + X_{K_t}(y)\,dt$, by @eq:hflw-time-flow. The form $\omega_0$ pulls back to
$$ \omega_0 + \omega_0\bigl( d\varphi^t(\cdot), X_{K_t} \bigr) \wedge dt = \omega_0 - d_w(K_t \circ \varphi^t) \wedge dt . $$ {#eq:hofr-suspension-pullback}
Here $d_w$ is the differential in the variable $w$ only, and we used $(\varphi^t)^*\omega_0 = \omega_0$ and $i_{X_{K_t}}\omega_0 = dK_t$. The last component has $ds - d_w(K_t \circ \varphi^t) - (\partial_t(K_t \circ \varphi^t))\,dt$. So $dt \wedge ds$ pulls back to $dt \wedge ds - dt \wedge d_w(K_t \circ \varphi^t)$. The two extra terms cancel. With a plus sign in @eq:hofr-suspension the two terms would add, and $\Phi$ would not be symplectic.

Let $(w, t, s) \in \psi(B^{2n}(r)) \times V$, and let $s' = s - K_t(\varphi^t(w))$. Since $m(t) \le K_t \le M(t)$, the bounds @eq:hofr-envelope give $0 < s' < \Delta$.

*Step 3: the wrap.* Let $\ell = 1 + T$, and on the strip $\mathbb{R} \times (0, \Delta)$ let
$$ \Theta(t, s) = \sqrt{\ell(\Delta - s)/\pi}\; e^{2\pi i t/\ell} . $$ {#eq:hofr-wrap}
In polar coordinates $(\rho, \theta)$ we have $\pi\rho^2 = \ell(\Delta - s)$ and $\theta = 2\pi t/\ell$. So $\Theta$ pulls back the form $\rho\,d\rho \wedge d\theta = \frac{1}{2\pi}\,d(\pi\rho^2) \wedge d\theta$ to $\frac{1}{2\pi}(-\ell\,ds) \wedge (2\pi/\ell)\,dt = dt \wedge ds$. Its image lies in the open disc of the area $\ell\Delta$. It is a local symplectomorphism, and $\Theta(t, s) = \Theta(t', s')$ exactly if $s = s'$ and $t - t'$ is a multiple of $\ell$.

*Step 4: the embedding.* Let $\Gamma = (\mathrm{id} \times \Theta) \circ \Phi \circ (\psi \times \beta)$ on $B^{2n}(r) \times D(r)$, which contains the ball $B^{2n+2}(r)$. It is a composition of symplectic maps. It is injective. Let two points have the same image. Their images under $\Phi \circ (\psi \times \beta)$ are $(y, t, s')$ and $(y, t', s')$ with $t' - t$ a multiple of $\ell$. Both $t$ and $t'$ lie in $(-T, 1 + T)$, an interval of the length $1 + 2T < 2\ell$. If $t \ne t'$, we may assume $t' = t + \ell$. Then $t < 1 + T - \ell = 0$ and $t' > -T + \ell = 1$. Hence $y = \varphi^t(w) = w \in A$ and $y = \varphi^{t'}(w') = \varphi(w') \in \varphi(A)$. This is impossible, because $\varphi$ displaces $A$. So $t = t'$, and the injectivity of $\Phi$, $\psi$ and $\beta$ gives that the two points agree.

So $\Gamma$ embeds $B^{2n+2}(r)$ into $\mathbb{R}^{2n} \times \{\pi|\zeta|^2 < \ell\Delta\}$. After a permutation of the coordinate pairs, this set is a cylinder $Z(R)$ with $\pi R^2 = \ell\Delta$. By @thm:nsqz-gromov in dimension $2n + 2$,
$$ \pi r^2 \le \ell\Delta = \Delta + T\Delta = \tfrac12(\pi r^2 + I + \Delta) . $$ {#eq:hofr-energy-end}
So $\pi r^2 \le I + \Delta < 2\Delta = 2\lVert \varphi \rVert + 4\delta$.
:::

@fig:hofr-fold shows Steps 1 and 3 for a small $T$. The ends of the region overlap after the wrap. Over the left end the maps are the identity, and over the right end they are $\varphi$. Since $\varphi$ moves $A$ off itself, the two layers do not meet.

::: figure fig:hofr-fold {fig=g16-hofr-fold width=0.95}
(a) The region $V$ between the graphs of $a$ and $\Delta + b$ for $-T < t < 1 + T$, with dashed vertical lines at $t = 0$ and $t = 1$. Outside $[0, 1]$ the region is the strip $0 < s < \Delta$. (b) Its image under the wrap $\Theta$. The line $s = 0$ goes to the dashed circle. The image lies between the outer curve and the inner loop. The two ends of the region overlap in the gray sector.
:::

The proof is due to Lalonde and McDuff, who used it on all symplectic manifolds [@lalondemcduff1995]. Our version uses Gromov's theorem in $\mathbb{R}^{2n+2}$, so it works only in $\mathbb{R}^{2n}$. The idea is that a displacing map, run as a flow, lets a region of the extra plane overlap itself. So the region fits over a smaller disc. The energy bounds the area of this disc, and Gromov's theorem forbids an area below $\pi r^2$. A symplectic embedding that places two parts of a fibered set over one part of the base, with disjoint fibers, is called **symplectic folding**.

## The Hofer metric is a metric

::: corollary cor:hofr-nondegenerate (Nondegeneracy) {lean="none: Mathlib has no flows of time-dependent fields on manifolds"}
Let $\varphi \in \operatorname{Ham}(\mathbb{R}^{2n})$ with $\varphi \ne \mathrm{id}$. Then $\lVert \varphi \rVert > 0$. So the Hofer distance is a metric on $\operatorname{Ham}(\mathbb{R}^{2n})$, and it is invariant under left and right products.
:::

::: proof
Let $\varphi(x) \ne x$. By continuity there is $\rho > 0$ such that the ball $B$ with the center $x$ and the radius $\rho$ has $\varphi(B) \cap B = \emptyset$. A translation takes $B^{2n}(\rho)$ onto $B$, so $w_G(B) \ge \pi\rho^2$. By @thm:hofr-energy-capacity, $\pi\rho^2 \le 2e(B) \le 2\lVert \varphi \rVert$. The rest is @cor:hofr-bi-invariant.
:::

For the ball the two bounds give $\frac12\pi r^2 \le e(B^{2n}(r)) \le \pi r^2$. In $\mathbb{R}^{2n}$ the factor $2$ is not needed: Hofer proved $w_G(A) \le e(A)$, so that $e(B^{2n}(r)) = \pi r^2$ [@hofer1990]. For a closed symplectic manifold $M$, Usher proved the sharp inequality $c_{HZ}(A) \le e(A)$ for all open sets $A \subseteq M$, with $e$ defined in $M$ [@usher2010]. Lalonde and McDuff proved that the Hofer distance is a metric on $\operatorname{Ham}(M)$ for all symplectic manifolds $M$ [@lalondemcduff1995]. Our proof does not reach these results.

The energy measures the cost of a motion, and Chapter 2 said that this chapter would measure it. For a ball the answer is the capacity, up to the factor $2$ of our proof.

::: check chk:hofr-energy
1. Compute $e(\lambda A)$ in terms of $e(A)$ for $\lambda > 0$.
2. In the proof of @prop:hofr-displace-ball, which points of the disc of radius $1$ move the farthest, and by how much, if $\eta$ is small?
3. In Step 4, why is $1 + 2T < 2\ell$ needed?
:::
