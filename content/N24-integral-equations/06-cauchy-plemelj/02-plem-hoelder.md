---
title: Hölder functions on a curve
---

## The curve

In this chapter $\Gamma$ is a closed curve of class $C^2$. This is the trace of a function $\gamma \colon \mathbb{R} \to \mathbb{C}$ of class $C^2$ with the period $2\pi$, with $\gamma'(s) \ne 0$ for all $s$, and one to one on $[0, 2\pi)$. By the Jordan curve theorem (@thm:jordan-curve) the complement of $\Gamma$ consists of two connected open sets. We call the inside $D$; it is bounded. The outside is the other one. The curve $\Gamma$ is the boundary of each of them. A point of $\Gamma$ is called $t$ or $\tau$, and $s$ or $\sigma$ is its parameter.

Multiplication by $i$ turns a vector to the left by a right angle. So the point
$$ z_\rho(s) = \gamma(s) + i\rho \, \gamma'(s) $$ {#eq:plem-normal-point}
lies on the normal at $\gamma(s)$. It is to the left of the curve for $\rho > 0$ and to the right for $\rho < 0$ (@fig:plem-sides). The next lemma compares chords with differences of the parameter, and it says that all points near $\Gamma$ have the form @eq:plem-normal-point.

::: lemma lem:plem-chord-arc (Arc and chord) {lean="none: the library has no closed curves of class C2 and no Jordan curve theorem"}
There are numbers $0 < c \le 1 \le A$ and $\rho_0 > 0$ with the following properties.

1. $c \, |\sigma - s| \le |\gamma(\sigma) - \gamma(s)| \le A \, |\sigma - s|$ if $|\sigma - s| \le \frac{3\pi}{2}$.
2. $|\gamma(\sigma) - z_\rho(s)| \ge c \, (|\sigma - s| + |\rho|)$ if $|\sigma - s| \le \frac{3\pi}{2}$ and $|\rho| \le \rho_0$.
3. Let $z$ have a distance of at most $c\rho_0$ from $\Gamma$, and let $\gamma(s)$ be a point of $\Gamma$ nearest to $z$. Then $z = z_\rho(s)$ with $|\rho| \le \rho_0$.
4. For one of the two directions of $\gamma$ we have $z_\rho(s) \in D$ for $0 < \rho \le \rho_0$ and all $s$, and $z_\rho(s)$ is in the outside for $-\rho_0 \le \rho < 0$.
:::

::: proof
*Part 1.* For $u = \sigma - s$ we have $\gamma(s + u) - \gamma(s) = u \, q(s, u)$ with $q(s, u) = \int_0^1 \gamma'(s + \theta u) \, d\theta$. The function $q$ is continuous, and it has the period $2\pi$ in $s$. It is not 0 for $0 < |u| \le \frac{3\pi}{2}$, because $\gamma(s + u) \ne \gamma(s)$ for these $u$. It is not 0 for $u = 0$, because $q(s, 0) = \gamma'(s)$. So $|q|$ has a positive minimum $m$ and a finite maximum for $|u| \le \frac{3\pi}{2}$.

*Part 2.* Let $K = \max |\gamma''|$. Taylor's formula gives
$$ \gamma(\sigma) - z_\rho(s) = \gamma'(s)(u - i\rho) + r u^2 , \qquad |r| \le \tfrac K2 . $$ {#eq:plem-taylor}
Let $u_0 = \frac{m}{K + 1}$. If $|u| \le u_0$, then $|r u^2| \le \frac m2 |u| \le \frac m2 |u - i\rho|$. Since $|\gamma'(s)| \ge m$, the modulus of @eq:plem-taylor is at least $\frac m2 |u - i\rho| \ge \frac m4 (|u| + |\rho|)$. If $u_0 \le |u| \le \frac{3\pi}{2}$, then part 1 gives $|\gamma(\sigma) - z_\rho(s)| \ge m u_0 - |\rho| \max |\gamma'|$. This is at least $\frac12 m u_0$ if $|\rho| \le \rho_0 = \frac{m u_0}{2 \max |\gamma'|}$, while $|u| + |\rho| \le \frac{3\pi}{2} + \rho_0$. So the bound holds with a small $c$ in both cases. We make $c$ so small that also $c \le 1$ and $c \le m$, and $A \ge 1$ so large that part 1 holds.

*Part 3.* The function $\sigma \mapsto |\gamma(\sigma) - z|^2$ has a minimum at $s$, so its derivative $2 \operatorname{Re} \big( \overline{\gamma'(s)} (\gamma(s) - z) \big)$ is 0. Hence $z - \gamma(s) = i\rho \gamma'(s)$ with a real $\rho$, and $|\rho| = \frac{|z - \gamma(s)|}{|\gamma'(s)|} \le \frac{c\rho_0}{m} \le \rho_0$.

*Part 4.* Each point of $\Gamma$ is $\gamma(\sigma)$ with $|\sigma - s| \le \pi$. So by part 2 the point $z_\rho(s)$ is not on $\Gamma$ if $0 < |\rho| \le \rho_0$. The points with $0 < \rho \le \rho_0$ form a connected set, the image of a strip, so this set is in $D$ or in the outside. The same holds for the points with $-\rho_0 \le \rho < 0$. Since $\Gamma$ is the boundary of $D$ and of the outside, there are points of both as close to $\Gamma$ as we like, and by part 3 they belong to our two sets. So one of the two sets is in $D$ and the other in the outside. If we run through $\Gamma$ in the other direction, $\gamma'$ changes its sign, and the two sets change their places.
:::

From now on we choose the direction of part 4: *the inside $D$ is on the left of $\Gamma$*. This is the positive direction. It is also the choice of Chapter 5 (@lem:layr-tube), where the inside is called $\Omega$, and the normal $n$ that points out of $D$ is on the right.

::: figure fig:plem-sides {fig=n24-plem-sides width=0.72}
A closed curve with its direction. The inside $D$ is on the left. Points $z_\rho(s)$ on a normal come near the same point $t$ from both sides.
:::

For $\rho \ne 0$ the function $\frac{1}{\gamma(\sigma) - z_\rho(s)}$ is large near $\sigma = s$. The next lemma says that up to a bounded error it behaves as if the curve were a line. We use it several times.

::: lemma lem:plem-comparison (Comparison with a line) {lean="none: a lemma of this chapter on curves of class C2"}
There is a number $M$ such that
$$ \left| \frac{\gamma'(\sigma)}{\gamma(\sigma) - z_\rho(s)} - \frac{1}{\sigma - s - i\rho} \right| \le M $$ {#eq:plem-comparison}
for $|\sigma - s| \le \frac{3\pi}{2}$ and $|\rho| \le \rho_0$, except for $\sigma = s$, $\rho = 0$.
:::

::: proof
Put $u = \sigma - s$ and $\gamma'(\sigma) = \gamma'(s) + r_1 u$, where $|r_1| \le K = \max |\gamma''|$. With @eq:plem-taylor the difference is
$$ \frac{(\gamma'(s) + r_1 u)(u - i\rho) - \gamma'(s)(u - i\rho) - r u^2}{(\gamma(\sigma) - z_\rho(s))(u - i\rho)} = \frac{r_1 u (u - i\rho) - r u^2}{(\gamma(\sigma) - z_\rho(s))(u - i\rho)} . $$
Since $|u| \le |u - i\rho|$, the numerator is at most $\frac{3K}{2} |u| \, |u - i\rho|$. By part 2 of @lem:plem-chord-arc the denominator is at least $c \, |u| \, |u - i\rho|$. So $M = \frac{3K}{2c}$ is enough.
:::

## The class $C^\alpha(\Gamma)$

::: definition def:plem-hoelder (Hölder functions on a curve) {lean="none: Mathlib has HolderWith, but no normed space of these functions on a curve"}
Let $0 < \alpha \le 1$. A function $\varphi \colon \Gamma \to \mathbb{C}$ is in $C^\alpha(\Gamma)$ if
$$ \lVert \varphi \rVert_\alpha = \sup_{t} |\varphi(t)| + \sup_{t \ne \tau} \frac{|\varphi(t) - \varphi(\tau)|}{|t - \tau|^\alpha} < \infty . $$ {#eq:plem-hoelder-norm}
:::

So these are the [[holder-continuous|Hölder continuous]] functions on $\Gamma$. For $\alpha = 1$ they are the Lipschitz functions. Note that $C^1(\Gamma)$ is here the class of Lipschitz functions, and not the class of functions with a continuous derivative. We note four facts.

- By @lem:plem-chord-arc, $\varphi \in C^\alpha(\Gamma)$ holds exactly when $f(s) = \varphi(\gamma(s))$ satisfies $|f(s) - f(\sigma)| \le B \, |s - \sigma|^\alpha$ for some $B$. The smallest such $B$ and $\sup |f|$ together give a norm that is equivalent to $\lVert \varphi \rVert_\alpha$. In particular, a function with a continuous derivative $f'$ is in $C^1(\Gamma)$.
- It is enough to check the condition for $|t - \tau| \le \delta$ with some $\delta > 0$, if $\varphi$ is bounded. For $|t - \tau| > \delta$ the quotient is at most $2 \delta^{-\alpha} \sup |\varphi|$.
- If $\alpha < \beta$, then $C^\beta(\Gamma) \subseteq C^\alpha(\Gamma)$, since $|t - \tau|^\beta \le A' |t - \tau|^\alpha$ with a number $A'$ that depends on the diameter of $\Gamma$.
- $\lVert \varphi\psi \rVert_\alpha \le \lVert \varphi \rVert_\alpha \lVert \psi \rVert_\alpha$. A Cauchy sequence for the norm converges uniformly, and its limit is in $C^\alpha(\Gamma)$, so $C^\alpha(\Gamma)$ is a Banach space.

## Kernels with a weak singularity

An operator whose kernel is less singular than $\frac{1}{\tau - t}$ makes functions smoother. We measure this in the classes $C^\mu(\Gamma)$. The integral $\int_\Gamma k(t, \tau) \, |d\tau|$ is $\int_0^{2\pi} k(t, \gamma(\sigma)) \, |\gamma'(\sigma)| \, d\sigma$, and $L^\infty(\Gamma)$ is the space of bounded measurable functions on $\Gamma$.

::: proposition prop:plem-weak-kernel (A weak singularity gives Hölder functions) {lean="none: the library has no integral operators with weakly singular kernels"}
Let $k(t, \tau)$ be measurable on $\Gamma \times \Gamma$, and let $0 \le \beta < 1$, $0 < \lambda \le 1$ and $M$ be such that
$$ |k(t, \tau)| \le \frac{M}{|t - \tau|^\beta} , \qquad |k(t, \tau) - k(t', \tau)| \le M \, \frac{|t - t'|^\lambda}{|t - \tau|^{\beta + \lambda}} \quad \text{if } |t - \tau| \ge 2 |t - t'| > 0 . $$ {#eq:plem-weak-kernel}
Then $(K\varphi)(t) = \int_\Gamma k(t, \tau) \varphi(\tau) \, d\tau$ defines a bounded operator from $L^\infty(\Gamma)$ to $C^\mu(\Gamma)$ for

- $\mu = \min(\lambda, 1 - \beta)$ if $\lambda \ne 1 - \beta$;
- each $\mu < \lambda$ if $\lambda = 1 - \beta$.

If $s \mapsto k(\gamma(s), \tau)$ is differentiable for $\gamma(s) \ne \tau$ and its derivative has a modulus of at most $M' \, |\gamma(s) - \tau|^{-\beta - 1}$, then the second bound holds with $\lambda = 1$ and some $M$.
:::

::: proof
Let $B$ be a number that depends only on $\Gamma$, $\beta$, $\lambda$ and $M$, and may be another one at each place. By @lem:plem-chord-arc
$$ \int_{|\tau - t| < r} \frac{|d\tau|}{|\tau - t|^\beta} \le B r^{1 - \beta} , \qquad \int_{|\tau - t| \ge r} \frac{|d\tau|}{|\tau - t|^{\beta + \lambda}} \le B \cdot \begin{cases} 1 & \text{if } \beta + \lambda < 1 , \\ 1 + |\log r| & \text{if } \beta + \lambda = 1 , \\ r^{1 - \beta - \lambda} & \text{if } \beta + \lambda > 1 , \end{cases} $$ {#eq:plem-zones}
for $0 < r \le 1$, because in the parameter these are integrals of powers of $|\sigma - s|$. The first bound also holds with the whole curve in place of $|\tau - t| < r$ and $B$ on the right. So $\sup |K\varphi| \le B \sup |\varphi|$.

Now let $\delta = |t - t'| \le \frac13$, and suppose that $|\varphi| \le 1$. We split $\Gamma$ into the part with $|\tau - t| < 2\delta$ and the rest. On the first part also $|\tau - t'| < 3\delta$, so the integrals of $|k(t, \tau)|$ and of $|k(t', \tau)|$ over it are at most $B \delta^{1 - \beta}$. On the rest we use the second bound in @eq:plem-weak-kernel. It gives $M \delta^\lambda$ times the second integral in @eq:plem-zones with $r = 2\delta$. Together
$$ |K\varphi(t) - K\varphi(t')| \le B \, \big( \delta^{1 - \beta} + \delta^\lambda \, h(\delta) \big) , $$
where $h(\delta)$ is $1$, $1 + |\log 2\delta|$ or $\delta^{1 - \beta - \lambda}$ in the three cases. In the first case this is at most $B\delta^\lambda$, and in the third case at most $B\delta^{1 - \beta}$. In the second case $\delta^\lambda (1 + |\log 2\delta|) \le B \delta^\mu$ for each $\mu < \lambda$, with a number $B$ that depends on $\mu$.

For the last statement let $\delta = |t - t'|$ and $|t - \tau| \ge 2\delta$. Each point $t''$ on the short arc between $t = \gamma(s)$ and $t' = \gamma(s')$ has $|t - t''| \le A \, |s - s'| \le \frac Ac \, \delta$. If $|t - \tau| \ge \frac{2A}{c} \, \delta$, then $|t'' - \tau| \ge \frac12 |t - \tau|$ on the arc, and the mean value inequality gives the bound. If $2\delta \le |t - \tau| < \frac{2A}{c} \, \delta$, then $|k(t, \tau)| + |k(t', \tau)| \le \frac{3M}{|t - \tau|^\beta} \le \frac{6AM}{c} \, \frac{\delta}{|t - \tau|^{\beta + 1}}$.
:::

The [[weakly-singular-kernel|kernels with a weak singularity]] of @def:fdet-weak satisfy the first bound of @eq:plem-weak-kernel. The logarithm $k(t, \tau) = \log |t - \tau|$ satisfies both bounds with $\lambda = 1$ and each $\beta > 0$. So it gives functions in $C^\mu(\Gamma)$ for each $\mu < 1$.

::: example ex:plem-commutator (A quotient of differences)
Let $b \in C^\alpha(\Gamma)$ with $0 < \alpha < 1$, and $k(t, \tau) = \frac{b(\tau) - b(t)}{\tau - t}$. Then $|k(t, \tau)| \le \lVert b \rVert_\alpha |\tau - t|^{\alpha - 1}$, so $\beta = 1 - \alpha$. For two points $t$, $t'$
$$ k(t, \tau) - k(t', \tau) = \frac{b(t') - b(t)}{\tau - t} + (b(\tau) - b(t')) \, \frac{t - t'}{(\tau - t)(\tau - t')} . $$ {#eq:plem-commutator}
Let $|\tau - t| \ge 2 |t - t'|$. Then $\frac12 |\tau - t| \le |\tau - t'| \le \frac32 |\tau - t|$. The first term is at most $\lVert b \rVert_\alpha \frac{|t - t'|^\alpha}{|\tau - t|}$. The second one is at most $B \, \frac{|t - t'|}{|\tau - t|^{2 - \alpha}}$, and this is at most $B \, \frac{|t - t'|^\alpha}{|\tau - t|}$. So the second bound of @eq:plem-weak-kernel holds with $\lambda = \alpha = 1 - \beta$. By @prop:plem-weak-kernel the operator $K$ maps bounded functions to $C^\mu(\Gamma)$ for each $\mu < \alpha$. Chapter 7 needs this kernel.
:::

::: check chk:plem-hoelder
1. Let $\Gamma$ be the unit circle. What are the best constants in part 1 of @lem:plem-chord-arc if we use it only for $|\sigma - s| \le \pi$?
2. Is $\varphi(t) = |t - 1|^{1/2}$ on the unit circle in $C^{1/2}(\Gamma)$? Is it in $C^\alpha(\Gamma)$ for some $\alpha > \frac12$?
3. Why does part 1 of the lemma fail for a curve in the form of an 8?
:::
