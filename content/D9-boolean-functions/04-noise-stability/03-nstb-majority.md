---
title: The noise stability of the majority
---

For the dictator, $\operatorname{Stab}_\rho = \rho$ for every $n$. For the majority the stability depends on $n$, but it has a limit as $n$ grows. Here is the idea. The sums $x_1 + \dots + x_n$ and $y_1 + \dots + y_n$ of a $\rho$-correlated pair, divided by $\sqrt{n}$, tend to two normal variables with the correlation $\rho$. The majority reads only the signs of the two sums. So the limit is the mean of the product of the signs of two correlated normal variables. A formula of Sheppard from 1899 gives this mean.

In this section $\operatorname{sgn}(t) = 1$ for $t \ge 0$ and $\operatorname{sgn}(t) = -1$ for $t < 0$. For a normal variable the value $t = 0$ has probability $0$, so the rule at $0$ does not change a probability.

::: lemma lem:nstb-sheppard (Sheppard's formula) {lean="none: planned for Math3/D9/Ch04Noise.lean, which is not written yet"}
Let $-1 < \rho < 1$, and let $(X, Y)$ have the standard bivariate normal distribution with the correlation $\rho$ (@def:bivariate-normal). Then
$$ \Pr[X \le 0, \ Y \le 0] = \frac{1}{4} + \frac{\arcsin \rho}{2\pi} , \qquad \mathbb{E}[\operatorname{sgn} X \cdot \operatorname{sgn} Y] = \frac{2}{\pi} \arcsin \rho . $$ {#eq:nstb-sheppard}
:::

::: proof
Let $\theta = \arcsin \rho$, so $-\frac{\pi}{2} < \theta < \frac{\pi}{2}$, $\rho = \sin \theta$ and $s = \sqrt{1 - \rho^2} = \cos \theta > 0$. Let $Z = (Z_1, Z_2)$ have independent standard normal coordinates. By part 3 of @prop:jd-bivariate-normal, $(X, Y)$ has the law of $(Z_1, \rho Z_1 + s Z_2) = (\langle Z, u \rangle, \langle Z, v \rangle)$, with $u = (1, 0)$ and $v = (\sin \theta, \cos \theta)$.

The density of $Z$ is $\frac{1}{2\pi} e^{-|z|^2/2}$, and it depends only on $|z|$. Write $z = r(\cos \varphi, \sin \varphi)$ with $r > 0$. In these polar coordinates the area element is $r \, dr \, d\varphi$. So for an interval $I$ of angles of length $\alpha \le 2\pi$, the sector of the points with $\varphi \in I$ has the probability
$$ \frac{1}{2\pi} \int_I \int_0^\infty e^{-r^2/2} \, r \, dr \, d\varphi = \frac{\alpha}{2\pi} . $$
Now $\langle z, u \rangle = r \cos \varphi \le 0$ exactly for $\varphi \in [\frac{\pi}{2}, \frac{3\pi}{2}]$. And $\langle z, v \rangle = r(\cos \varphi \sin \theta + \sin \varphi \cos \theta) = r \sin(\varphi + \theta)$. For $\varphi$ in $[\frac{\pi}{2}, \frac{3\pi}{2}]$, the angle $\varphi + \theta$ lies in $(0, 2\pi)$, and there $\sin(\varphi + \theta) \le 0$ exactly when $\varphi + \theta \ge \pi$. So both conditions hold exactly for $\varphi \in [\pi - \theta, \frac{3\pi}{2}]$, an interval of length $\frac{\pi}{2} + \theta$. The point $z = 0$ has probability $0$. So $\Pr[X \le 0, Y \le 0] = (\frac{\pi}{2} + \theta) / (2\pi)$, the first formula. @fig:nstb-sheppard shows the sector for $\rho = \frac{1}{2}$.

The density of @def:bivariate-normal does not change when $(x, y)$ becomes $(-x, -y)$. So $\Pr[X > 0, Y > 0] = \Pr[X < 0, Y < 0]$, and this is the probability above, since $X = 0$ has probability $0$. So the signs agree with probability $\frac{1}{2} + \frac{\theta}{\pi}$, and $\mathbb{E}[\operatorname{sgn} X \operatorname{sgn} Y] = 2(\frac{1}{2} + \frac{\theta}{\pi}) - 1 = \frac{2\theta}{\pi}$.
:::

::: figure fig:nstb-sheppard {fig=d9-nstb-sheppard width=0.9 panels=2}
Sheppard's formula for $\rho = \frac{1}{2}$. (a) The quarter plane $X \le 0$, $Y \le 0$, with three ellipses on which the density of $(X, Y)$ is constant. (b) The same set in the coordinates $(Z_1, Z_2)$, where the density has circles as its level lines. It is a sector between the directions $\pi - \theta$ and $\frac{3\pi}{2}$, with the angle $\frac{\pi}{2} + \theta = \frac{2\pi}{3}$, where $\theta = \arcsin \frac{1}{2} = \frac{\pi}{6}$. Its probability is $\frac{1}{3}$.
:::

Now the central limit theorem moves the formula to the cube.

::: theorem thm:nstb-majority (Noise stability of the majority) {lean="none: planned for Math3/D9/Ch04Noise.lean, which is not written yet"}
Let $n$ tend to infinity through the odd numbers.

1. For each $\rho \in [-1, 1]$, $\operatorname{Stab}_\rho[\mathrm{Maj}_n] \to \frac{2}{\pi} \arcsin \rho$. So for $0 \le \delta \le 1$, $\operatorname{NS}_\delta[\mathrm{Maj}_n] \to \frac{1}{\pi} \arccos(1 - 2\delta)$.
2. For each $k \ge 0$, $W^k[\mathrm{Maj}_n] \to c_k$, the coefficient of $\rho^k$ in the power series of $\frac{2}{\pi} \arcsin \rho$:
$$ \frac{2}{\pi} \arcsin \rho = \sum_{k \text{ odd}} c_k \rho^k , \qquad c_k = \frac{2}{\pi} \cdot \frac{1}{k \, 2^{k-1}} \binom{k - 1}{(k-1)/2} \quad (k \text{ odd}), $$ {#eq:nstb-arcsin}
and $c_k = 0$ for even $k$. So $c_1 = \frac{2}{\pi}$, $c_3 = \frac{1}{3\pi}$, $c_5 = \frac{3}{20\pi}$ and $c_7 = \frac{5}{56\pi}$.
:::

::: proof
*Part 1.* For $\rho = 1$ both sides are $1$. For $\rho = -1$ the pair is $(x, -x)$, and $\mathrm{Maj}_n(-x) = -\mathrm{Maj}_n(x)$, so both sides are $-1$. Let $-1 < \rho < 1$ and $s = \sqrt{1 - \rho^2}$, and let $(x, y)$ be a $\rho$-correlated pair. The vectors $V_i = (x_i, y_i)$ in $\mathbb{R}^2$ are independent, with the same law and the mean $0$. Take one infinite sequence $V_1, V_2, \dots$ of independent vectors with this law; the first $n$ of them give the pair for $n$ voters. Their matrix of covariances is $\Sigma = \begin{pmatrix} 1 & \rho \\ \rho & 1 \end{pmatrix}$, since $\mathbb{E}[x_i^2] = 1$ and $\mathbb{E}[x_i y_i] = \rho$. By @thm:lind-multivariate,
$$ (S_n, T_n) = \frac{1}{\sqrt{n}} \Big( \sum_{i=1}^n x_i, \ \sum_{i=1}^n y_i \Big) \Rightarrow W \sim N(0, \Sigma) . $$
The matrix $A = \begin{pmatrix} 1 & 0 \\ \rho & s \end{pmatrix}$ has $A A^{\mathsf T} = \Sigma$. So by part 1 of @prop:lind-gaussian-linear, $(Z_1, \rho Z_1 + s Z_2)$ has the law $N(0, \Sigma)$, and by @def:lind-gaussian-vector this law is fixed by $\Sigma$. By part 3 of @prop:jd-bivariate-normal, $W$ has the law of the pair $(X, Y)$ of @lem:nstb-sheppard.

Let $h(a, b) = \operatorname{sgn}(a) \operatorname{sgn}(b)$. For odd $n$ the sums are odd numbers, never $0$, so $\mathrm{Maj}_n(x) \mathrm{Maj}_n(y) = h(S_n, T_n)$. The function $h$ is continuous outside the two axes. By part 2 of @prop:jd-bivariate-normal, $X$ and $Y$ are standard normal, so $W$ lies on an axis with probability $0$. By @thm:wconv-mapping, $h(S_n, T_n) \Rightarrow h(W)$. The function $c(t) = \max(-1, \min(1, t))$ is bounded and continuous, and $c(t) = t$ for the values $\pm 1$ of $h$. So by @def:wconv-weak,
$$ \begin{aligned} \operatorname{Stab}_\rho[\mathrm{Maj}_n] &= \mathbb{E}[c(h(S_n, T_n))] \to \mathbb{E}[c(h(W))] \\ &= \mathbb{E}[\operatorname{sgn} X \operatorname{sgn} Y] = \frac{2}{\pi} \arcsin \rho , \end{aligned} $$
by @eq:nstb-sheppard. The limit of $\operatorname{NS}_\delta$ follows from @eq:nstb-sensitivity, since $\frac{1}{2} - \frac{1}{\pi} \arcsin t = \frac{1}{\pi} \arccos t$.

*Part 2.* First the series. For $|t| < 1$ the binomial series gives $(1 - t^2)^{-1/2} = \sum_{j \ge 0} \binom{2j}{j} 4^{-j} t^{2j}$. Integrate it term by term from $0$ to $\rho$. With $k = 2j + 1$ this gives @eq:nstb-arcsin. Write $F(\rho) = \frac{2}{\pi} \arcsin \rho$ and $w^n_k = W^k[\mathrm{Maj}_n]$, with $w^n_k = 0$ for $k > n$. Then $\operatorname{Stab}_\rho[\mathrm{Maj}_n] = \sum_k w^n_k \rho^k$ by @eq:nstb-stability, the numbers $w^n_k$ lie in $[0, 1]$, and $\sum_k w^n_k = 1$.

Suppose that part 2 fails at some $k$. Then for some $\varepsilon > 0$ and some infinite set $N_0$ of odd numbers, $|w^n_k - c_k| \ge \varepsilon$ for all $n \in N_0$. Each sequence $(w^n_j)_n$ is bounded. Apply the theorem of Bolzano and Weierstrass to $j = 0, 1, 2, \dots$ in turn, and take the diagonal of the nested sets. This gives an infinite set $N_1 \subseteq N_0$ along which $w^n_j \to d_j$ for every $j$. Each finite sum of the $d_j$ is at most $1$.

Fix $|\rho| < 1$ and $J \ge 0$. The tail $\sum_{j > J} w^n_j \rho^j$ has the absolute value at most $|\rho|^{J+1} \sum_j w^n_j = |\rho|^{J+1}$, and in the same way $|\sum_{j > J} d_j \rho^j| \le |\rho|^{J+1}$. Along $N_1$ the first $J + 1$ terms converge, and part 1 gives the limit $F(\rho)$ of the whole sum. So $|F(\rho) - \sum_j d_j \rho^j| \le 2 |\rho|^{J+1}$. Let $J \to \infty$: $\sum_j d_j \rho^j = F(\rho) = \sum_j c_j \rho^j$ for all $|\rho| < 1$. A power series on $(-1, 1)$ fixes its coefficients, since the coefficient of $\rho^j$ is the $j$-th derivative at $0$ divided by $j!$. So $d_k = c_k$, against $|w^n_k - c_k| \ge \varepsilon$ on $N_1$.
:::

For $k = 1$, part 2 is the limit $W^1[\mathrm{Maj}_n] \to \frac{2}{\pi}$ that Chapter 1 found with Wallis's product. The sum of all $c_k$ is $1$. Each finite sum of the $c_k$ is at most $1$, as a limit of finite sums of weights. For $0 < \rho < 1$, $F(\rho) = \sum_k c_k \rho^k \le \sum_k c_k$, since $c_k \ge 0$, and $F(\rho) \to F(1) = 1$ as $\rho \to 1$. So in the limit no weight escapes to infinite levels, and about $64$ percent of it stays at level 1. @fig:nstb-weights compares the weights of $\mathrm{Maj}_9$ with the limits $c_k$.

For small $\delta$, $\arccos(1 - 2\delta)$ is close to $2\sqrt{\delta}$, since $\cos(2\sqrt{\delta}) = 1 - 2\delta + O(\delta^2)$. So for a small fixed $\delta$ and all large $n$, the majority changes its result with probability about $\frac{2}{\pi} \sqrt{\delta}$. This is much more than the $\delta$ of a dictator for small $\delta$, but much less than $\frac{1}{2}$.

::: example ex:nstb-majority-half (Majorities at the correlation one half)
A program computes the weights of $\mathrm{Maj}_n$ by @prop:wcub-majority and then @eq:nstb-stability at $\rho = \frac{1}{2}$.

| $n$ | $\operatorname{Stab}_{1/2}[\mathrm{Maj}_n]$ | Decimal |
| --- | --- | --- |
| $3$ | $\frac{13}{32}$ | $0.40625$ |
| $5$ | $\frac{769}{2048}$ | $0.37549$ |
| $7$ | $\frac{11869}{32768}$ | $0.36221$ |
| $9$ | $\frac{2979769}{8388608}$ | $0.35522$ |
| limit | $\frac{2}{\pi} \arcsin \frac{1}{2} = \frac{1}{3}$ | $0.33333$ |

These four values decrease toward $\frac{1}{3}$, but slowly. For $n = 3$, @ex:nstb-majority-three gives $\frac{3}{4} \cdot \frac{1}{2} + \frac{1}{4} \cdot \frac{1}{8} = \frac{13}{32}$.
:::

::: figure fig:nstb-weights {fig=d9-nstb-weights width=0.8}
The weights $W^k[\mathrm{Maj}_9]$ at the odd levels $k = 1, 3, 5, 7, 9$ as bars, and the limits $c_k$ of @eq:nstb-arcsin as dots. Each bar lies above its dot. The bars sum to $1$, and the five dots sum to less than $1$. The last bar is far above its dot, because it also holds the weight that the limit puts on the levels above $9$.
:::

The theorem holds also for even $n$, with any rule for ties. The product $\mathrm{Maj}_n(x) \mathrm{Maj}_n(y)$ differs from $h(S_n, T_n)$ only when a sum is $0$. By @thm:stirling, this has a probability at most $2 \binom{n}{n/2} 2^{-n}$, which tends to $0$.

::: pitfall pit:nstb-more-stable (The majority is not more stable than a dictator)
For each fixed $\delta$, @thm:nstb-majority gives the limit of $\operatorname{NS}_\delta[\mathrm{Maj}_n]$, and this limit tends to $0$ with $\delta$. It does not say that the majority is more stable than the dictator. For a small fixed $\delta$ and all large $n$, the majority changes with probability about $\frac{2}{\pi} \sqrt{\delta}$, and this is more than $\delta$. For $\delta = \frac{1}{10}$ the table of @sec:nstb-opening gives $0.176$ against $0.1$.
:::

::: check chk:nstb-majority

1. What is the limit of $\operatorname{NS}_{1/2}[\mathrm{Maj}_n]$? Explain it without a formula.
2. What is the limit of $\operatorname{Stab}_{-1/2}[\mathrm{Maj}_n]$?
3. Why are the weights of $\mathrm{Maj}_n$ at the even levels $0$?
:::
