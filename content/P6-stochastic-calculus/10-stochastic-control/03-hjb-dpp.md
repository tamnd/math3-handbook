---
title: "Dynamic programming"
---

Bellman's idea is to cut a problem at an intermediate time $t + h$. Whatever the controller did before $t + h$, from then on she faces the problem from $(t + h, X_{t + h})$, whose least cost is $v(t + h, X_{t + h})$. So the best she can do is to minimize the cost up to $t + h$ plus this value. @fig:hjb-dpp shows the cut.

::: figure fig:hjb-dpp {fig=p6-hjb-dpp width=0.95 panels=2}
The cut of the dynamic programming principle for the regulator with $a = 0$, $b = q = r = 1$, $\sigma = 0.5$, $T = 1$, $g_T = 0$ of Section 10.5, where $v(s, y) = \tanh(1 - s) \, y^2 + 0.25 \log \cosh(1 - s)$. (a) Five paths from $(0, 1)$ under the optimal feedback, solid up to the cut at $s = 0.4$ (the vertical line) and thin after it. (b) The value $y \mapsto v(0.4, y)$ with dots at the five states at the cut.
:::

In this section we assume more than @eq:hjb-lipschitz:

$$ \begin{gathered} U \text{ is compact; } b, \sigma, f \text{ are bounded, continuous, and Lipschitz in } x \text{ uniformly in } u; \\ g \text{ is bounded and Lipschitz.} \end{gathered} $$ {#eq:hjb-bounded}

Then every control is bounded, hence admissible and of finite cost by @prop:hjb-state, and $v$ is bounded.

::: theorem thm:hjb-dpp (Dynamic programming principle, stated)
Assume @eq:hjb-bounded. Then $v$ is continuous on $[0, T] \times \mathbb{R}^n$, and for $0 \le t < T$, $0 \le h \le T - t$ and $x \in \mathbb{R}^n$
$$ v(t, x) = \inf_u \mathbb{E} \Big[ \int_t^{t + h} f(X_s, u_s) \, ds + v(t + h, X_{t + h}) \Big] , \qquad X = X^{t, x, u} , $$ {#eq:hjb-dpp}
where the infimum is over all controls on $[t, T]$.
:::

Fleming and Soner [@flemingsoner2006, Chapter IV] and Pham [@pham2009, Chapter 3] prove the theorem. We name the **dynamic programming principle** @eq:hjb-dpp and explain where its proof is hard. For "$\ge$", take any control and condition on $\mathcal{F}_{t + h}$. Given $\mathcal{F}_{t + h}$, the cost after $t + h$ is the cost of a control from the random start $(t + h, X_{t + h})$, so it is at least $v(t + h, X_{t + h})$. Making this precise needs regular conditional laws on the space of paths. For "$\le$", one runs a control up to $t + h$ and then switches to a control that is nearly optimal from $(t + h, X_{t + h})$. This control must be chosen as a function of the random state $X_{t + h}$, and the function must be measurable, or the switched process is not a control. A theorem of measurable selection supplies such a choice, or, under @eq:hjb-bounded, a partition of $\mathbb{R}^n$ into small Borel sets together with the continuity of $v$. When the equation below has a smooth solution with an optimal Markov control, @exr:hjb-dpp-inequality proves @eq:hjb-dpp without either tool.

The principle turns into an equation when $h \to 0$. The operator in it is the generator of the diffusion with the control frozen at $u$:
$$ \mathcal{L}^u \varphi(x) = b(x, u) \cdot \nabla \varphi(x) + \frac12 \operatorname{tr} \big( \sigma \sigma^{\top}(x, u) \, D^2 \varphi(x) \big) , $$ {#eq:hjb-generator}
where $\nabla \varphi$ and $D^2 \varphi$ are the gradient and the Hessian of $\varphi$ in $x$. For a function $w(t, x)$, $\mathcal{L}^u w$ acts on $x$.

::: definition def:hjb-equation (The equation of Hamilton, Jacobi and Bellman)
The **Hamilton-Jacobi-Bellman equation** of the problem is
$$ \partial_t w(t, x) + \inf_{u \in U} \big( \mathcal{L}^u w(t, x) + f(x, u) \big) = 0 \quad \text{on } [0, T) \times \mathbb{R}^n , \qquad w(T, x) = g(x) . $$ {#eq:hjb-hjb}
:::

For a problem of maximization the infimum becomes a supremum. The function $H(x, p, A) = \inf_{u \in U} \big( b(x, u) \cdot p + \frac12 \operatorname{tr}(\sigma \sigma^{\top}(x, u) A) + f(x, u) \big)$ is the Hamiltonian, and the equation reads $\partial_t w + H(x, \nabla w, D^2 w) = 0$.

::: proposition prop:hjb-derivation (The value solves the equation)
Assume @eq:hjb-bounded and the principle @eq:hjb-dpp. If $v \in C^{1, 2}([0, T) \times \mathbb{R}^n)$ and $\partial_t v$, $\nabla v$ and $D^2 v$ are bounded, then $v$ solves @eq:hjb-hjb.
:::

::: proof
The final condition $v(T, \cdot) = g$ is part of @def:hjb-value-function. Fix $t < T$ and $x$, and let $0 < h < T - t$. For a control $u$ with the state $X$, Itô's formula (@cor:itof-time, for the processes after the time $t$) gives
$$ v(t + h, X_{t + h}) = v(t, x) + \int_t^{t + h} \big( \partial_t v + \mathcal{L}^{u_s} v \big)(s, X_s) \, ds + \int_t^{t + h} \nabla v(s, X_s)^{\top} \sigma(X_s, u_s) \, dB_s . $$
Strictly, @cor:itof-time asks for a function on $\mathbb{R} \times \mathbb{R}^n$. On $[0, t + h] \times \mathbb{R}^n$ the function $v$ agrees with one. To get it, reflect $v$ in the time at $0$ and at $t + h$, as in Section 3.4. Then multiply it by a smooth function of the time that is $1$ on $[0, t + h]$ and vanishes near the ends of the larger interval. The integrand of the stochastic integral is bounded, so the integral has the mean $0$ (@thm:itoi-integral). With $\Gamma(s, y, u) = \partial_t v(s, y) + \mathcal{L}^u v(s, y) + f(y, u)$ we get
$$ \mathbb{E} \Big[ \int_t^{t + h} f(X_s, u_s) \, ds + v(t + h, X_{t + h}) \Big] - v(t, x) = \mathbb{E} \int_t^{t + h} \Gamma(s, X_s, u_s) \, ds . $$ {#eq:hjb-derivation-step}
The function $\Gamma$ is continuous and bounded on $[0, t + h] \times \mathbb{R}^n \times U$.

*The infimum is at least $0$.* Take a constant control $u_s = u$. By @eq:hjb-dpp the left side of @eq:hjb-derivation-step is at least $0$. Divide by $h$ and let $h \to 0$. Since $\Gamma(s, X_s, u) \to \Gamma(t, x, u)$ as $s \downarrow t$ for every path, dominated convergence (@thm:mct-dominated) gives $\Gamma(t, x, u) \ge 0$. This holds for every $u \in U$.

*The infimum is at most $0$.* Let $G(s, y) = \inf_{u \in U} \Gamma(s, y, u)$. As $U$ is compact, $\Gamma$ is uniformly continuous on $[0, t + h] \times \bar D \times U$ for each closed ball $\bar D$, so $G$ is continuous; it is bounded by $\lVert \Gamma \rVert$. Let $\varepsilon > 0$. By @eq:hjb-dpp there is a control $u^h$ with the state $X^h$ whose left side in @eq:hjb-derivation-step is at most $\varepsilon h$. As $\Gamma \ge G$,
$$ \varepsilon \ge \frac1h \, \mathbb{E} \int_t^{t + h} G(s, X^h_s) \, ds . $$
Let $K$ bound $\lvert b \rvert$ and $\lvert \sigma \rvert$. By the inequality of Cauchy and Schwarz, Doob's inequality @eq:ctm-doob-lp and the isometry @cor:itoi-isometry, $\mathbb{E} \sup_{t \le s \le t + h} \lvert X^h_s - x \rvert^2 \le 2 K^2 h^2 + 8 K^2 h$, whatever the control. For $\delta > 0$ let $\omega(\delta, h)$ be the largest value of $\lvert G(s, y) - G(t, x) \rvert$ for $t \le s \le t + h$ and $\lvert y - x \rvert \le \delta$. Splitting on the event $\{\sup_s \lvert X^h_s - x \rvert > \delta\}$ and using the inequality of Chebyshev,
$$ \Big\lvert \frac1h \, \mathbb{E} \int_t^{t + h} G(s, X^h_s) \, ds - G(t, x) \Big\rvert \le \omega(\delta, h) + 2 \lVert \Gamma \rVert \frac{2 K^2 h^2 + 8 K^2 h}{\delta^2} . $$
Let $h \to 0$ and then $\delta \to 0$. The right side tends to $0$ by the continuity of $G$, so $G(t, x) \le \varepsilon$. As $\varepsilon$ is arbitrary, $G(t, x) \le 0$.

The two parts give $G(t, x) = 0$, which is @eq:hjb-hjb at $(t, x)$.
:::

The proposition needs a smooth value, and values are often not smooth (Section 10.8). The verification theorem of the next section does not use @thm:hjb-dpp, and neither do Sections 10.5 to 10.7.

::: check chk:hjb-dpp
1. Write @eq:hjb-hjb for $n = m = 1$, $b(x, u) = u$, $\sigma = 1$, $U = [-1, 1]$, $f = x^2$ and $g = 0$, and find the minimizing $u$ in terms of $\partial_x w$.
2. In the proof, why does the first part use only constant controls, while the second part needs a control that depends on $h$?
:::
