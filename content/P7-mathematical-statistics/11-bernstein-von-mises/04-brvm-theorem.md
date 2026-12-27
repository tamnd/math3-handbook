---
title: The theorem
---

Near $\theta_0$ the logarithm of the likelihood is nearly a parabola (@thm:cgla-lan), and the prior is nearly constant on this scale. So the posterior density is nearly normal (@fig:brvm-one-likelihood).

::: figure fig:brvm-one-likelihood {fig=p7-brvm-one-likelihood width=0.98 panels=2}
A coin with $6$ heads in $20$ tosses and the prior $\operatorname{Beta}(20, 5)$. (a) The logarithm of the likelihood divided by its largest value (solid) and the parabola with the same top and curvature (dashed). (b) The likelihood (solid) and the prior density (dotted), each divided by its largest value.
:::

We write $I = I(\theta_0)$ and $\Delta_n = n^{-1/2} \sum_{i \le n} s_{\theta_0}(X_i)$ as in @eq:cgla-delta. If $\theta$ has the law $\Pi_n$, let $\tilde\Pi_n$ be the law of $h = \sqrt n \, (\theta - \theta_0)$.

::: theorem thm:brvm-main (Bernstein-von Mises) {lean="none: not in Mathlib"}
Let the model be differentiable in quadratic mean at the inner point $\theta_0$ of $\Theta$ with an invertible information $I$, and let $\theta_0$ be separated as in @eq:brvm-separated. On some ball around $\theta_0$ let the prior have a density $\pi(\theta)$ that is continuous at $\theta_0$ with $\pi(\theta_0) > 0$. Then under $P_{\theta_0}$:

1. $d_{TV} ( \tilde\Pi_n , N(I^{-1} \Delta_n, I^{-1}) ) \to 0$ in probability;
2. if $\sqrt n \, (T_n - \theta_0) = I^{-1} \Delta_n + o_P(1)$, and the positive definite matrices $\hat I_n$ converge to $I$ in probability, then
$$ d_{TV} ( \Pi_n , N( T_n, (n \hat I_n)^{-1} ) ) \to 0 \quad \text{in probability} . $$ {#eq:brvm-main}
:::

This is the **Bernstein-von Mises theorem**. The random law $\Pi_n$ is close to a normal law whose center $T_n$ moves with the data. Far from $\theta_0$ the prior can be any law.

*Plan of the proof.* Let $B_R = \{ h : \lvert h \rvert \le R \}$.

1. On a fixed ball $B_R$ the posterior density of $h$ is close to a normal density, by local asymptotic normality and contiguity.
2. The radius $R$ may grow slowly to infinity.
3. By the tests the posterior mass outside $B_{M_n}$ goes to $0$ for each $M_n \to \infty$.
4. A law and its restriction to a set of nearly full mass are close.

::: proof
All chances and means without an index are under $P_{\theta_0}$. Choose $\varrho \in (0, 1]$ such that the ball $\lvert \theta - \theta_0 \rvert \le \varrho$ lies in $\Theta$ and on it the density exists and is at most $2 \pi(\theta_0)$. Let
$$ \begin{gathered} Z_n(h) = \frac{L_n(\theta_0 + h/\sqrt n)}{L_n(\theta_0)} , \qquad w_n(h) = \frac{\pi(\theta_0 + h/\sqrt n)}{\pi(\theta_0)} \, Z_n(h) , \\ v_n(h) = \exp ( h^{\mathsf T} \Delta_n - \tfrac12 h^{\mathsf T} I h ) . \end{gathered} $$
On $B_R$ with $R \le \varrho \sqrt n$ the law $\tilde\Pi_n$ has a density proportional to $w_n$. The density of $N(I^{-1} \Delta_n, I^{-1})$ is proportional to $v_n$.

*Two functions.* Let $w, v \ge 0$ have the integrals $W, V \in (0, \infty)$ over a set. Then
$$ \frac12 \int \Big\lvert \frac wW - \frac vV \Big\rvert \, dh \le \frac1V \int \lvert w - v \rvert \, dh . $$ {#eq:brvm-weights}
The integrand on the left is at most $w \lvert \frac1W - \frac1V \rvert + \frac1V \lvert w - v \rvert$. The first part has the integral $\frac1V \lvert V - W \rvert \le \frac1V \int \lvert w - v \rvert$.

*Step 1.* Fix $R \ge 1$. We show that
$$ D_n(R) = \int_{B_R} \lvert w_n - v_n \rvert \, dh \to 0 \quad \text{in probability} . $$ {#eq:brvm-ball}
Fix $h \in B_R$. By @eq:cgla-lan $Z_n(h) - v_n(h) \to 0$ in probability, since $v_n(h)$ is bounded in probability. Let $K, \eta > 0$ and $A = \{ \lvert \Delta_n \rvert \le K \}$, and let $F$ be the event $\lvert Z_n(h) - v_n(h) \rvert > \eta$. On $A$ we have $v_n(h) \le e^{RK}$. Hence
$$ E [ \mathbf{1}_A \lvert Z_n(h) - v_n(h) \rvert ] \le \eta + E [ \mathbf{1}_F Z_n(h) ] + e^{RK} P(F) . $$
The middle term is at most $P^n_{\theta_0 + h/\sqrt n}(F)$. Since $P(F) \to 0$, it goes to $0$ by contiguity (@cor:cgla-linear). So the left side goes to $0$. It is at most $1 + e^{RK}$, since $E Z_n(h) \le 1$. By Tonelli's theorem and dominated convergence (@thm:mct-dominated) $E [ \mathbf{1}_A \int_{B_R} \lvert Z_n - v_n \rvert \, dh ] \to 0$. The chance of $A$ is near $1$ for large $K$ and all $n$, because $\Delta_n$ converges in law. So $\int_{B_R} \lvert Z_n - v_n \rvert \, dh \to 0$ in probability. The factor $\pi(\theta_0 + h/\sqrt n)/\pi(\theta_0)$ goes to $1$ uniformly on $B_R$, and $\int_{B_R} v_n \, dh$ is bounded in probability. This gives @eq:brvm-ball.

*A bound from below.* Let $b_n = \frac12 \int_{B_1} v_n \, dh$. Since $v_n \ge \exp(-\lvert \Delta_n \rvert - \frac12 \lvert I \rvert)$ on $B_1$, the variable $1/b_n$ is bounded in probability. By @eq:brvm-ball for $R = 1$, $\int_{B_1} w_n \, dh \ge b_n$ with a chance that goes to $1$.

*Step 2.* Let $d_n(R)$ be the distance of the two laws after both are restricted to $B_R$ and normalized. If $\int_{B_R} w_n \, dh = 0$, let $d_n(R) = 1$. Then $D_n(R) \ge 2 b_n$. By @eq:brvm-weights $d_n(R) \le D_n(R)/(2 b_n) \to 0$ in probability for each fixed $R \ge 1$. So there are $n_1 < n_2 < \cdots$ with $P(d_n(j) > \frac1j) < \frac1j$ for all $n \ge n_j$. Let $M_n = j$ for $n_j \le n < n_{j + 1}$. Then $M_n \to \infty$ and $d_n(M_n) \to 0$ in probability. We can take the $n_j$ so large that $M_n \le \varrho \sqrt n$.

*Step 3.* Let $M_n \to \infty$ be any sequence. We show that
$$ \Pi_n \{ \lvert \theta - \theta_0 \rvert \ge M_n/\sqrt n \} \to 0 \quad \text{in probability} . $$ {#eq:brvm-rate}
Let $U_n$ be this set, $\phi_n$ the tests of @lem:brvm-tests and $r = \lvert \theta - \theta_0 \rvert$. As in @eq:brvm-swap
$$ \begin{aligned} & E \Big[ (1 - \phi_n) \int_{U_n} \frac{L_n(\theta)}{L_n(\theta_0)} \, \pi(d\theta) \Big] \le \int_{U_n} E_\theta (1 - \phi_n) \, \pi(d\theta) \\ & \quad \le 2 \pi(\theta_0) \int_{r \ge M_n/\sqrt n} e^{-cn r^2} \, d\theta + e^{-cn \varrho^2} \\ & \quad = n^{-k/2} \Big( 2 \pi(\theta_0) \int_{\lvert h \rvert \ge M_n} e^{-c \lvert h \rvert^2} \, dh + n^{k/2} e^{-cn \varrho^2} \Big) . \end{aligned} $$
We split the integral at $r = \varrho \le 1$. The last bracket goes to $0$. The denominator of the posterior law, divided by $L_n(\theta_0)$, is at least
$$ \int_{r \le 1/\sqrt n} \frac{L_n(\theta)}{L_n(\theta_0)} \, \pi(\theta) \, d\theta = n^{-k/2} \, \pi(\theta_0) \int_{B_1} w_n \, dh \ge n^{-k/2} \, \pi(\theta_0) \, b_n $$
with a chance that goes to $1$. So $\Pi_n(U_n) \le \phi_n + o_P(1)/b_n \to 0$ in probability.

*Step 4.* For a law $Q$ and a set $C$ with $Q(C) > 0$ the conditional law $Q(\cdot \mid C)$ is smaller than $Q$ only on the complement of $C$. So
$$ d_{TV} ( Q, Q(\cdot \mid C) ) = Q(C^c) . $$ {#eq:brvm-condition}
Take $C = B_{M_n}$ with the sequence of step 2. For $\tilde\Pi_n$ the mass outside goes to $0$ by step 3, for the normal law because $\Delta_n$ is bounded in probability. With $d_n(M_n) \to 0$ and the triangle inequality part 1 is proved.

*Part 2.* The distance in @eq:brvm-main does not change under a common shift and scale. So it is at most the distance of part 1 plus that of $N(I^{-1} \Delta_n, I^{-1})$ and $N(\sqrt n (T_n - \theta_0), \hat I_n^{-1})$. We subtract $I^{-1} \Delta_n$. By Scheffé's lemma (@prop:pexp-scheffe) the distance of $N(0, I^{-1})$ and $N(t, J^{-1})$ is a continuous function of $(t, J)$ at $(0, I)$, where it is $0$.
:::

::: example ex:brvm-coin (The coin again)
Let $0 < \theta_0 < 1$. The coin is differentiable in quadratic mean (@prop:cgla-dqm-sufficient) with $I = \frac{1}{\theta_0 (1 - \theta_0)}$, and @ex:brvm-schwartz-coin has the tests. So the theorem holds for Ann and for Carl. With $T_n = \bar X$ and $\hat I_n = \frac{1}{\bar X (1 - \bar X)}$ (and $\hat I_n = 1$ if $\bar X \in \{0, 1\}$) the normal law is that of Bob. This proves the statement of @sec:conj-large-samples for a coin.
:::

The theorem has no speed in it, and Carl needs many more data than Ann (@fig:brvm-distance).

::: figure fig:brvm-distance {fig=p7-brvm-distance width=0.8}
The total variation distance between the posterior law of a coin with $30$ percent heads and $N(0.3, 0.21/n)$, on logarithmic axes: for the uniform prior (solid) and for the prior $\operatorname{Beta}(20, 5)$ (dashed). The dotted line is $0.233/\sqrt n$.
:::

::: check chk:brvm-theorem
1. Which step fails if the prior density is $0$ at $\theta_0$? What happens for the density $\frac32 \theta^2$ on $(-1, 1)$ and $\theta_0 = 0$?
2. The prior has the mass $\frac12$ at the point $0.9$ and is uniform otherwise, and $\theta_0 = 0.3$. Does the theorem hold?
:::
