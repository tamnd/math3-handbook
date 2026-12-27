---
title: "The stochastic exponential"
---

In ordinary calculus the equation $z(t) = 1 + \int_0^t z(s) \, da(s)$, for a continuous function $a$ of finite variation, has the solution $z = e^{a - a(0)}$. For a semimartingale $X$ the exponential $e^{X - X_0}$ no longer works: by Itô's formula $d e^{X} = e^{X} \, dX + \frac12 e^{X} \, d\langle X \rangle$, and the second term must be removed.

::: theorem thm:itof-exponential (The stochastic exponential)
Let $X$ be a continuous semimartingale, and put
$$ \mathcal{E}(X)_t = \exp \Big( X_t - X_0 - \frac12 \langle X \rangle_t \Big) . $$ {#eq:itof-exponential}

1. $Z = \mathcal{E}(X)$ solves $Z_t = 1 + \int_0^t Z_s \, dX_s$, and it is the only continuous semimartingale that does.
2. If $X$ is a continuous local martingale, then $\mathcal{E}(X)$ is a positive continuous local martingale and a supermartingale, with $\mathbb{E} \, \mathcal{E}(X)_t \le 1$. It is a martingale if and only if $\mathbb{E} \, \mathcal{E}(X)_t = 1$ for all $t$.
:::

::: proof
1. Put $Y = X - X_0 - \frac12 \langle X \rangle$, a semimartingale with $Y_0 = 0$, the same martingale part as $X$, and $\langle Y \rangle = \langle X \rangle$. Itô's formula for $e^y$ gives
$$ e^{Y_t} = 1 + \int_0^t e^{Y_s} \, dY_s + \frac12 \int_0^t e^{Y_s} \, d\langle X \rangle_s = 1 + \int_0^t e^{Y_s} \, dX_s . $$
For uniqueness, let $V$ be another continuous semimartingale with $V_t = 1 + \int_0^t V \, dX$. Itô's formula for $e^{-y}$ gives $d(Z^{-1}) = Z^{-1} (-dX + d\langle X \rangle)$. The martingale parts of $V$ and $Z^{-1}$ are $\int V \, dM$ and $-\int Z^{-1} \, dM$, so $d\langle V, Z^{-1} \rangle = -V Z^{-1} \, d\langle X \rangle$ by @prop:itoi-stopping (2). By the product rule,
$$ d(V Z^{-1}) = V Z^{-1} (-dX + d\langle X \rangle) + Z^{-1} V \, dX - V Z^{-1} \, d\langle X \rangle = 0 . $$
So $V Z^{-1} = V_0 Z_0^{-1} = 1$, and $V = Z$.
2. If $X$ is a local martingale, then $\int Z \, dX$ is one, so $Z$ is a positive continuous local martingale with $Z_0 = 1$. By @prop:qvs-supermartingale (2) with $c = 0$ it is a supermartingale, so $\mathbb{E} Z_t \le \mathbb{E} Z_0 = 1$. A martingale has a constant mean. Conversely, if $\mathbb{E} Z_t = 1$ for all $t$ and $s < t$, then $Z_s - \mathbb{E}[Z_t \mid \mathcal{F}_s] \ge 0$ has the mean $0$, so it vanishes almost surely, and $Z$ is a martingale.
:::

$\mathcal{E}(X)$ is the **stochastic exponential** of $X$, also called the Doléans-Dade exponential. It is the exponential of the semimartingale calculus: its differential is $d\mathcal{E}(X) = \mathcal{E}(X) \, dX$. For $X = \sigma B + \mu t$ it is $\exp(\sigma B_t + (\mu - \sigma^2/2) t)$, the geometric Brownian motion of Chapter 5 and Chapter 11, which grows at the rate $\mu$ in the mean but at the rate $\mu - \sigma^2/2$ along almost every path. Chapter 7 uses $\mathcal{E}$ as the density of a change of measure, and there the question of part 2, whether the mean stays $1$, is the central one.

::: proposition prop:itof-exp-bm (The exponential martingale of Brownian motion)
For each real $\theta$, the process $\mathcal{E}(\theta B)_t = \exp(\theta (B_t - B_0) - \theta^2 t/2)$ is a martingale.
:::

::: proof
By @thm:itof-exponential (2) it suffices that the mean is $1$. The variable $B_t - B_0$ is normal with mean $0$ and variance $t$ (@def:brown-brownian), so, completing the square $\theta y - y^2/(2t) = -(y - \theta t)^2/(2t) + \theta^2 t/2$,
$$ \mathbb{E} \, e^{\theta (B_t - B_0)} = \frac{1}{\sqrt{2\pi t}} \int_{\mathbb{R}} e^{\theta y - y^2/(2t)} \, dy = e^{\theta^2 t/2} . $$
So $\mathbb{E} \, \mathcal{E}(\theta B)_t = 1$ for all $t$.
:::

The mean stays $1$, yet almost every path of $\mathcal{E}(B)$ tends to $0$. The median of $\mathcal{E}(B)_t = e^{B_t - t/2}$ for $B_0 = 0$ is $e^{-t/2}$, since $B_t$ has the median $0$; at $t = 4$ it is $0.1353$, while the mean is $1$. The mean is carried by rare paths that climb high. @fig:itof-exponential shows this, and @exr:itof-exp-sup computes the law of the maximum: $\mathbb{P}(\sup_t \mathcal{E}(B)_t \ge a) = 1/a$ for $a \ge 1$.

::: figure fig:itof-exponential {fig=p6-itof-exponential width=0.95}
(a) Eight paths of $\mathcal{E}(B)_t = e^{B_t - t/2}$ on $[0, 4]$; most of them end near $0$, and one climbs a little above $3$. (b) The sample mean of $\mathcal{E}(B)_t$ over $4000$ paths (solid), and the median $e^{-t/2}$ (dashed), which falls to $0.1353$. The sample mean stays within two standard errors $((e^t - 1)/4000)^{1/2}$ of $1$ ($0.116$ at $t = 4$, where the sample mean is $0.87$).
:::

The exponential of $\theta B$ is a martingale for every $\theta$, and so is the exponential of $\int H \, dB$ for a bounded progressive $H$ (@exr:itof-exp-bounded). For an unbounded $H$ this can fail. The inverse distance of Section 3.6 is a positive local martingale whose mean falls, and so it is a stochastic exponential that is a strict local martingale. Indeed, by @thm:itof-exponential (1) every positive continuous local martingale $N$ with $N_0 = 1$ is $\mathcal{E}(L)$ for $L = \int N^{-1} \, dN$. This follows from the uniqueness for the equation $N = 1 + \int N \, dL$.

::: check chk:itof-exponential
1. Compute $\mathcal{E}(X)$ for $X_t = 2 B_t + t$, and write its differential.
2. Show that $\mathcal{E}(X) \, \mathcal{E}(Y) = \mathcal{E}(X + Y + \langle X, Y \rangle)$ for continuous semimartingales $X$ and $Y$.
:::
