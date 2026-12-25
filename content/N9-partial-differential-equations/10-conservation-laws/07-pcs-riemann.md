---
title: The Riemann problem and long times
---

The problem @eq:pcs-law with the data
$$ g(x) = u_- \ \text{ for } x < 0 , \qquad g(x) = u_+ \ \text{ for } x > 0 $$ {#eq:pcs-riemann-data}
with two numbers $u_-$ and $u_+$ is the **Riemann problem**. The data look the same at every scale, so the solution depends only on $\frac xt$. It is the building block of longer solutions and of the numerical method in @sec:pcs-godunov.

::: theorem thm:pcs-riemann (The Riemann problem) {lean="none: needs the entropy solution theory with jumps and fans, which Mathlib does not have"}
Let $f \in C^1(\mathbb{R})$ be strictly convex. The entropy solution with the data @eq:pcs-riemann-data is

1. the constant, if $u_- = u_+$;
2. the shock $u = u_-$ for $x < st$ and $u = u_+$ for $x > st$ with the speed $s = \frac{f(u_+) - f(u_-)}{u_+ - u_-}$, if $u_- > u_+$;
3. the fan of @prop:pcs-fan, if $u_- < u_+$.

If $f$ is strictly concave, then the shock belongs to $u_- < u_+$ and the fan to $u_- > u_+$.
:::

::: proof
By @cor:pcs-unique there is at most one entropy solution. So we only check that these functions are entropy solutions. In each case $u = g$ for $|x| \ge Ct$ with a constant $C$, so the integral of $|u(x, t) - g(x)|$ is at most $2C|u_+ - u_-|t$, and the data are taken. Part 1 is clear.

Part 2. For $u_- > u_+$ the chord condition @eq:pcs-chord holds, because the graph of a convex function lies below its chords. @prop:pcs-entropy-jump with $\sigma(t) = st$ and $D = \mathbb{R} \times (0, \infty)$ gives @eq:pcs-entropy.

Part 3. Let $u = \varphi(\frac xt)$ be the fan, and let $k$ be a number. Then $\max(\varphi, k)$ is the function of @prop:pcs-fan for the values $\max(u_-, k)$ and $\max(u_+, k)$, or a constant. The same is true for $\min(\varphi, k)$. So both $\max(u, k)$ and $\min(u, k)$ satisfy the integral equation for $t > 0$. By @eq:pcs-max-min the difference of the two equations is @eq:pcs-entropy, with equality.

If $f$ is strictly concave, let $v(x, t) = -u(x, t)$ and $F(v) = -f(-v)$. Then $F$ is strictly convex, and $u$ is an entropy solution for $f$ if and only if $v$ is one for $F$: the inequality for $u$ and $k$ is the one for $v$ and $-k$. The order of the two values is reversed.
:::

## Shocks that meet

From Riemann problems we can build longer solutions by hand. Where two waves meet, we start again.

::: example ex:pcs-merge (Two shocks that join)
For Burgers' equation let $g = 2$ for $x < 0$, $g = 1$ for $0 < x < 1$ and $g = 0$ for $x > 1$. The first shock has the speed $\frac{2 + 1}{2} = \frac32$ and the second one $\frac{1 + 0}{2} = \frac12$. They meet when $\frac32 t = 1 + \frac12 t$, at $t = 1$ and $x = \frac32$. From then on the data are those of a Riemann problem with $2$ on the left and $0$ on the right. So there is one shock $x = \frac32 + (t - 1) = t + \frac12$ with the speed $1$ (@fig:pcs-merge). All jumps go down, so @prop:pcs-entropy-jump applies away from the point $(\frac32, 1)$, and a single point does no harm (@sec:pcs-integral).

The data $2$ for $x < \frac12$ and $0$ for $x > \frac12$ give the same solution from the time $1$ on. The middle state has disappeared without a trace.
:::

::: figure fig:pcs-merge {fig=n9-pcs-merge width=0.7}
The solution of @ex:pcs-merge in the $(x, t)$ plane, with its values in the three regions and thin characteristics. The shocks (thick) join at $(\frac32, 1)$.
:::

::: example ex:pcs-box (A shock that meets a fan)
For Burgers' equation let $g = 1$ on $[0, 1]$ and $g = 0$ elsewhere. At $x = 0$ the data go up, and a fan $u = \frac xt$ starts between $x = 0$ and $x = t$. At $x = 1$ they go down, and a shock starts with the speed $\frac12$. The front edge $x = t$ of the fan meets the shock $x = 1 + \frac t2$ at $t = 2$ and $x = 2$.

After this time the value on the left of the shock is $\frac{\sigma}{t}$ and the value on the right is $0$. So the shock follows
$$ \sigma'(t) = \frac{\sigma(t)}{2t} , \qquad \sigma(2) = 2 , \qquad \text{which gives } \sigma(t) = \sqrt{2t} . $$ {#eq:pcs-box-shock}
The solution is $\frac xt$ for $0 < x < \sqrt{2t}$ and $0$ elsewhere (@fig:pcs-box). The amount stays the same: $\int_0^{\sqrt{2t}} \frac xt \, dx = 1$. The largest value is $\sqrt{2/t}$.
:::

::: figure fig:pcs-box {fig=n9-pcs-box width=0.75}
The solution for the data $1$ on $[0, 1]$. The fan is shaded. The shock (thick) starts at $x = 1$ with the speed $\frac12$, meets the edge of the fan at $(2, 2)$, and follows $x = \sqrt{2t}$ after that.
:::

::: example ex:pcs-sine-shock (The sine wave after it breaks)
Let $u_t + uu_x = 0$ with $g(x) = \sin x$. By @ex:pfo-breaking-sine the solution is smooth up to $t = 1$, and it breaks at $x = \pi$. Let $t > 1$. By the symmetry $u(2\pi - x, t) = -u(x, t)$ we look for a shock that stands at $x = \pi$, with values $w$ on the left and $-w$ on the right. Its speed is $\frac{w - w}{2} = 0$, as it should be.

The characteristic from $\xi = \pi - z$ carries the value $\sin z$, and it arrives at $x = \pi$ at the time $t$ if
$$ z = t \sin z . $$ {#eq:pcs-sine-shock}
For $t > 1$ this has exactly one solution $z \in (0, \pi)$, because $\frac{z}{\sin z}$ increases from $1$ to $\infty$. The map $\xi \mapsto \xi + t\sin \xi$ is a bijection from $|\xi| \le \pi - z$ to $|x| \le \pi$: its derivative $1 + t\cos \xi$ is at least $1 - t\cos z = 1 - z\cot z > 0$. So $u$ is smooth between the shocks, and it is $2\pi$-periodic. The jump goes down, and its height is $2w = 2\sin z = \frac{2z}{t}$. For $t = \frac\pi2$ we get $z = \frac\pi2$ and the largest height $2$. For $t = 2$ we get $z = 1.8955$ and $w = 0.9477$. For large $t$, $z$ is close to $\pi$ and the height falls like $\frac{2\pi}{t}$.
:::

## Long times

In @ex:pcs-box the height falls like $\frac{1}{\sqrt t}$. This is a general fact.

::: proposition prop:pcs-decay (Decay) {lean="none: needs the Lax-Oleinik formula, which Mathlib does not have"}
Let $f \in C^2(\mathbb{R})$ with $f'' \ge \theta > 0$, let $g$ be bounded and integrable, and let $u$ be the solution @eq:pcs-lax-oleinik. Then for all $t > 0$ and $x \notin N_t$
$$ |u(x, t)| \le \Big( \frac{2}{\theta t} \int_{-\infty}^\infty |g(y)| \, dy \Big)^{1/2} . $$ {#eq:pcs-decay}
:::

The idea of the proof: if $u(x, t) = w > 0$, then by @eq:pcs-one-sided $u$ cannot be small directly on the left of $x$. The values there form at least a triangle with the height $w$ and the base $\theta tw$. Its area $\frac12 \theta tw^2$ is at most $\int |u(y, t)| \, dy \le \int |g| \, dy$. @exr:pcs-decay-proof asks for the details. For the data $1$ on $[0, 1]$ the bound is $\sqrt{2/t}$, so the constant is sharp.

For data with compact support, the solution of Burgers' equation is after a long time nearly $\frac xt$ between two shocks, and $0$ outside. The graph looks like the letter N, and the function is called an [N-wave]{.idx}. @fig:pcs-n-wave shows an example, and in @exr:pcs-lax1957 you prove it. Only two numbers of the data survive.

::: figure fig:pcs-n-wave {fig=n9-pcs-n-wave width=0.9}
The solution of $u_t + uu_x = 0$ with $g = -1$ on $(-1, 0)$, $g = 2$ on $(0, 1)$ and $g = 0$ elsewhere, at the times $t = 0$, $2$ and $8$. From $t = 2$ on, $u = \frac xt$ for $-\sqrt{2t} < x < 2\sqrt t$ and $u = 0$ outside. The areas of the two triangles stay $1$ and $2$.
:::

::: check chk:pcs-riemann
1. Solve the Riemann problem for $f(u) = u^4$ with $u_- = 1$, $u_+ = 0$, and with $u_- = 0$, $u_+ = 1$.
2. At which time is the largest value of the solution in @ex:pcs-box equal to $\frac12$?
3. For the data $g = 1$ on $[0, 1]$, what remains of the data at the time $t = 8$: from which points $y$ do the values come?
:::
