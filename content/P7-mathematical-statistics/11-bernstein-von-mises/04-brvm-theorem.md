---
title: The theorem
---

Near $\theta_0$ the logarithm of the likelihood is nearly a parabola (@thm:cgla-lan). The exponential of a parabola is a normal density, and the prior is nearly constant on this scale. That is the whole idea (@fig:brvm-one-likelihood).

::: figure fig:brvm-one-likelihood {fig=p7-brvm-one-likelihood width=0.98 panels=2}
A coin with $6$ heads in $20$ tosses and the prior $\operatorname{Beta}(20, 5)$. (a) The logarithm of the likelihood divided by its largest value (solid) and the parabola with the same top and the same second derivative there (dashed). (b) The likelihood (solid) and the prior density (dotted), each divided by its largest value. For large $n$ the likelihood becomes narrow, and the prior does not.
:::

We write $I = I(\theta_0)$ and $\Delta_n = n^{-1/2} \sum_{i \le n} s_{\theta_0}(X_i)$ as in @eq:cgla-delta. If $\theta$ has the law $\Pi_n$, let $\tilde\Pi_n$ be the law of $h = \sqrt n \, (\theta - \theta_0)$.

::: theorem thm:brvm-main (Bernstein-von Mises) {lean="none: not in Mathlib, and no differentiable statistical models are there"}
Let the model be differentiable in quadratic mean at the inner point $\theta_0$ of $\Theta$ with an invertible information $I$, and let $\theta_0$ be separated as in @eq:brvm-separated. On some ball around $\theta_0$ let the prior have a density $\pi(\theta)$ that is continuous at $\theta_0$ with $\pi(\theta_0) > 0$. Then under $P_{\theta_0}$:

1. $d_{TV} \big( \tilde\Pi_n , N(I^{-1} \Delta_n, I^{-1}) \big) \to 0$ in probability;
2. if $\sqrt n \, (T_n - \theta_0) = I^{-1} \Delta_n + o_P(1)$, and the positive definite matrices $\hat I_n$ converge to $I$ in probability, then
$$ d_{TV} \big( \Pi_n , N( T_n, (n \hat I_n)^{-1} ) \big) \to 0 \quad \text{in probability} . $$ {#eq:brvm-main}
:::

This is the **Bernstein-von Mises theorem**. The random law $\Pi_n$ is close to a random normal law. Its center $T_n$ moves with the data, but its shape does not. Outside the small ball the prior can be any law.

*Plan of the proof.* Let $B_R = \{ h : \lvert h \rvert \le R \}$.

1. On a fixed ball $B_R$ the posterior density of $h$, up to a factor, converges to the function $v_n$ with a parabola as its logarithm. We use local asymptotic normality for each $h$, and contiguity for the mean over $h$.
2. The radius $R$ may grow slowly to infinity.
3. The posterior mass outside $B_{M_n}$ goes to $0$ for each $M_n \to \infty$. This follows from the tests.
4. A law and its restriction to a set of nearly full mass are close.

::: proof
All chances and means without an index are under $P_{\theta_0}$. We choose $\varrho \in (0, 1]$ such that on the ball $\lvert \theta - \theta_0 \rvert \le \varrho$ the density exists with $\pi(\theta) \le 2 \pi(\theta_0)$. Let
$$ \begin{gathered} Z_n(h) = \frac{L_n(\theta_0 + h/\sqrt n)}{L_n(\theta_0)} , \qquad w_n(h) = \frac{\pi(\theta_0 + h/\sqrt n)}{\pi(\theta_0)} \, Z_n(h) , \\ v_n(h) = \exp \big( h^{\mathsf T} \Delta_n - \tfrac12 h^{\mathsf T} I h \big) . \end{gathered} $$
On $B_R$ with $R \le \varrho \sqrt n$ the law $\tilde\Pi_n$ has a density proportional to $w_n$. The density of $N(I^{-1} \Delta_n, I^{-1})$ is proportional to $v_n$.

*Two functions and their normalized forms.* Let $w, v \ge 0$ have the integrals $W, V \in (0, \infty)$ over a set. Then
$$ \frac12 \int \Big\lvert \frac wW - \frac vV \Big\rvert \, dh \le \frac1V \int \lvert w - v \rvert \, dh . $$ {#eq:brvm-weights}
For the proof, bound the integrand by $w \lvert \frac1W - \frac1V \rvert + \frac1V \lvert w - v \rvert$. The first part has the integral $\frac1V \lvert V - W \rvert \le \frac1V \int \lvert w - v \rvert$.

*Step 1.* Fix $R \ge 1$. We show that
$$ D_n(R) = \int_{B_R} \lvert w_n - v_n \rvert \, dh \to 0 \quad \text{in probability} . $$ {#eq:brvm-ball}
Fix $h \in B_R$. By @eq:cgla-lan $Z_n(h)/v_n(h) \to 1$ in probability, and $v_n(h)$ is bounded in probability, so $Z_n(h) - v_n(h) \to 0$ in probability. Let $K > 0$, $A = \{ \lvert \Delta_n \rvert \le K \}$ and $\eta > 0$, and let $F$ be the event $\lvert Z_n(h) - v_n(h) \rvert > \eta$. On $A$ we have $v_n(h) \le e^{RK}$. Hence
$$ E \big[ \mathbf{1}_A \lvert Z_n(h) - v_n(h) \rvert \big] \le \eta + E [ \mathbf{1}_F Z_n(h) ] + e^{RK} P(F) . $$
The middle term is at most $P^n_{\theta_0 + h/\sqrt n}(F)$. Since $P(F) \to 0$, it goes to $0$ by contiguity (@cor:cgla-linear). As $\eta$ was arbitrary, the left side goes to $0$. It is at most $1 + e^{RK}$, since $E Z_n(h) \le 1$. By Tonelli's theorem and dominated convergence (@thm:mct-dominated) $E [ \mathbf{1}_A \int_{B_R} \lvert Z_n - v_n \rvert \, dh ] \to 0$. For large $K$ the chance of $A$ is as near to $1$ as we like for all $n$, because $\Delta_n$ converges in law. So $\int_{B_R} \lvert Z_n - v_n \rvert \, dh \to 0$ in probability. The factor $\pi(\theta_0 + h/\sqrt n)/\pi(\theta_0)$ goes to $1$ uniformly on $B_R$, and $\int_{B_R} v_n \, dh$ is bounded in probability. This gives @eq:brvm-ball.

*A bound from below.* On $B_1$ we have $v_n \ge \exp(-\lvert \Delta_n \rvert - \frac12 \lvert I \rvert)$. With the volume $\lvert B_1 \rvert$ let $b_n = \frac12 \lvert B_1 \rvert \exp(-\lvert \Delta_n \rvert - \frac12 \lvert I \rvert)$. Then $1/b_n$ is bounded in probability. By @eq:brvm-ball for $R = 1$, with a chance that goes to $1$,
$$ \int_{B_1} w_n \, dh \ge b_n . $$ {#eq:brvm-below}

*Step 2.* Let $d_n(R)$ be the distance of the two laws after both are restricted to $B_R$ and normalized. By @eq:brvm-weights $d_n(R) \le D_n(R)/(2 b_n) \to 0$ in probability for each fixed $R \ge 1$. So there are $n_1 < n_2 < \cdots$ with $P(d_n(j) > \frac1j) < \frac1j$ for all $n \ge n_j$. Let $M_n = j$ for $n_j \le n < n_{j + 1}$. Then $M_n \to \infty$ and $d_n(M_n) \to 0$ in probability. We can take the $n_j$ so large that $M_n \le \varrho \sqrt n$.

*Step 3.* Let $M_n \to \infty$ be any sequence. We show that
$$ \Pi_n \big\{ \lvert \theta - \theta_0 \rvert \ge M_n/\sqrt n \big\} \to 0 \quad \text{in probability} . $$ {#eq:brvm-rate}
Let $U_n$ be this set and $\phi_n$ the tests of @lem:brvm-tests. As in @eq:brvm-swap
$$ \begin{aligned} & E \Big[ (1 - \phi_n) \int_{U_n} \frac{L_n(\theta)}{L_n(\theta_0)} \, \pi(d\theta) \Big] \le \int_{U_n} E_\theta (1 - \phi_n) \, \pi(d\theta) \\ & \quad \le 2 \pi(\theta_0) \int_{\lvert \theta - \theta_0 \rvert \ge M_n/\sqrt n} e^{-cn \lvert \theta - \theta_0 \rvert^2} \, d\theta + e^{-cn \varrho^2} \\ & \quad = n^{-k/2} \Big( 2 \pi(\theta_0) \int_{\lvert h \rvert \ge M_n} e^{-c \lvert h \rvert^2} \, dh + n^{k/2} e^{-cn \varrho^2} \Big) . \end{aligned} $$
We split the integral at $\lvert \theta - \theta_0 \rvert = \varrho \le 1$. The last bracket goes to $0$. The denominator of the posterior law, divided by $L_n(\theta_0)$, is at least
$$ \int_{\lvert \theta - \theta_0 \rvert \le 1/\sqrt n} \frac{L_n(\theta)}{L_n(\theta_0)} \, \pi(\theta) \, d\theta = n^{-k/2} \, \pi(\theta_0) \int_{B_1} w_n \, dh \ge n^{-k/2} \, \pi(\theta_0) \, b_n $$
with a chance that goes to $1$. The factors $n^{-k/2}$ cancel. So $\Pi_n(U_n) \le \phi_n + o_P(1)/b_n$, and this goes to $0$ in probability.

*Step 4.* For a law $Q$ and a set $C$ with $Q(C) > 0$ the conditional law $Q(\cdot \mid C)$ has the density $\mathbf{1}_C/Q(C)$ with respect to $Q$. So
$$ d_{TV} \big( Q, Q(\cdot \mid C) \big) = \tfrac12 \Big( Q(C^c) + Q(C) \Big( \frac{1}{Q(C)} - 1 \Big) \Big) = Q(C^c) . $$ {#eq:brvm-condition}
Take $C = B_{M_n}$ with the sequence of step 2. For $\tilde\Pi_n$ the mass outside goes to $0$ by step 3, for the normal law because $\Delta_n$ is bounded in probability. With the triangle inequality and $d_n(M_n) \to 0$ part 1 is proved.

*Part 2.* The distance does not change if we move and scale both laws in the same way. So the distance in @eq:brvm-main is at most the distance of part 1 plus that of $N(I^{-1} \Delta_n, I^{-1})$ and $N(\sqrt n (T_n - \theta_0), \hat I_n^{-1})$. We subtract $I^{-1} \Delta_n$. By Scheffé's lemma (@prop:pexp-scheffe) the distance of $N(0, I^{-1})$ and $N(t, J^{-1})$ is a continuous function of $(t, J)$ at $(0, I)$, where it is $0$.
:::

::: example ex:brvm-coin (The coin again)
Let $0 < \theta_0 < 1$. The coin satisfies the information conditions, so it is differentiable in quadratic mean (@prop:cgla-dqm-sufficient), and it has $I = \frac{1}{\theta_0 (1 - \theta_0)}$. @ex:brvm-schwartz-coin has the tests. So the theorem holds for each prior with a density that is continuous and positive at $\theta_0$, in particular for Ann and for Carl. With $T_n = \bar X$ and $\hat I_n = \frac{1}{\bar X (1 - \bar X)}$ the normal law is that of Bob. This proves the statement on large samples in @sec:conj-large-samples for a coin.
:::

::: figure fig:brvm-distance {fig=p7-brvm-distance width=0.8}
The total variation distance between the posterior law of a coin with $30$ percent heads and $N(0.3, 0.21/n)$, on logarithmic axes: for the uniform prior (solid) and for the prior $\operatorname{Beta}(20, 5)$ (dashed). The dotted line is $0.233/\sqrt n$.
:::

The theorem has no speed in it. In the opening the distance for the uniform prior is near $0.233/\sqrt n$, and Carl needs many more data (@fig:brvm-distance). The theorem is a statement on large $n$ for one fixed prior and one fixed $\theta_0$.

::: check chk:brvm-theorem
1. Which step fails if the prior density is $0$ at $\theta_0$? What happens for the density $3 \theta^2$ on $(-1, 1)$, divided by $2$, and $\theta_0 = 0$?
2. In step 1, why is $E Z_n(h) \le 1$ and not always $= 1$?
3. The prior has the mass $\frac12$ at the point $0.9$ and is uniform otherwise, and $\theta_0 = 0.3$. Does the theorem hold?
:::
