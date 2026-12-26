---
title: "Planar Brownian motion and analytic functions"
---

Identify $\mathbb{R}^2$ with $\mathbb{C}$. For a Brownian motion $(B^1, B^2)$ in $\mathbb{R}^2$ and $z_0 \in \mathbb{C}$, the process $Z_t = z_0 + B^1_t + i B^2_t$ is a **complex Brownian motion** from $z_0$. Its real and imaginary parts are independent real Brownian motions, so $\langle \operatorname{Re} Z \rangle_t = \langle \operatorname{Im} Z \rangle_t = t$ and $\langle \operatorname{Re} Z, \operatorname{Im} Z \rangle = 0$. By @thm:bdg-levy, a pair of continuous local martingales with these three brackets is a complex Brownian motion.

Let $f$ be an [[analytic-function|analytic function]] on $\mathbb{C}$, with $u = \operatorname{Re} f$ and $v = \operatorname{Im} f$. Then $u$ and $v$ are harmonic, and the Cauchy-Riemann equations $\partial_1 u = \partial_2 v$, $\partial_2 u = -\partial_1 v$ hold, with $f' = \partial_1 u + i \, \partial_1 v$ and $\lvert f' \rvert^2 = (\partial_1 u)^2 + (\partial_2 u)^2$. These identities turn @thm:bdg-dds into a statement about $f(Z)$.

::: theorem thm:bdg-conformal (Conformal invariance)
Let $f$ be a nonconstant analytic function on $\mathbb{C}$, let $Z$ be a complex Brownian motion from $z_0$, and put
$$ A_t = \int_0^t \lvert f'(Z_s) \rvert^2 \, ds . $$ {#eq:bdg-conformal-clock}
Then $A_\infty = \infty$ almost surely, and there is a complex Brownian motion $W$ from $f(z_0)$ such that $f(Z_t) = W_{A_t}$ for all $t \ge 0$, almost surely.
:::

::: proof
By @prop:itof-harmonic and @thm:itof-ito, $X = u(Z)$ and $Y = v(Z)$ are continuous local martingales, with
$$ X_t = u(z_0) + \int_0^t \partial_1 u(Z_s) \, dB^1_s + \int_0^t \partial_2 u(Z_s) \, dB^2_s , \qquad Y_t = v(z_0) + \int_0^t \partial_1 v(Z_s) \, dB^1_s + \int_0^t \partial_2 v(Z_s) \, dB^2_s . $$
By @prop:itoi-stopping and the Cauchy-Riemann equations,
$$ \langle X \rangle_t = \int_0^t \bigl( (\partial_1 u)^2 + (\partial_2 u)^2 \bigr)(Z_s) \, ds = A_t = \langle Y \rangle_t , \qquad \langle X, Y \rangle_t = \int_0^t \bigl( \partial_1 u \, \partial_1 v + \partial_2 u \, \partial_2 v \bigr)(Z_s) \, ds = 0 . $$

Next, $A_\infty = \infty$. Since $f'$ is analytic and not $0$, there are a disc $D$ of radius $r$ and a $c > 0$ with $\lvert f' \rvert \ge c$ on $D$. Let $D'$ be the disc with the same center and radius $r/2$. Let $\rho_1$ be the first time in $D'$, let $\eta_1$ be the first time after $\rho_1$ outside $D$, let $\rho_2$ be the first time after $\eta_1$ in $D'$, and so on. These times are finite, since $Z$ visits $D'$ at arbitrarily large times (@prop:ctm-recurrence). For $k \ge 2$, the point $Z_{\rho_k}$ lies on the circle of radius $r/2$ about the center of $D$. By the strong Markov property (@thm:ctm-strong-markov) and the rotation invariance of @prop:bmc-rotation, the durations $\eta_k - \rho_k$ for $k \ge 2$ are independent, each with the law of the exit time of $D$ from a point of that circle. They are positive, so their sum is infinite almost surely. The path spends these durations in $D$, so $A_\infty \ge c^2 \sum_{k \ge 2} (\eta_k - \rho_k) = \infty$.

Part 3 of @thm:bdg-dds, applied to $X - X_0$ and $Y - Y_0$, gives a Brownian motion $(W^1, W^2)$ in $\mathbb{R}^2$ with $X_t - X_0 = W^1_{A_t}$ and $Y_t - Y_0 = W^2_{A_t}$. Put $W = f(z_0) + W^1 + i W^2$.
:::

This is the **conformal invariance of Brownian motion**: an analytic map sends the path of a complex Brownian motion to the path of another one, run with the clock @eq:bdg-conformal-clock. The clock is fast where $\lvert f' \rvert$ is large, where $f$ stretches the plane. In complex notation, Itô's formula reads $f(Z_t) = f(z_0) + \int_0^t f'(Z_s) \, dZ_s$, with no second order term, because $\Delta u = \Delta v = 0$. For $f$ analytic on an open set $U$, the same computation gives the brackets up to the exit time $T$ of $U$, but the clock $A_T$ may be finite. Then the construction of @exr:bdg-finite-clock for two martingales replaces part 3 of @thm:bdg-dds, and $f(Z_{t \wedge T}) = W_{A_{t \wedge T}}$ for a complex Brownian motion $W$ from $f(z_0)$. @exr:bdg-cauchy-map carries this out.

::: example ex:bdg-winding (Planar Brownian motion winds around 0)
Take $f = \exp$ and $z_0 = 0$, so $A_t = \int_0^t e^{2 B^1_s} \, ds$ is continuous and strictly increasing. By @thm:bdg-conformal, $e^{Z_t} = W_{A_t}$ for a complex Brownian motion $W$ from $1$. So $W_s = e^{Z_{\alpha_s}}$, where $\alpha$ is the continuous inverse of $A$, and $\theta_s = B^2_{\alpha_s}$ is a continuous argument of $W_s$: $W_s = \lvert W_s \rvert e^{i \theta_s}$. As $s \to \infty$, $\alpha_s \to \infty$, and $B^2$ has $\limsup_t B^2_t = \infty$ and $\liminf_t B^2_t = -\infty$. So $\theta$ takes every real value: the path of $W$ turns around $0$ infinitely often in each direction. This is a statement about the law of the path, so it holds for every complex Brownian motion from $1$. It also shows again that $W$ never hits $0$ (@prop:ctm-recurrence), since $e^{Z}$ never vanishes. @fig:bdg-conformal shows a path and its image.
:::

::: figure fig:bdg-conformal {fig=p6-bdg-conformal width=0.95}
(a) A path of a complex Brownian motion $Z$ from $0$ on $[0, 4]$, with the horizontal lines $\operatorname{Im} z = \pm \pi$ (dashed). (b) Its image $e^{Z}$, a time-changed complex Brownian motion from $1$. Each time $\operatorname{Im} Z$ grows by $2 \pi$, the image turns once around $0$.
:::

The same theorem computes where a complex Brownian motion leaves a half plane.

::: proposition prop:bdg-cauchy-exit (Exit from the upper half plane)
Let $Z$ be a complex Brownian motion from $i$, and let $\sigma = \inf\{t : \operatorname{Im} Z_t = 0\}$. Then $\sigma < \infty$ almost surely, and $\operatorname{Re} Z_\sigma$ has the standard [[cauchy-distribution|Cauchy distribution]], with the density $\frac{1}{\pi (1 + x^2)}$.
:::

::: proof
The process $\operatorname{Im} Z$ is a real Brownian motion from $1$, and it hits $0$ almost surely by @prop:ctm-recurrence; so $\sigma < \infty$. Let $u \ge 0$ and $g(z) = e^{i u z}$. On the closed upper half plane $\lvert g(z) \rvert = e^{-u \operatorname{Im} z} \le 1$. The real and imaginary parts of $g$ are harmonic, so by @prop:itof-harmonic the parts of $g(Z_{t \wedge \sigma})$ are continuous local martingales, bounded by $1$, hence martingales (@prop:qvs-supermartingale). So $\mathbb{E} \, g(Z_{t \wedge \sigma}) = g(i) = e^{-u}$. As $t \to \infty$, $g(Z_{t \wedge \sigma}) \to g(Z_\sigma) = e^{i u \operatorname{Re} Z_\sigma}$, and bounded convergence gives $\mathbb{E} \, e^{i u \operatorname{Re} Z_\sigma} = e^{-u}$. For $u < 0$ take complex conjugates. So $\operatorname{Re} Z_\sigma$ has the characteristic function $e^{-\lvert u \rvert}$ of the standard Cauchy law (@prop:chf-table), and @thm:chf-uniqueness ends the proof.
:::

From $x_0 + i y_0$ with $y_0 > 0$, translation and scaling (@thm:brown-invariance) give the exit point $x_0 + y_0 C$, with $C$ standard Cauchy. @exr:bdg-cauchy-map derives the law from the proof of @thm:bdg-conformal instead, with the map $z \mapsto (z - i)/(z + i)$ of the half plane onto the unit disc.

::: example ex:bdg-cauchy-half (The exit point lies in [-1, 1] with probability 1/2)
By @prop:bdg-cauchy-exit, $\mathbb{P}(\lvert \operatorname{Re} Z_\sigma \rvert \le 1) = \frac{2}{\pi} \arctan 1 = \frac12$ and $\mathbb{P}(\lvert \operatorname{Re} Z_\sigma \rvert \le 3) = \frac{2}{\pi} \arctan 3 = 0.7952$. The walk of @alg:bdg-half-plane with $100000$ walks from $i$ and $\varepsilon = 10^{-9}$ gives $0.4990$ with the standard error $0.0016$, and $0.7931$ with the standard error $0.0013$. @fig:bdg-cauchy compares the exit points with the Cauchy density. The law has no mean: half of the exit points lie outside $[-1, 1]$, and about one in $16$ lies outside $[-10, 10]$.
:::

::: figure fig:bdg-cauchy {fig=p6-bdg-cauchy width=0.75}
The histogram of the exit points in $[-5, 5]$ of @ex:bdg-cauchy-half, scaled so that the bars of the whole sample have area $1$, and the standard Cauchy density (dashed).
:::

::: algorithm alg:bdg-half-plane (Walk on spheres in the half plane)
The function `HalfPlaneExit` runs a walk from $x + i y$. From a point at the height $y$, the path leaves the disc of radius $y$ around the point at a uniform point of the circle, by rotation invariance (@prop:bmc-rotation) and the strong Markov property. The walk jumps to that point and stops below the height $\varepsilon$.

```go file=examples/P6/maxima/maxima.go region=sphere
for y >= eps {
    a := 2 * math.Pi * s.Uniform() // a uniform point of the circle
    x += y * math.Cos(a)
    y += y * math.Sin(a)
}
```
:::

::: check chk:bdg-conformal
1. For $f(z) = z^2$ and $Z$ from $1$, what is the clock $A_t$? Is it strictly increasing?
2. From $2 + 3i$, what is the probability that $Z$ leaves the upper half plane in $[-1, 5]$?
:::
