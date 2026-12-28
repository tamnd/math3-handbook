---
title: "Optimal stopping"
---

In a stopping problem the only control is the choice of a time. The holder of an American put may sell a stock at the price $K$ at any time she chooses. If she sells when the price is $x < K$, she gains $K - x$. When should she sell?

Let $I \subseteq \mathbb{R}$ be an open interval, and let $b$ and $\sigma$ satisfy @eq:ssde-lipschitz on $\mathbb{R}$. For $x \in I$ let $X = X^x$ be the solution of $dX = b(X) \, dt + \sigma(X) \, dB$ with $X_0 = x$ (@thm:ssde-existence), and assume that every path of $X$ stays in $I$. The generator is $\mathcal{L} \varphi = b \varphi' + \frac12 \sigma^2 \varphi''$. Let $r > 0$ be a rate of discount.

::: definition def:hjb-optimal-stopping (Optimal stopping)
Let $g : I \to \mathbb{R}$ be continuous and bounded, the reward. For a stopping time $\tau$ with values in $[0, \infty]$, the reward of stopping at $\tau$ is $\mathbb{E} \big[ e^{-r \tau} g(X^x_\tau) \mathbf{1}_{\tau < \infty} \big]$. The problem of **optimal stopping** is to find
$$ V(x) = \sup_{\tau} \mathbb{E} \big[ e^{-r \tau} g(X^x_\tau) \mathbf{1}_{\tau < \infty} \big] , $$ {#eq:hjb-stopping-value}
the supremum over all stopping times, and a stopping time that attains it.
:::

On $\{\tau = \infty\}$ the holder never stops and gains nothing. Stopping at once gives $V \ge g$. Waiting a short time $h$ gives, by a principle of dynamic programming, $V \ge \mathbb{E} [e^{-r h} V(X_h)]$, and for a smooth $V$ this means $\mathcal{L} V - r V \le 0$, with equality where waiting is optimal. The verification theorem below does not use this heuristic.

::: definition def:hjb-variational-inequality (Variational inequality)
Let $c_1 < \dots < c_k$ be points of $I$. A function $w : I \to \mathbb{R}$ is *piecewise $C^2$ with the corners $c_i$* if $w \in C^1(I)$ and the restriction of $w$ to the closure in $I$ of each interval of $I \setminus \{c_1, \dots, c_k\}$ is $C^2$ up to the ends. Such a $w$ solves the *variational inequality* of the problem if
$$ w \ge g \text{ on } I , \qquad \mathcal{L} w - r w \le 0 \text{ on } I \setminus \{c_i\} , \qquad (\mathcal{L} w - r w)(w - g) = 0 \text{ on } I \setminus \{c_i\} . $$ {#eq:hjb-variational}
:::

The set where $w > g$ is the continuation region, and its complement is the stopping region. A solution is in general not $C^2$ at the edge between them, so we first extend Itô's formula to functions with corners.

::: lemma lem:hjb-ito-c1 (Itô's formula with corners)
Let $x \in I$, and let $X = x + \int_0^\cdot \beta_s \, ds + \int_0^\cdot \varsigma_s \, dB_s$, with $\beta$ and $\varsigma$ progressive and locally bounded, be a continuous semimartingale whose paths stay in $I$. So $d\langle X \rangle_s = \varsigma_s^2 \, ds$.

1. For every $c \in I$, $\int_0^t \mathbf{1}_{X_s = c} \, \varsigma_s^2 \, ds = 0$ for all $t$, almost surely.
2. Let $w$ be piecewise $C^2$ with the corners $c_i$, and give $w''(c_i)$ any values. Then, almost surely, for all $t \ge 0$,
$$ w(X_t) = w(X_0) + \int_0^t w'(X_s) \, dX_s + \frac12 \int_0^t w''(X_s) \, \varsigma_s^2 \, ds . $$
:::

::: proof
(1) For small $\varepsilon > 0$, let $h_\varepsilon$ be continuous with $0 \le h_\varepsilon \le 1$, $h_\varepsilon = 1$ on $[c - \varepsilon, c + \varepsilon]$ and $h_\varepsilon = 0$ outside $[c - 2 \varepsilon, c + 2 \varepsilon]$. Let $\psi_\varepsilon(x) = \int_c^x \int_c^y h_\varepsilon(z) \, dz \, dy$. Then $\psi_\varepsilon \in C^2(\mathbb{R})$, $\lvert \psi_\varepsilon' \rvert \le 4 \varepsilon$ and $\lvert \psi_\varepsilon(x) \rvert \le 4 \varepsilon \lvert x - c \rvert$. Itô's formula (@thm:itof-ito) gives
$$ \frac12 \int_0^t h_\varepsilon(X_s) \, \varsigma_s^2 \, ds = \psi_\varepsilon(X_t) - \psi_\varepsilon(x) - \int_0^t \psi_\varepsilon'(X_s) \, dX_s . $$
As $\varepsilon \to 0$, the first two terms on the right tend to $0$ for every path, and the last tends to $0$ in probability by @thm:itoi-dominated (with the bound $\lvert \psi_\varepsilon' \rvert \le 1$), hence almost surely along a subsequence. The left side is at least $\frac12 \int_0^t \mathbf{1}_{X_s = c} \varsigma_s^2 \, ds \ge 0$. So this integral is $0$ almost surely for each $t$, and then for all $t$, since it increases with $t$.

(2) Let $k = w''$ off the corners; it is continuous on each closed piece and may jump at the $c_i$. Fix a point $x_0 \in I$. Let $\varepsilon > 0$ be so small that the intervals $[c_i - \varepsilon, c_i + \varepsilon]$ are disjoint and lie in $I$. Let $k_\varepsilon$ be the continuous function on $I$ that equals $k$ outside the intervals $(c_i - \varepsilon, c_i + \varepsilon)$ and is linear on each of them. Let $w_\varepsilon \in C^2(I)$ solve $w_\varepsilon'' = k_\varepsilon$ with $w_\varepsilon(x_0) = w(x_0)$ and $w_\varepsilon'(x_0) = w'(x_0)$. On each compact $[\alpha, \beta] \subset I$ the $k_\varepsilon$ are bounded uniformly and tend to $k$ off the corners. Since $w'(x) = w'(x_0) + \int_{x_0}^x k$, $w_\varepsilon' \to w'$ and $w_\varepsilon \to w$ uniformly on $[\alpha, \beta]$. Itô's formula (@thm:itof-ito, with $U = I$) holds for $w_\varepsilon$:
$$ w_\varepsilon(X_t) = w_\varepsilon(x) + \int_0^t w_\varepsilon'(X_s) \, dX_s + \frac12 \int_0^t k_\varepsilon(X_s) \, \varsigma_s^2 \, ds . $$
Take compact intervals $[\alpha_m, \beta_m] \subset I$ that increase to $I$ with $x$ inside, and let $\tau_m$ be the first time that $X$ leaves $(\alpha_m, \beta_m)$. Each path stays on $[0, t]$ in a compact subset of $I$, so $\tau_m > t$ for large $m$. Fix $m$ and replace $t$ by $t \wedge \tau_m$. The left side tends to $w(X_{t \wedge \tau_m})$. The stochastic integral is $\int_0^t \mathbf{1}_{s \le \tau_m} w_\varepsilon'(X_s) \, dX_s$ (@prop:itoi-stopping (3)), whose integrand is bounded by $\sup_\varepsilon \max_{[\alpha_m, \beta_m]} \lvert w_\varepsilon' \rvert < \infty$, so it tends to $\int_0^{t \wedge \tau_m} w'(X_s) \, dX_s$ in probability by @thm:itoi-dominated. The last integral tends to $\frac12 \int_0^{t \wedge \tau_m} k(X_s) \varsigma_s^2 \, ds$ for almost every path, by dominated convergence (@thm:mct-dominated), since by (1) the times when $X_s$ is a corner have measure $0$ for $\varsigma_s^2 \, ds$. For the same reason the values $w''(c_i)$ do not matter. Both sides are continuous in $t$, so the identity at $t \wedge \tau_m$ holds for all $t$ at once, and $m \to \infty$ gives the claim.
:::

::: theorem thm:hjb-stopping-verification (Verification for optimal stopping)
Let $w$ be bounded and piecewise $C^2$ with the corners $c_i$, where $\sigma(c_i) \ne 0$ for every $i$.

1. If $w \ge g$ on $I$ and $\mathcal{L} w - r w \le 0$ on $I \setminus \{c_i\}$, then $w \ge V$.
2. If moreover $\mathcal{L} w - r w = 0$ on $D \setminus \{c_i\}$, where $D = \{x \in I : w(x) > g(x)\}$, then $w = V$, and the first exit time $\tau_D = \inf\{t \ge 0 : X_t \notin D\}$ is optimal.
:::

::: proof
Fix $x \in I$ and a stopping time $\tau$. Let $\alpha_m \downarrow \inf I$ and $\beta_m \uparrow \sup I$ with $x \in (\alpha_m, \beta_m)$, and let $\tau_m$ be the first time that $X$ leaves $(\alpha_m, \beta_m)$, or $m$ if this is earlier. On each interval $[0, t]$ a path stays in a compact subset of $I$, so $\tau_m \to \infty$.

By @lem:hjb-ito-c1 (2) and Itô's product rule (@thm:itof-product) with the process $e^{-r t}$ of finite variation,
$$ e^{-r t} w(X_t) = w(x) + \int_0^t e^{-r s} (\mathcal{L} w - r w)(X_s) \, ds + \int_0^t e^{-r s} w'(X_s) \sigma(X_s) \, dB_s . $$ {#eq:hjb-stopping-ito}
The drift integrand is defined except at the times with $X_s = c_i$. By @lem:hjb-ito-c1 (1) these times have $\sigma(c_i)^2 \, ds$ measure $0$, and $\sigma(c_i) \ne 0$, so they have Lebesgue measure $0$. Up to $\tau_m$ the integrand of the stochastic integral is bounded, so the stopped integral at $\tau \wedge \tau_m$ has the mean $0$ (@thm:itoi-integral, @prop:itoi-stopping (3)). Under the hypotheses of part 1,
$$ \mathbb{E} \big[ e^{-r (\tau \wedge \tau_m)} w(X_{\tau \wedge \tau_m}) \big] \le w(x) . $$
Let $m \to \infty$. On $\{\tau < \infty\}$ the variable inside tends to $e^{-r \tau} w(X_\tau)$. On $\{\tau = \infty\}$ it tends to $0$, since $w$ is bounded and $r > 0$. By dominated convergence, $\mathbb{E} [e^{-r \tau} w(X_\tau) \mathbf{1}_{\tau < \infty}] \le w(x)$, and $w \ge g$ gives $\mathbb{E} [e^{-r \tau} g(X_\tau) \mathbf{1}_{\tau < \infty}] \le w(x)$. So $V \le w$.

For part 2, take $\tau = \tau_D$. For $s < \tau_D$ the state lies in $D$, where $\mathcal{L} w - r w = 0$ off the corners, so the drift integral in @eq:hjb-stopping-ito vanishes up to $\tau_D$, and the inequality above is an equality. In the limit, $\mathbb{E} [e^{-r \tau_D} w(X_{\tau_D}) \mathbf{1}_{\tau_D < \infty}] = w(x)$. The set $D$ is open, since $w$ and $g$ are continuous, so on $\{\tau_D < \infty\}$ the state $X_{\tau_D}$ is not in $D$, and $w(X_{\tau_D}) = g(X_{\tau_D})$. So the reward of $\tau_D$ is $w(x)$, and with part 1, $w(x) = V(x)$.
:::

The put lives on the price $dX = r X \, dt + \sigma X \, dB$ of a stock whose mean return is the interest rate $r$, the price under the pricing measure of Chapter 11. Here $I = (0, \infty)$ and the paths stay in $I$ by @prop:ssde-gbm. The reward is $g(x) = (K - x)^+$, which is continuous and bounded on $I$.

::: proposition prop:hjb-perpetual-put (The perpetual American put)
Let $r > 0$, $\sigma > 0$, $K > 0$, and put $\gamma = 2 r / \sigma^2$ and $x^* = \gamma K / (1 + \gamma)$. The value of the perpetual American put is
$$ V(x) = \begin{cases} K - x , & 0 < x \le x^* , \\ (K - x^*) (x / x^*)^{-\gamma} , & x > x^* , \end{cases} $$ {#eq:hjb-put-value}
and it is optimal to sell at the first time that the price is at most $x^*$.
:::

::: proof
Let $w$ be the right side of @eq:hjb-put-value. It is $C^2$ on $(0, x^*]$ and on $[x^*, \infty)$, and $0 \le w \le K$.

*Smooth fit.* Both pieces are $K - x^*$ at $x^*$. The derivative from the left is $-1$, and from the right it is $-\gamma (K - x^*)/x^*$. These agree exactly when $\gamma (K - x^*) = x^*$, that is, when $x^* = \gamma K/(1 + \gamma)$. So $w \in C^1(0, \infty)$, and $w$ is piecewise $C^2$ with the corner $x^*$, where $\sigma x^* \ne 0$.

*The equation.* For a power $x^p$, $\mathcal{L} x^p - r x^p = (r p + \frac12 \sigma^2 p (p - 1) - r) x^p$. The factor is $(p - 1)(\frac12 \sigma^2 p + r)$, which vanishes at $p = -\gamma$. So $\mathcal{L} w - r w = 0$ on $(x^*, \infty)$. On $(0, x^*)$, $\mathcal{L} w - r w = -r x - r (K - x) = -r K < 0$.

*The obstacle.* On $(0, x^*]$, $w(x) = K - x = g(x)$, since $x \le x^* < K$. On $[x^*, \infty)$ let $h(x) = w(x) - (K - x)$. Then $h(x^*) = 0$, $h'(x^*) = 0$ by the smooth fit, and $h'' = w'' > 0$, so $h > 0$ on $(x^*, \infty)$. Also $w > 0$ there. So $w \ge g$, with $D = \{w > g\} = (x^*, \infty)$.

@thm:hjb-stopping-verification gives $w = V$, and $\tau_D = \inf\{t : X_t \le x^*\}$ is optimal.
:::

The condition that $w$ is $C^1$ at the edge of the stopping region is the principle of *smooth fit*. It picked the level $x^*$ among all the levels for which the formula makes sense; @exr:hjb-put-convex shows that every other level gives less. @fig:hjb-put shows the value.

::: example ex:hjb-put (A put with the level 71.43)
Let $r = 0.05$, $\sigma = 0.2$ and $K = 100$. Then $\gamma = 0.1/0.04 = 2.5$ and $x^* = 250/3.5 = 71.43$. For the price $x = 100$, @eq:hjb-put-value gives $V(100) = (100 - 71.43)(100/71.43)^{-2.5} = 28.571 \cdot 1.4^{-2.5} = 12.32$. The holder waits until the price falls to $71.43$, and then sells. The functions `PutBoundary` and `PutValue` of `examples/P6/control` return $71.4286$ and $12.3200$.
:::

::: figure fig:hjb-put {fig=p6-hjb-put width=0.75}
The perpetual American put with $r = 0.05$, $\sigma = 0.2$, $K = 100$. The value $V$ (thick) and the payoff $(K - x)^+$ (thin) against the price $x$. They meet at the level $x^* = 71.43$ (the dashed line) with the same slope $-1$. Above $x^*$ the value is larger than the payoff, and the holder waits.
:::

For a level $\ell \le x$, the first time $\tau_\ell$ that the price reaches $\ell$ has $\mathbb{E} \, e^{-r \tau_\ell} = (x/\ell)^{-\gamma}$, so stopping at $\tau_\ell$ gives $(K - \ell)(x/\ell)^{-\gamma}$ (@exr:hjb-put-convex). The function `PutStopSim` of `examples/P6/control` estimates this payoff by simulation up to a finite horizon, and @exr:hjb-compute compares the two.

::: check chk:hjb-stopping
1. Find $x^*$ and $V(x^*)$ for $r = 0.08$, $\sigma = 0.4$ and $K = 1$.
2. In @thm:hjb-stopping-verification, where does the proof use that $r > 0$ and that $w$ is bounded?
:::
