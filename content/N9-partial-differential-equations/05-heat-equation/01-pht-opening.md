---
title: A drop of ink
---

## Scaling

Let $u(x, t)$ be the density of the ink, or the temperature of a body, so that
$$ u_t = \Delta u . $$ {#eq:pht-heat}
Let $u$ be a solution, let $\lambda > 0$, and put $v(x, t) = u(\lambda x, \lambda^2 t)$. Then $v_t = \lambda^2 u_t$ and $\Delta v = \lambda^2 \Delta u$ at the point $(\lambda x, \lambda^2 t)$, so $v$ is a solution too. The number $\frac{|x|^2}{t}$ does not change, and we expect the answer to depend on it.

The total amount of the ink stays the same, say $\int u(x, t) \, dx = 1$. The function $u(\lambda x, \lambda^2 t)$ has the integral $\lambda^{-n}$, so $\lambda^n u(\lambda x, \lambda^2 t)$ is again a solution with the total amount $1$ that starts from a drop at $0$. If the drop has only one future, then
$$ \lambda^n u(\lambda x, \lambda^2 t) = u(x, t) \qquad \text{for all } \lambda > 0 . $$ {#eq:pht-scaling}
Take $\lambda = t^{-1/2}$. Then $u(x, t) = t^{-n/2} \, u\big( t^{-1/2} x, 1 \big)$.

::: definition def:pht-similarity (Similarity solution)
A **similarity solution** of the heat equation is a solution of the form
$$ u(x, t) = t^{-\alpha} \, v\Big( \frac{x}{\sqrt t} \Big) , \qquad t > 0 , $$ {#eq:pht-similarity}
with a number $\alpha$ and a function $v$ on $\mathbb{R}^n$, the profile.
:::

::: lean def:pht-similarity
:::

At all times its graph is the same curve, up to a stretching of the two axes. Let $\alpha = \frac n2$, and look for a profile that depends only on the distance, $v(y) = w(|y|)$. With $r = \frac{|x|}{\sqrt t}$ we get
$$ u_t = -t^{-n/2 - 1} \Big( \frac n2 w + \frac r2 w' \Big) , \qquad \Delta u = t^{-n/2 - 1} \Big( w'' + \frac{n-1}{r} w' \Big) , $$
where the second formula follows from the chain rule, used twice for $r = |x| t^{-1/2}$ (the same computation gives @eq:plp-radial-laplacian). So $u$ solves @eq:pht-heat for $x \ne 0$ if and only if $w'' + \frac{n-1}{r} w' + \frac r2 w' + \frac n2 w = 0$. Multiply by $r^{n-1}$, and the left side is a derivative:
$$ \Big( r^{n-1} w' + \tfrac12 r^n w \Big)' = 0 . $$ {#eq:pht-profile}
The function in the brackets is constant. If $w$ and $w'$ stay bounded as $r \to 0$ and $n \ge 2$, the constant is $0$. For $n = 1$ it is $w'(0)$, which is $0$ for a smooth even profile. So $w' = -\frac r2 w$, and $w(r) = b \, e^{-r^2/4}$. The total amount $1$ fixes the number $b$, since $\int_{\mathbb{R}^n} e^{-|y|^2/4} \, dy = (4\pi)^{n/2}$ by @prop:cvar-gaussian and the substitution $y = 2z$.

## The heat kernel

The [[heat-kernel|heat kernel]] on $\mathbb{R}^n$ is the function
$$ K_t(x) = \frac{1}{(4\pi t)^{n/2}} \, e^{-|x|^2/(4t)} , \qquad x \in \mathbb{R}^n , \; t > 0 . $$ {#eq:pht-kernel}
N8 finds it by the Fourier transform (@def:fpde-heat-kernel), and has its relative on the circle (@def:fwrk-heat-kernel). @fig:pht-scaling shows how the curves of @fig:pht-opening fall on one curve.

::: figure fig:pht-scaling {fig=n9-pht-scaling width=0.95}
(a) The kernel $K_t(x)$ for $n = 1$ and $t = \frac14, 1, 4$. (b) The same three curves with $\sqrt t \, K_t(x)$ drawn over $\frac{x}{\sqrt t}$. They are one curve, the profile $(4\pi)^{-1/2} e^{-y^2/4}$. The marks are values of the three curves.
:::

::: proposition prop:pht-kernel (The heat kernel) {lean="none: this library has only that the kernel is positive with integral `1`, not the heat equation or the rule for `K_s * K_t`"}
1. $K_t(x)$ is positive and has continuous partial derivatives of all orders on $\mathbb{R}^n \times (0, \infty)$. It solves $u_t = \Delta u$ there.
2. $\int_{\mathbb{R}^n} K_t(x) \, dx = 1$ and $\int_{\mathbb{R}^n} |x|^2 K_t(x) \, dx = 2nt$ for every $t > 0$.
3. For each $\delta > 0$, $\int_{|x| > \delta} K_t(x) \, dx \to 0$ as $t \to 0$.
4. $K_s * K_t = K_{s+t}$ for $s, t > 0$.
:::

::: proof
Part 1. The formula shows that $K_t(x)$ is positive and smooth. The calculation above gives the equation for $x \ne 0$. Both sides are continuous, so it holds at $x = 0$ too.

Part 2. The substitution $x = \sqrt{4t} \, z$ gives $\int K_t \, dx = \pi^{-n/2} \int e^{-|z|^2} \, dz = 1$ by @prop:cvar-gaussian. In the same way $\int |x|^2 K_t \, dx = 4t \, \pi^{-n/2} \int |z|^2 e^{-|z|^2} \, dz$. By Fubini's theorem (@thm:fub-fubini) the last integral is $n \pi^{(n-1)/2} \int_{\mathbb{R}} z^2 e^{-z^2} \, dz$. One integration by parts gives $\int_{\mathbb{R}} z^2 e^{-z^2} \, dz = \frac12 \int_{\mathbb{R}} e^{-z^2} \, dz = \frac12 \sqrt\pi$. So the result is $4t \cdot \frac n2 = 2nt$.

Part 3. On $|x| > \delta$ we have $1 \le \frac{|x|^2}{\delta^2}$, so the integral is at most $\frac{2nt}{\delta^2}$ by part 2.

Part 4. By @thm:ftr-gaussian and the rule for a change of scale (@prop:ftr-rules), the Fourier transform of $K_t$ is $e^{-4\pi^2 t |\xi|^2}$. The transform turns convolutions into products (@thm:ftr-convolution), so both sides have the transform $e^{-4\pi^2 (s + t) |\xi|^2}$. By @cor:ftr-injective they are equal almost everywhere, and both are continuous. @exr:pht-semigroup gives a proof without the transform.
:::

By part 4, a drop that spreads for the time $s$ and then for the time $t$ has spread for the time $s + t$. By part 3 nearly all of the ink is near $0$ at small times. So $K_t$ is the similarity solution of the drop.

::: example ex:pht-ink (How far is the ink?)
By part 2 the mean of the squared distance from the start is $2nt$, or $2nkt$ with the diffusivity $k$. For small molecules in water, $k$ is about $10^{-9} \, \mathrm{m^2/s}$. In a thin tube, $n = 1$, the root of the mean square after one day is $\sqrt{2 \cdot 10^{-9} \cdot 86400} \, \mathrm{m} = 0.0131 \, \mathrm{m}$. After $100$ days it is $13$ centimeters. Over $10^{-5} \, \mathrm{m}$, the size of a cell, diffusion takes about $0.05 \, \mathrm{s}$. In a cup the ink spreads much faster, because the water moves.

Half of the ink in the tube lies within $|x| \le 0.954 \sqrt{kt}$, and $90$ percent within $|x| \le 2.326 \sqrt{kt}$. For $kt = 1$ these are the numbers $r$ with $\int_{-r}^r K_1 \, dx = 0.5$ and $0.9$.
:::

The ink has no true front. The distance $\sqrt{2kt}$ grows with the speed $\sqrt{k/(2t)}$, which is large at first and tends to $0$. For the transport equation of Chapter 2 the speed is constant.

::: check chk:pht-opening
1. The ink needs an hour until half of it is farther than one centimeter from the start. When is half of it farther than three centimeters away?
2. Show that $u(x, t) = x$ and $u(x, t) = x^2 + 2t$ are solutions for $n = 1$. For which $\alpha$ in @eq:pht-similarity are they similarity solutions?
3. Compute $K_t(0)$ for $n = 1$ and $t = 1$. By which factor does it fall when $t$ grows by the factor $100$?
:::
