---
title: "Exit times and the Dirichlet problem"
---

Let $X$ be an Itô diffusion and $D \subseteq \mathbb{R}^d$ a bounded open set.

::: definition def:fkac-exit-time (Exit time)
The **exit time** of $D$ is $\tau_D = \inf\{t \ge 0 : X_t \notin D\}$, with $\inf \emptyset = \infty$.
:::

As $D^c$ is closed, $\tau_D$ is a stopping time, and $X_{\tau_D} \in \partial D$ on $\{\tau_D < \infty\}$ when $X_0 \in D$ (@prop:ctm-hitting-times). We write $\tau$ for $\tau_D$. If the noise acts in every direction, the path cannot stay in a bounded set for long.

::: proposition prop:fkac-exit-finite (The exit time has a finite mean)
Assume $\xi^T a(y) \xi \ge \varepsilon \lvert \xi \rvert^2$ for all $y \in \bar D$ and $\xi \in \mathbb{R}^d$, for some $\varepsilon > 0$. Then $\sup_{x \in D} \mathbb{E}_x \tau_D < \infty$.
:::

::: proof
Let $D$ lie in the ball $\lvert y \rvert < R$, and let $\beta = \sup_{\bar D} \lvert b \rvert$. Put $k = 2(\beta + 1)/\varepsilon$, $M = e^{kR}/k$ and $h(y) = -M e^{k y_1}$. Then, on $\bar D$,
$$ \begin{aligned} \mathcal{L} h(y) &= -M e^{k y_1} \big( k \, b_1(y) + \tfrac12 k^2 a_{11}(y) \big) \\ &\le -M k e^{k y_1} \big( \tfrac12 k \varepsilon - \beta \big) \\ &= -M k e^{k y_1} \le -M k e^{-kR} = -1 , \end{aligned} $$
since $a_{11} \ge \varepsilon$ and $y_1 \ge -R$. Let $\psi \in C^2_c$ be $1$ near $\bar D$, so that $\psi h \in C^2_c$ equals $h$ near $\bar D$. For $x \in D$, part 1 of @thm:fkac-dynkin at $\tau \wedge n$ gives
$$ \begin{aligned} &\mathbb{E}_x (\tau \wedge n) \\ &\qquad \le -\mathbb{E}_x \int_0^{\tau \wedge n} \mathcal{L} h(X_s) \, ds \\ &\qquad = h(x) - \mathbb{E}_x h(X_{\tau \wedge n}) \\ &\qquad \le 2 \sup_{\bar D} \lvert h \rvert \le \frac{2 e^{2kR}}{k} , \end{aligned} $$
since $X_s \in D$ for $s < \tau$. Let $n \to \infty$ (@thm:mct-monotone).
:::

The Dirichlet problem asks for a function with given $\mathcal{L} u$ inside $D$ and given values on $\partial D$.

::: theorem thm:fkac-dirichlet (The Dirichlet problem)
Let $a$ be as in @prop:fkac-exit-finite. Let $f$ be continuous on $\partial D$ and $g$ bounded and continuous on $D$. If $u \in C^2(D) \cap C(\bar D)$ solves
$$ \mathcal{L} u = -g \quad \text{in } D , \qquad u = f \quad \text{on } \partial D , $$ {#eq:fkac-dirichlet}
then for every $x \in D$
$$ u(x) = \mathbb{E}_x \Big[ f(X_\tau) + \int_0^\tau g(X_s) \, ds \Big] . $$ {#eq:fkac-dirichlet-formula}
:::

::: proof
For $n \ge 1$ let $D_n = \{y \in D : \operatorname{dist}(y, D^c) > 1/n\}$, so $\bar D_n$ is a compact subset of $D$. Mollifying the indicator of $\{\operatorname{dist}(y, \bar D_n) < 2\delta\}$ with a kernel of a small radius $\delta$ gives $\psi_n \in C^\infty_c$ with $\psi_n = 1$ near $\bar D_n$ and support in $D$. Then $u_n = \psi_n u \in C^2_c(\mathbb{R}^d)$ equals $u$ near $\bar D_n$. Fix $x \in D_n$, and let $\tau_n \le \tau$ be the exit time of $D_n$. By @prop:fkac-exit-finite and part 1 of @thm:fkac-dynkin,
$$ \begin{aligned} \mathbb{E}_x u(X_{\tau_n}) &= u(x) + \mathbb{E}_x \int_0^{\tau_n} \mathcal{L} u(X_s) \, ds \\ &= u(x) - \mathbb{E}_x \int_0^{\tau_n} g(X_s) \, ds . \end{aligned} $$
The times $\tau_n$ increase to some $\tau' \le \tau$. As $\operatorname{dist}(X_{\tau_n}, D^c) = 1/n$, $X_{\tau'} \in D^c$, so $\tau' = \tau$, and $X_{\tau_n} \to X_\tau \in \partial D$. As $u$ is bounded and continuous on $\bar D$ and the integrals are at most $\tau \sup \lvert g \rvert$, dominated convergence gives @eq:fkac-dirichlet-formula.
:::

::: proposition prop:fkac-ball-exit (The mean exit time of a ball)
Let $X = x + B$ in $\mathbb{R}^d$, and let $D$ be the ball $\lvert y \rvert < R$. Then $\mathbb{E}_x \tau = (R^2 - \lvert x \rvert^2)/d$ for $\lvert x \rvert < R$.
:::

::: proof
Here $\mathcal{L} = \frac12 \Delta$, and $u(y) = (R^2 - \lvert y \rvert^2)/d$ has $\frac12 \Delta u = -1$ and $u = 0$ on $\lvert y \rvert = R$. @thm:fkac-dirichlet with $f = 0$ and $g = 1$ gives $u(x) = \mathbb{E}_x \tau$.
:::

P4 found this value with Dynkin's formula for Brownian motion (@ex:ctm-ball). In the unit disk $\mathbb{E}_x \tau = (1 - \lvert x \rvert^2)/2$, and on $(-1, 1)$ it is $1 - x^2$.

::: example ex:fkac-exit-laplace (A transform of the exit time)
Let $X = B$ on $D = (-1, 1)$. The function $v(y) = \cosh(\sqrt 2 \, y)/\cosh \sqrt 2$ has $\frac12 v'' = v$ and $v(\pm 1) = 1$. Let $\psi \in C^2_c$ be $1$ on $[-2, 2]$. Part 2 of @thm:fkac-dynkin for $f(s, y) = e^{-s} \psi(y) v(y)$ at $\tau \wedge n$, with $(\partial_s + \frac12 \partial_{yy}) f = 0$ in $D$, gives $\mathbb{E}_0 \, e^{-(\tau \wedge n)} v(B_{\tau \wedge n}) = v(0)$. As $n \to \infty$, bounded convergence gives
$$ \mathbb{E}_0 \, e^{-\tau} = v(0) = \frac{1}{\cosh \sqrt 2} = 0.4591 , $$
since $v(B_\tau) = 1$. The transform @eq:ctm-exit-transform of P4 with $a = b = 1$ gives the same value.
:::

@thm:fkac-dirichlet assumes a solution. Conversely, the mean @eq:fkac-dirichlet-formula need not tend to the values $f$ at the boundary. For Brownian motion let $\sigma_D = \inf\{t > 0 : B_t \notin D\}$, and call $z \in \partial D$ regular if $\mathbb{P}_z(\sigma_D = 0) = 1$. We state without proof [@kakutani1944; @karatzasshreve1991, Section 4.2]: for a bounded domain $D$ and $f$ continuous on $\partial D$, $u(x) = \mathbb{E}_x f(B_\tau)$ is harmonic in $D$, and $u(x) \to f(z)$ as $x \to z$ for every such $f$ exactly when $z$ is regular. A point $z$ is regular if some cone with the vertex $z$ lies in $D^c$ near $z$. In the punctured disk $\{0 < \lvert y \rvert < 1\}$ of P4 Section 12.8 (@eq:ctm-kakutani), the planar path never comes back to $0$, so $0$ is not regular. In $\mathbb{R}^3$, Lebesgue's thorn has a complement near $0$ that is a cusp so thin that the path from $0$ misses it at small times, so $0$ is not regular although $D^c$ is connected.

::: example ex:fkac-disk (The exit time of the disk by simulation)
`MeanExit` runs planar Brownian paths with the steps $h = 2.5 \cdot 10^{-5}$ until $x^2 + y^2 \ge 1$, with the seed $123$. From $0$, $4000$ paths give the mean exit time $0.4990$, with the standard error $0.0055$, against $\frac12$. From $(0.5, 0)$ they give $0.3737$, with the standard error $0.0054$, against $0.375$. The grid sees the exit only at the end of a step, which adds a small bias upward. @fig:fkac-exit shows the paths and the curve.
:::

::: algorithm alg:fkac-exit (The exit from the unit disk)
`DiskExit` follows the path until it is outside the disk and returns the number of steps.

```go file=examples/P6/feynmankac/feynmankac.go region=exit
n := 0
for x*x+y*y < 1 {
    x += sq * src.Normal()
    y += sq * src.Normal()
    n++
}
```
:::

::: figure fig:fkac-exit {fig=p6-fkac-exit width=0.95 panels=2}
(a) The first five paths of @ex:fkac-disk from $0$ in the unit disk, each up to its exit, with the exit points as dots on the unit circle. (b) The mean exit time $(1 - r^2)/2$ from the point at the distance $r$ from the center (curve), with the two estimates of @ex:fkac-disk at $r = 0$ and $r = 0.5$ (dots) and bars of two standard errors.
:::

::: check chk:fkac-dirichlet
1. In dimension one, what does @prop:fkac-exit-finite give for $X = B$ on $(-1, 1)$, and how does it compare with $\sup_x \mathbb{E}_x \tau = 1$?
2. Let $D$ be the unit ball in $\mathbb{R}^3$, $X = x + B$ and $\lvert x \rvert = \frac12$. Find $\mathbb{E}_x \tau$, and check that $\mathbb{E}_x \lvert X_\tau \rvert^2 = \lvert x \rvert^2 + 3 \, \mathbb{E}_x \tau$.
:::
