---
title: Solutions
---

## Check yourself

::: answer chk:mjst-halfspaces

Part 3 gives $\Lambda_{-1/2}(\frac{1}{2}, \frac{1}{2}) = \frac{1}{4} + \frac{\arcsin(-1/2)}{2\pi} = \frac{1}{4} - \frac{1}{12} = \frac{1}{6}$. By @eq:mjst-reflection with $\rho = -\frac{1}{2}$, $\Lambda_{-1/2}(\frac{1}{2}, \frac{1}{2}) = \frac{1}{2} - \Lambda_{1/2}(\frac{1}{2}, \frac{1}{2}) = \frac{1}{2} - \frac{1}{3} = \frac{1}{6}$.
:::

::: answer chk:mjst-matrix

For $\rho < 0$, part 1 of @lem:mjst-matrix gives $J_{aa} = -\rho \varphi_\rho(s, t)/\varphi(s)^2 > 0$. So $a \mapsto J(a, \frac{1}{2})$ is convex, and this section changes its kind. On the diagonal the second derivative $2(1 - \rho) \varphi_\rho(s, s)/\varphi(s)^2$ stays positive, so $a \mapsto J(a, a)$ stays convex.
:::

::: answer chk:mjst-borell

Here $J(f(G), f(G')) = \mathbf{1}\{G \in H, G' \in H\}$, since $J(1, 1) = 1$ and $J(a, 0) = J(0, b) = 0$ by part 2 of @prop:mjst-lambda. So by part 1 of @prop:mjst-lambda the left side is $\Lambda_{1/2}(\frac{1}{2}, \frac{1}{2}) = \frac{1}{3}$, and the right side is $J(\frac{1}{2}, \frac{1}{2}) = \frac{1}{3}$ too. The halfspace gives equality. Steps 1 to 3 need values in $[\varepsilon, 1 - \varepsilon]$, so that the derivatives of $J$ stay bounded, and $1_H$ takes the values $0$ and $1$. Step 4 covers it: it applies Steps 1 to 3 to $\varepsilon + (1 - 2\varepsilon) 1_H$ and lets $\varepsilon \to 0$.
:::

::: answer chk:mjst-theorem

1. $\mathrm{Maj}_3 = \frac{1}{2}(x_1 + x_2 + x_3) - \frac{1}{2} x_1 x_2 x_3$, so $\hat{f}(\{1\}) = \frac{1}{4}$ and $\hat{f}(\{1, 2, 3\}) = -\frac{1}{4}$. Hence $\operatorname{Inf}_1^{\le 1}[f] = \frac{1}{16}$ and $\operatorname{Inf}_1[f] = \frac{1}{16} + \frac{1}{16} = \frac{1}{8}$.
2. Step 1 uses $\rho \ge 0$ when it bounds $s \rho^s$ by $\rho/(1 - \rho)$. For $\rho < 0$ it still holds after absolute values, with $\lvert \rho \rvert$ in place of $\rho$. Step 4 needs $\rho \ge 0$, since it uses part 1 of @cor:mjst-borell-stability. Steps 2, 3 and 5 hold for every $\rho$.
:::

::: answer chk:mjst-elections

Each vote is read wrongly with probability $\delta = 0.1$, so $\rho = 1 - 2\delta = 0.8$. By @thm:nstb-majority and @eq:mjst-agree the limit is $\frac{1}{2} + \frac{1}{\pi} \arcsin 0.8 = 0.79517$.
:::

::: answer chk:mjst-max-cut

For $f = x_1 x_2$, $\operatorname{Stab}_{-1/2}[f] = \frac{1}{4}$, so by @eq:mjst-accept it passes with probability $\frac{1}{2} - \frac{1}{8} = \frac{3}{8}$. For $f = -\mathrm{Maj}_3$, $\operatorname{Stab}_\rho[f] = \frac{3}{4} \rho + \frac{1}{4} \rho^3 = -\frac{13}{32}$, so it passes with probability $\frac{1}{2} + \frac{13}{64} = \frac{45}{64}$. This is above the bound $\frac{2}{3}$, but $\operatorname{Inf}_1^{\le 1}[-\mathrm{Maj}_3] = \frac{1}{4}$, so it fails the hypothesis for $k \ge 1$ and $\delta < \frac{1}{4}$. The function $x_1 x_2$ has $\operatorname{Inf}_i^{\le k} = 0$ for $k \le 1$ and $\operatorname{Inf}_i^{\le k} = 1$ for $k \ge 2$. So for $\delta < 1$ it satisfies the hypothesis only when the degree $k$ of the theorem is $0$ or $1$. Its probability $\frac{3}{8}$ is below $\frac{2}{3}$ in any case.
:::

::: answer chk:mjst-isoperimetry

$\gamma_2(D) = 1 - e^{-R^2/2} = \frac{1}{2}$ gives $R = \sqrt{2 \ln 2} = 1.17741$. Then $\gamma_2^+(D) = R e^{-R^2/2} = R/2 = 0.58871$. The bound is $I(\frac{1}{2}) = \varphi(0) = 0.39894$, which is smaller, as @cor:mjst-isoperimetry says.
:::

## Exercises

::: solution exr:mjst-lambda-ends

Let $s = \Phi^{-1}(a)$, $t = \Phi^{-1}(b)$, and write $V = \rho U + \sigma Z$ with $U$ and $Z$ independent standard normal and $\sigma = \sqrt{1 - \rho^2}$. As $\rho \to 1$, $V \to U$ at each point of the sample space. Where $U \ne t$, the indicator of $\{V \le t\}$ tends to that of $\{U \le t\}$, and $\Pr[U = t] = 0$. By dominated convergence, $\Lambda_\rho(a, b) \to \Pr[U \le s, U \le t] = \Phi(\min(s, t)) = \min(a, b)$. The cases $t = \pm \infty$ need no limit. For $\rho \to -1$, @eq:mjst-reflection gives $\Lambda_\rho(a, b) = a - \Lambda_{-\rho}(a, 1 - b) \to a - \min(a, 1 - b) = \max(a + b - 1, 0)$.
:::

::: solution exr:mjst-halfspace-given

$H$ has measure $\frac{1}{2}$, and by parts 1 and 3 of @prop:mjst-lambda the conditional probability is $\Lambda_\rho(\frac{1}{2}, \frac{1}{2})/\frac{1}{2} = \frac{1}{2} + \frac{\arcsin \rho}{\pi}$. This is $\frac{2}{3}$ for $\rho = \frac{1}{2}$ and $\frac{1}{3}$ for $\rho = -\frac{1}{2}$.
:::

::: solution exr:mjst-quotient-half

$\arccos(-\frac{1}{2}) = \frac{2\pi}{3}$, so $q(-\frac{1}{2}) = \frac{2/3}{3/4} = \frac{8}{9} = 0.88889$. By part 2 of @lem:mjst-quotient, $q^* = 0.87857 < \frac{8}{9}$. Part 1 also shows it: for $\theta = \frac{2\pi}{3}$ we have $\tan(\theta/2) = \sqrt{3} \ne \theta$. So $\rho^* \ne -\frac{1}{2}$, and $\rho^*$ is the only point of minimum.
:::

::: solution exr:mjst-product

$\hat{F}(\emptyset) = \frac{1}{2}$ and $\hat{F}(\{1, 2\}) = \frac{1}{2}$. For $\varepsilon = \frac{1}{100}$, $k(\varepsilon) = \lfloor 4.6052/4.3944 \rfloor = 1$, and $\operatorname{Inf}_i^{\le 1}[F] = 0 \le \varepsilon$ for all $i$. For $\varepsilon = 10^{-4}$, $k(\varepsilon) = \lfloor 9.2103/4.3944 \rfloor = 2$ and $\operatorname{Inf}_1^{\le 2}[F] = \frac{1}{4} > \varepsilon$. By @prop:nstb-stability, $\operatorname{Stab}_{0.9}[F] = \frac{1}{4} + \frac{0.81}{4} = 0.4525$, while $\Lambda_{0.9}(\frac{1}{2}, \frac{1}{2}) = \frac{1}{4} + \frac{\arcsin 0.9}{2\pi} = 0.42822$. There is no contradiction: $\psi(\frac{1}{100}) = 0.33162$ and $C_{0.9} = 39$, so the error term is $12.93$.
:::

::: solution exr:mjst-best-rational

$\arcsin \frac{1}{3} = 0.339837$, so the bound is $0.75 + 0.162260 = 0.91226$. The dictator has an influence $1$, so it fails the hypothesis $\operatorname{Inf}_i[f] \le \delta$ for each $\delta < 1$.
:::

::: solution exr:mjst-triangle

Two of the three vertices get the same sign, so a cut leaves at least one edge uncut, and the signs $+, +, -$ cut two edges. So $\mathrm{Opt}(\Gamma) = \frac{2}{3}$. For unit vectors, $0 \le \lvert v_1 + v_2 + v_3 \rvert^2 = 3 + 2 \sum \langle v_i, v_j \rangle$, with the sum over the three edges. So the sum is at least $-\frac{3}{2}$, and
$$ \frac{1}{3} \sum \frac{1 - \langle v_i, v_j \rangle}{2} \le \frac{1}{3} \cdot \frac{3 + 3/2}{2} = \frac{3}{4} . $$
Three unit vectors in a plane at the angles $\frac{2\pi}{3}$ to each other have the sum $0$ and reach this value. So $\mathrm{SDP}(\Gamma) = \frac{3}{4}$, and $\mathrm{Opt}/\mathrm{SDP} = \frac{8}{9} = 0.889$. This is $q(-\frac{1}{2})$ of @exr:mjst-quotient-half, above $q^* = 0.87857$.
:::

::: solution exr:mjst-quotient-digits

Let $k(\theta) = 1 - \cos\theta - \theta \sin\theta$. Start with $[\frac{\pi}{2}, \pi]$, where $k$ changes sign from $-$ to $+$, and halve the interval $50$ times by the sign of $k$ at the middle. Then $\theta^* = 2.331122$ and $q^* = 2\theta^*/(\pi(1 - \cos\theta^*)) = 0.878567$. The test `TestQuotient` in `examples/D9/stablest` does this.
:::

::: solution exr:mjst-complement

$\Pr[G \notin A, G' \notin A] = 1 - \Pr[G \in A] - \Pr[G' \in A] + \Pr[G \in A, G' \in A]$, and $G$ and $G'$ both have the law $\gamma_n$. The two half-lines form the complement of the interval $I$ of @ex:mjst-two-sets, of measure $\frac{1}{2}$. So their stability is $1 - 1 + 0.27660 = 0.27660$, the same as for $I$.
:::

::: solution exr:mjst-not-boolean

Take the constant $f = \mu$. Its influences are $0$, and $\operatorname{Stab}_\rho[f] = \mu^2$. By @eq:mjst-angle with $s = t = \Phi^{-1}(\mu)$, $\Lambda_\rho(\mu, \mu) - \mu^2$ is $\frac{1}{2\pi}$ times the integral of a positive function over $[0, \arcsin\rho]$, which is positive for $\rho > 0$.
:::

::: solution exr:mjst-not-concave

The Hessian $H(p)$ is symmetric with a negative determinant, so it has a positive eigenvalue $\lambda$, with a unit eigenvector $e$. Let $g(\tau) = u(p + \tau e)$. Then $g''(0) = e^{\top} H(p) e = \lambda > 0$, and $g''$ is continuous, so $g'' > 0$ on some interval $[-c, c]$. There $g$ is strictly convex, so $g(0) < \frac{1}{2}(g(-c) + g(c))$. A concave $u$ on a disc round $p$ that contains $p \pm c e$ would give $g(0) \ge \frac{1}{2}(g(-c) + g(c))$. For smaller discs, use a smaller $c$.
:::

::: solution exr:mjst-few-coordinates

By @def:mjst-low-degree,
$$ \sum_{i = 1}^n \operatorname{Inf}_i^{\le k}[f] = \sum_{0 < \lvert S \rvert \le k} \lvert S \rvert \, \hat{f}(S)^2 \le k \sum_{S \ne \emptyset} \hat{f}(S)^2 = k \operatorname{Var}(f) , $$
by @thm:wcub-parseval. A Boolean $f$ has $\operatorname{Var}(f) \le \mathbb{E}[f^2] = 1$. If more than $k/\delta$ coordinates had $\operatorname{Inf}_i^{\le k}[f] > \delta$, the sum would exceed $k$.
:::

::: solution exr:mjst-signed

Let $F = \frac{1}{2}(1 + f)$, with values in $[0, 1]$, the mean $\frac{1}{2}$ and $\operatorname{Inf}_i[F] = \frac{1}{4} \operatorname{Inf}_i[f] \le \varepsilon$. For a $\rho$-correlated pair, $\mathbb{E}[f(x) f(y)] = 4 \mathbb{E}[F(x) F(y)] - 2 \mathbb{E}[F(x)] - 2\mathbb{E}[F(y)] + 1 = 4 \operatorname{Stab}_\rho[F] - 1$. By @thm:mjst-majority-stablest and part 3 of @prop:mjst-lambda, this is at most $4(\frac{1}{4} + \frac{\arcsin\rho}{2\pi}) - 1 + 4 C_\rho \psi(\varepsilon) = \frac{2}{\pi} \arcsin \rho + 4 C_\rho \psi(\varepsilon)$.
:::

::: solution exr:mjst-half-lines

For values in $\{0, 1\}$, part 2 of @prop:mjst-lambda gives $\Lambda_\rho(1, 1) = 1$ and $\Lambda_\rho(1, 0) = \Lambda_\rho(0, 1) = \Lambda_\rho(0, 0) = 0$. So the left side of @eq:mjst-borell is $\Pr[G \in A, G' \in B]$ for $f = 1_A$ and $g = 1_B$, and the right side is $\Lambda_\rho(a, b)$. For two half-lines in the same direction, part 1 of @prop:mjst-lambda gives equality. For $B = [-t, \infty)$, $\Pr[G' \in B] = 1 - \Phi(-t) = b$, and the pair $(G, -G')$ is $(-\rho)$-correlated. So $\Pr[G \le s, G' \ge -t] = \Pr[G \le s, -G' \le t] = \Lambda_{-\rho}(a, b)$. By @eq:mjst-derivatives,
$$ \Lambda_\rho(a, b) - \Lambda_{-\rho}(a, b) = \int_{-\rho}^{\rho} \varphi_r(s, t) \, dr > 0 . $$
:::

::: solution exr:mjst-surface-limit

Let $s = \Phi^{-1}(a)$ and $\theta = \arccos \rho$. Step 4 of the proof of @cor:mjst-isoperimetry gives
$$ a - \Lambda_\rho(a, a) = \frac{1}{2\pi} \int_0^\theta e^{-s^2/(1 + \cos v)} \, dv . $$
The integrand is continuous with the value $e^{-s^2/2}$ at $v = 0$, so the integral is $\theta e^{-s^2/2} (1 + o(1))$ as $\theta \to 0$. Also $1 - \rho = 1 - \cos\theta = 2\sin^2(\theta/2)$, so $\theta/\sqrt{1 - \rho} \to \sqrt{2}$. Hence the quotient tends to $\sqrt{2} \, e^{-s^2/2}/(2\pi) = \varphi(s)/\sqrt{\pi} = I(a)/\sqrt{\pi}$. For $a = 0.3$ and $\rho = 1 - 10^{-6}$ a sum by the midpoint rule gives $0.196165$, against the limit $0.196165$.
:::

::: solution exr:mjst-tightness

*Part 1.* First let $m = 2r$. The middle value $\binom{2r}{r} 4^{-r}$ is the largest, and it equals $p_r = \prod_{j=1}^r \frac{2j - 1}{2j}$. Since $(2j - 1)(2j + 1) \le (2j)^2$,
$$ p_r^2 \le \prod_{j=1}^r \frac{2j - 1}{2j} \cdot \frac{2j}{2j + 1} = \frac{1}{2r + 1} . $$
So $p_r \le 1/\sqrt{2r + 1} \le 1/\sqrt{m}$. For $m = 2r + 1$ the largest value is $\binom{2r+1}{r} 2^{-2r-1} = p_r \cdot \frac{2r + 1}{2r + 2} \le p_r \le 1/\sqrt{2r + 1} = 1/\sqrt{m}$. Let $S_{-i}$ be the sum of the $x_j$ with $j \ne i$, and $c = u\sqrt{n}$. The value $f_n(x)$ changes with $x_i$ exactly when $S_{-i} - 1 \le c < S_{-i} + 1$, that is when $S_{-i} \in (c - 1, c + 1]$. The values of $S_{-i}$ differ by multiples of $2$, so at most one lies in this interval. With $m = n - 1$, the probability of a change is at most $1/\sqrt{n - 1}$. For a function with values $0$ and $1$, $\operatorname{Inf}_i[f_n]$ is a quarter of this probability, so $\operatorname{Inf}_i[f_n] \le 1/\sqrt{n - 1}$.

*Part 2.* Let $(x, y)$ be $\rho$-correlated. The pairs $(x_i, y_i)$ are independent, with the means $0$, the variances $1$ and the covariance $\rho$. By @thm:lind-multivariate, $(S_n/\sqrt{n}, S'_n/\sqrt{n})$ converges weakly to $(U, V)$, with $S_n = \sum x_i$ and $S'_n = \sum y_i$. The boundary of the quadrant $\{U \le u, V \le u\}$ lies on two lines, a null set for the law of $(U, V)$, since $\lvert \rho \rvert < 1$. So the probability of the quadrant converges, and $\operatorname{Stab}_\rho[f_n] = \Pr[S_n \le c, S'_n \le c] \to \Lambda_\rho(\mu, \mu)$. In the same way $\mathbb{E}[f_n] = \Pr[S_n \le c] \to \Phi(u) = \mu$.
:::

::: solution exr:mjst-lean-dictator

The pairs with $x \ne y$ are $(\mathrm{false}, \mathrm{true})$ and $(\mathrm{true}, \mathrm{false})$, each of weight $\frac{1 - \rho}{4}$. Their sum is $\frac{1 - \rho}{2}$. In Lean, `simp` writes out the two sums over `Bool` and decides the four conditions, and `ring` finishes. Lean with Mathlib accepts this proof.

```lean
theorem dictator_accept (ρ : ℝ) :
    ∑ x : Bool, ∑ y : Bool, (if x = y then (0 : ℝ) else w ρ x y) = (1 - ρ) / 2 := by
  simp [w]
  ring
```
:::
