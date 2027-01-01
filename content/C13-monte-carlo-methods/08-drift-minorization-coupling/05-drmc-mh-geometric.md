---
title: Geometric ergodicity of Metropolis-Hastings
---

This section checks the two conditions of Harris's theorem for random walk Metropolis on $\mathbb{R}$ with light tails, and Doeblin's condition for the independence sampler with bounded weights. It then states what fails for heavy tails and for unbounded weights.

## Random walk Metropolis with exponential tails

::: theorem thm:drmc-rwm-geometric (Random walk Metropolis is geometrically ergodic) {lean="none: not in Mathlib; Mathlib has no Metropolis-Hastings kernel"}
Let $\pi$ be a continuous probability density on $\mathbb{R}$ with $\pi(x) > 0$ for all $x$. Let $a > 0$ and $x_0 \ge 0$ be such that
$$ \begin{aligned} \log \pi(v) - \log \pi(u) &\le -a (v - u) \quad \text{for } x_0 \le u \le v , \\ \log \pi(v) - \log \pi(u) &\le -a (u - v) \quad \text{for } v \le u \le -x_0 . \end{aligned} $$ {#eq:drmc-exp-tails}
Let $g$ be a symmetric step density with $g = 0$ off $[-b, b]$ and $g \ge c$ on $(-\delta, \delta)$, for some $b > 0$, $c > 0$ and $0 < \delta \le b$. For $0 < s < a$ let $V(x) = e^{s|x|}$ and
$$ r(s) = 1 + \int_0^b g(z) \bigl( e^{-sz} + e^{(s-a)z} - 1 - e^{-az} \bigr) \, dz . $$
Then $r(s) < 1$, and random walk Metropolis with the step density $g$ satisfies the geometric drift condition with $V$, $\gamma = r(s)$ and $K = e^{s(x_0 + 2b)}$. Every level set of $V$ is small. So $\pi$ is its only invariant probability, $\pi(V) \le K/(1 - r(s))$, and @cor:drmc-m-step gives a geometric rate in $\rho_\beta$ and in $d_{TV}$.
:::

If $\pi$ is differentiable with $(\log \pi)' \le -a$ on $[x_0, \infty)$ and $(\log \pi)' \ge a$ on $(-\infty, -x_0]$, then @eq:drmc-exp-tails holds by the mean value theorem. For the standard normal density, $\log \pi(v) - \log \pi(u) = -(v - u)(v + u)/2 \le -x_0 (v - u)$ for $x_0 \le u \le v$, so any $a = x_0 > 0$ will do.

::: proof
*Plan.* (i) For $x \ge x_0 + b$ a move toward $0$ is always accepted, and a move out by $z > 0$ is accepted with a probability at most $e^{-az}$; this gives $PV(x) \le r(s) V(x)$. (ii) Convexity in $s$ gives $r(s) < 1$. (iii) Near $0$ the chain moves at most $b$, so $PV \le K$ there. (iv) The level sets are compact intervals, small by @prop:mhgs-rwm-irreducible, and @cor:drmc-m-step finishes.

*The far right.* Let $x \ge x_0 + b$ and $y = x + z$ with $|z| \le b$, so $y \ge x_0$. If $z < 0$, @eq:drmc-exp-tails with $u = y$ and $v = x$ gives $\pi(y) \ge \pi(x) e^{a|z|} \ge \pi(x)$, so $\alpha(x, y) = 1$ and the chain moves to $y$, where $V(y) = V(x) e^{sz}$. If $z > 0$, @eq:drmc-exp-tails with $u = x$ and $v = y$ gives $\alpha(x, y) = \min(1, \pi(y)/\pi(x)) \le e^{-az}$. The chain moves to $y$ with the probability $\alpha(x, y)$ and stays at $x$ otherwise, so the mean of $V$ after this proposal is
$$ V(x) \bigl( 1 + \alpha(x, y)(e^{sz} - 1) \bigr) \le V(x) \bigl( 1 - e^{-az} + e^{(s-a)z} \bigr) , $$
since $e^{sz} - 1 > 0$. Average over $z$ with the density $g$, and use $g(-z) = g(z)$ and $\int_0^b g = 1/2$:
$$ \frac{PV(x)}{V(x)} \le \int_0^b g(z) e^{-sz} \, dz + \int_0^b g(z) \bigl( 1 - e^{-az} + e^{(s-a)z} \bigr) \, dz = r(s) . $$
For $x \le -x_0 - b$ the same computation with the second half of @eq:drmc-exp-tails gives the same bound.

*The rate.* For $z > 0$ let $h_z(s) = e^{-sz} + e^{(s-a)z} - 1 - e^{-az}$. Then $h_z(0) = h_z(a) = 0$, and $h_z$ is strictly convex in $s$, as a sum of two exponentials in $s$ and a constant. So $h_z(s) < 0$ for $0 < s < a$. Since $g \ge c > 0$ on $(0, \delta)$, $r(s) = 1 + \int_0^b g(z) h_z(s) \, dz < 1$.

*Near the origin.* For $|x| < x_0 + b$ the chain stays in $[-x_0 - 2b, x_0 + 2b]$, so $PV(x) \le e^{s(x_0 + 2b)} = K$. Hence $PV \le r(s) V + K$ on $\mathbb{R}$.

*Level sets.* For $R \ge 1$, $\{V \le R\} = [-(\log R)/s, (\log R)/s]$ is compact. The density $\pi$ is continuous and positive, and $g \ge c$ on $(-\delta, \delta)$. So by @prop:mhgs-rwm-irreducible each level set is $(m, \varepsilon, \nu)$-small for some $m$, $\varepsilon$ and $\nu$. Fix $R > 2K/(1 - r(s))$. @cor:drmc-m-step gives a unique invariant probability, which is $\pi$ by @thm:mhgs-detailed-balance, the bound on $\pi(V)$, and the rate. The bound on $d_{TV}$ follows from $2 d_{TV} \le \rho_\beta$.
:::

The function $r$ satisfies $r(s) = r(a - s)$, so the best choice is $s = a/2$, where $r(a/2) = 1 - \int_0^b g(z) (1 - e^{-az/2})^2 \, dz$. For the standard normal target with the uniform step on $[-1, 1]$, take $a = x_0 = 1$ and $s = 1/2$. The program gives $r(1/2) = 0.970878$ and $K = e^{3/2} = 4.4817$, so any level $R > 2K/(1 - r) = 307.79$ will do. For $R$ slightly above this value, the level set is about $|x| \le 11.46$. With $a = x_0 = 2$ and $s = 1$ the rate is better, $r(1) = 0.915954$, but $K = e^4 = 54.598$. @fig:drmc-drift shows the true ratio $PV/V$, computed by quadrature. For large $x$ an outward move is almost never accepted, so the ratio tends to $\frac12 + (1 - e^{-s})/(2s) = 0.89347$ at $s = 1/2$. The constant $\varepsilon$ of @prop:mhgs-rwm-irreducible is not explicit, so here the theorem gives a geometric rate without a number.

::: figure fig:drmc-drift {fig=c13-drmc-drift width=0.85}
The ratio $PV(x)/V(x)$ for random walk Metropolis on $\mathcal{N}(0, 1)$ with the uniform step on $[-1, 1]$ and $V(x) = e^{|x|/2}$, against $x \ge 0$. The dashed line is the bound $r(1/2) = 0.9709$ of @thm:drmc-rwm-geometric for $x \ge 2$, and the dotted line is the limit $0.8935$. Near $0$ the ratio exceeds $1$.
:::

## The independence sampler with bounded weights

::: proposition prop:drmc-independence-uniform (The independence sampler is uniformly ergodic) {lean="none: not in Mathlib; Mathlib has no Metropolis-Hastings kernel"}
Let $\pi$ and $q$ be probability densities on $E$ with $q > 0$ wherever $\pi > 0$, and let $w = \pi/q \le M$ on $\{\pi > 0\}$. Then the independence sampler (@def:mhgs-independence-sampler) satisfies $P(x, B) \ge \pi(B)/M$ for all $x \in E$ and $B \in \mathcal{E}$, and
$$ d_{TV}\bigl( \mu P^n, \pi \bigr) \le \Bigl( 1 - \frac1M \Bigr)^n \qquad \text{for every law } \mu \text{ and } n \ge 0 . $$
:::

::: proof
By @eq:mhgs-kernel, $P(x, B) \ge \int_B \alpha(x, y) q(y) \, dy$. We show $\alpha(x, y) q(y) \ge \pi(y)/M$ for all $x$ and $y$. If $\pi(y) = 0$ this is clear. If $\pi(y) > 0$, then $q(y) > 0$ and $\pi(y) = w(y) q(y) \le M q(y)$. If $\pi(x) = 0$, then $\alpha(x, y) = 1$ by @def:mhgs-acceptance-probability, and $q(y) \ge \pi(y)/M$. If $\pi(x) > 0$, then by @eq:mhgs-independence-alpha
$$ \alpha(x, y) q(y) = \min\Bigl( q(y), \frac{w(y) q(y)}{w(x)} \Bigr) = \min\Bigl( q(y), \frac{\pi(y)}{w(x)} \Bigr) \ge \frac{\pi(y)}{M} , $$
since $w(x) \le M$. So $P(x, \cdot) \ge \frac1M \pi$ on all of $E$, which is Doeblin's condition @eq:gssc-doeblin with $m = 1$, $\varepsilon = 1/M$ and $\nu = \pi$; note $M \ge 1$, since $1 = \int \pi \le M \int q = M$. @thm:gssc-doeblin gives the bound.
:::

For the gamma target $\pi(x) = x e^{-x}$ and the exponential proposal of the rate $1/2$ of @sec:mhgs-proposals, $M = 4/e$, so the distance after $n$ steps is at most $(1 - e/4)^n = 0.3204^n$. After $10$ steps this is $1.14 \cdot 10^{-5}$.

Mengersen and Tweedie prove the converse: if $\operatorname{ess\,inf} q/\pi = 0$ under $\pi$, then the independence sampler is not even geometrically ergodic [@mengersentweedie1996, Theorem 2.1]. This is the case of the proposal of the rate $2$ in @sec:mhgs-proposals, where $w$ is not bounded.

## What fails, and higher dimensions

Random walk Metropolis on $\mathbb{R}^k$ with a step density $q(y - x)$ is never uniformly ergodic [@mengersentweedie1996, Theorem 3.1]. A geometric rate needs light tails. Jarner and Tweedie prove that if a chain of random walk type is geometrically ergodic, then $\int e^{s|x|} \pi(dx) < \infty$ for some $s > 0$ [@jarnertweedie2003, Theorem 2.2]. A chain is of random walk type if its increments $X_1 - x$ under $\mathbb{P}_x$ form a tight family. Random walk Metropolis is of this type, since its increments are proposed steps or $0$. The Cauchy law has no such moment, so random walk Metropolis on the Cauchy law is not geometrically ergodic. This is the slow curve of @fig:drmc-opening. Mengersen and Tweedie had proved the same under a finite first moment of the step [@mengersentweedie1996, Theorem 3.3]. @exr:drmc-cauchy proves a weaker fact directly.

In $\mathbb{R}^k$ Jarner and Hansen give conditions in terms of the shape of the level sets of $\pi$. Jones states their result as follows [@jones2004, Proposition 4]. Let $\pi$ be positive with continuous first derivatives and $\frac{x}{|x|} \cdot \nabla \log \pi(x) \to -\infty$ as $|x| \to \infty$. Let $q(y \mid x) \ge \varepsilon$ for $|x - y| \le \delta$, and let the proposal put a mass bounded below on the set $\{y : \pi(y) \ge \pi(x)\}$ as $|x| \to \infty$. Then random walk Metropolis satisfies a geometric drift condition with $V = c \pi^{-1/2}$ for some $c > 0$.

::: check chk:drmc-mh-geometric

1. Compute $r(s)$ in @thm:drmc-rwm-geometric for $g$ uniform on $[-1, 1]$, $a = 1$ and $s = 1/2$, and check the value $0.970878$.
2. Why does the proof of @thm:drmc-rwm-geometric need $x \ge x_0 + b$, and not only $x \ge x_0$?
3. In @prop:drmc-independence-uniform, let $M = 2$. How many steps bring the bound below $10^{-6}$?
:::
