---
title: Huber's theorem
---

For exactly normal data the mean is the best estimate of the center, and for contaminated data it can be very poor. Which equation is best if a share $\varepsilon$ of the data is wrong? Peter Huber answered this in 1964 [@huber1964]. Again $k$ is a cut, not a dimension.

## The game

Let $X_i = \theta_0 + Y_i$, where the $Y_i$ are independent with the law $F$. The scale is known. The **contamination neighbourhood** of the normal law with the share $\varepsilon \in (0, 1)$ is
$$ \mathcal{P}_\varepsilon = \{ (1 - \varepsilon) \Phi + \varepsilon G : G \text{ a law on } \mathbb{R}, \text{ symmetric about } 0 \} . $$ {#eq:mzes-neighbourhood}
We write $\Phi$ for the law $N(0, 1)$ too. The statistician chooses an odd measurable function $\psi$ and solves $\sum_i \psi(X_i - \theta) = 0$. Then nature chooses $G$. With $\lambda_F(s) = E_F \, \psi(Y - s)$ the price is
$$ v(\psi, F) = \frac{E_F \, \psi(Y)^2}{\lambda_F'(0)^2} , $$ {#eq:mzes-price}
and $v(\psi, F) = \infty$ if $E_F \psi^2 = \infty$, or if $\lambda_F'(0)$ does not exist or is $0$. This is the variance of the limit law whenever @thm:mzes-asymptotic-normal or part 2 of @thm:mzes-convex-normal applies. For a monotone $\psi$ that is bounded it always applies, if the derivative exists and is not $0$.

::: theorem thm:mzes-huber-minimax (Huber) {lean="none: Mathlib has no asymptotic theory of estimators"}
Let $\psi_k(y) = \max(-k, \min(k, y))$, where $k > 0$ is the only solution of
$$ \frac{2 \varphi_0(k)}{k} - 2 \Phi(-k) = \frac{\varepsilon}{1 - \varepsilon} . $$ {#eq:mzes-huber-k}
Let $I_0 = (1 - \varepsilon)(2 \Phi(k) - 1)$. Then there is a law $F_0 \in \mathcal{P}_\varepsilon$ such that for all odd measurable $\psi$ and all $F \in \mathcal{P}_\varepsilon$
$$ v(\psi_k, F) \le v(\psi_k, F_0) = \frac{1}{I_0} \le v(\psi, F_0) . $$ {#eq:mzes-saddle}
So $\psi_k$ has the least largest price $\sup_F v(\psi, F)$ among all odd $\psi$. The law $F_0$ has the density
$$ f_0(y) = \begin{cases} (1 - \varepsilon) \varphi_0(y) , & \lvert y \rvert \le k , \\ (1 - \varepsilon) \varphi_0(k) \, e^{-k (\lvert y \rvert - k)} , & \lvert y \rvert > k . \end{cases} $$ {#eq:mzes-least-favorable}
:::

This is **Huber's minimax theorem**. The plan of the proof has four steps:

1. Show that $f_0$ is a density and that $F_0$ lies in the neighbourhood. Here the equation for $k$ comes in.
2. Show that $\psi_k$ is the score of $F_0$, and compute its second moment $I_0$.
3. At the fixed law $F_0$ no $\psi$ beats its score. This is the Cauchy-Schwarz inequality.
4. With the fixed $\psi_k$ no law of the neighbourhood is worse than $F_0$.

::: proof
*Step 1.* The left side of @eq:mzes-huber-k has the derivative $-2 \varphi_0(k)/k^2 < 0$, and it falls from $\infty$ to $0$. So there is exactly one solution. The integral of $f_0$ is $(1 - \varepsilon) \big( 2 \Phi(k) - 1 + 2 \varphi_0(k)/k \big)$, and this is $1$ by @eq:mzes-huber-k. For $\lvert y \rvert > k$ the ratio of $f_0$ to $(1 - \varepsilon) \varphi_0$ is $\exp(\frac12 (\lvert y \rvert - k)^2) \ge 1$. So $f_0 = (1 - \varepsilon) \varphi_0 + \varepsilon g_0$, where $g_0 \ge 0$ is symmetric, has the integral $1$, and is $0$ on $[-k, k]$.

*Step 2.* We have $-(\ln f_0)' = \psi_k$ for $\lvert y \rvert \ne k$. Integration by parts gives $E \min(Z^2, k^2) = 2 \Phi(k) - 1 - 2 k \varphi_0(k) + 2 k^2 \Phi(-k)$ for a standard normal $Z$. So
$$ E_{F_0} \psi_k^2 = (1 - \varepsilon) E \min(Z^2, k^2) + \varepsilon k^2 = I_0 , $$ {#eq:mzes-huber-information}
because the terms with $k^2$ cancel: $(1 - \varepsilon) (2 k \varphi_0(k) - 2 k^2 \Phi(-k)) = \varepsilon k^2$ is @eq:mzes-huber-k again.

*Step 3.* Let $E_{F_0} \psi^2 < \infty$, since otherwise the price is $\infty$. We have $\lambda_{F_0}(s) = \int \psi(y) f_0(y + s) \, dy$. The function $\ln f_0$ has slopes between $-k$ and $k$, so $\lvert f_0(y + s) - f_0(y) \rvert \le (e^{k \lvert s \rvert} - 1) f_0(y)$. By dominated convergence $\lambda_{F_0}'(0) = \int \psi f_0' \, dy = - E_{F_0} (\psi \psi_k)$. By the Cauchy-Schwarz inequality $\lambda_{F_0}'(0)^2 \le E_{F_0} \psi^2 \cdot I_0$. So $v(\psi, F_0) \ge 1/I_0$, with equality for $\psi = \psi_k$.

*Step 4.* Let $F = (1 - \varepsilon) \Phi + \varepsilon G$. The function $\psi_k$ has corners at $\pm k$. If $F$ has mass there, the right and the left derivative of $\lambda_F$ at $0$ are $-F((-k, k])$ and $-F([-k, k))$. By symmetry they are equal, so
$$ - \lambda_F'(0) = F((-k, k)) + F(\{k\}) \ge (1 - \varepsilon)(2 \Phi(k) - 1) = I_0 . $$
Also $E_F \psi_k^2 \le (1 - \varepsilon) E \min(Z^2, k^2) + \varepsilon k^2 = I_0$. Hence $v(\psi_k, F) \le I_0 / I_0^2 = 1/I_0$.

*The conclusion.* For every $\psi$ we get $\sup_F v(\psi, F) \ge v(\psi, F_0) \ge 1/I_0 = \sup_F v(\psi_k, F)$.
:::

In step 4 both inequalities are equalities if and only if $G([-k, k]) = 0$. So for Huber's estimator all contaminations outside $[-k, k]$ are equally bad: it does not matter how far away the wrong values are.

::: figure fig:mzes-least-favorable {fig=p7-mzes-least-favorable width=0.8}
The least favorable density $f_0$ for $\varepsilon = 0.1$ (solid) and the density of $N(0, 1)$ (dashed), with a logarithmic scale. Between the marks at $\pm k = \pm 1.140$ the solid curve is $0.9$ times the dashed one. Outside it is a straight line in this scale, so the law has exponential tails.
:::

::: example ex:mzes-huber-table (What the protection costs)
The table gives $k$ and the largest variance $1/I_0$. For the median the price is $1/(4 f(0)^2)$ if $F$ has a density $f$ at $0$. Its largest value is $\frac{\pi}{2 (1 - \varepsilon)^2}$.

| $\varepsilon$ | $k$ | Huber | Median |
| --- | --- | --- | --- |
| $0.01$ | $1.945$ | $1.065$ | $1.603$ |
| $0.05$ | $1.398$ | $1.256$ | $1.740$ |
| $0.1$ | $1.140$ | $1.490$ | $1.939$ |
| $0.2$ | $0.862$ | $2.046$ | $2.454$ |

For the mean the largest variance is $\infty$ for each $\varepsilon > 0$. The usual cut $k = 1.345$ has the variance $1/0.950 = 1.053$ at the normal law, and at $\varepsilon = 0.1$ its largest variance is $1.501$. So the exact value of $k$ matters little.
:::

::: pitfall pit:mzes-symmetric (The theorem needs symmetry)
If all wrong values lie on one side, the target itself moves, and no choice of $\psi$ prevents this. For large $n$ this bias is worse than any variance. In the neighbourhood with every $G$ the median has the least largest bias. For $\varepsilon = 0.1$ this bias is $0.140$ (@exr:mzes-median-bias).
:::

::: check chk:mzes-huber
1. What happens to $k$ and to $\psi_k / k$ for $\varepsilon \to 0$ and for $\varepsilon \to 1$?
2. Why must $f_0$ lie above $(1 - \varepsilon) \varphi_0$ everywhere?
3. Let $\varepsilon = 0.1$, and let $G$ have the mass $\frac12$ at each of the points $\pm 100$. What are the prices of $\psi_k$ and of the mean?
:::
