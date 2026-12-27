---
title: Laplace's method and the comparison of models
---

The number $\int L_n \, d\pi$ in the denominator of @eq:brvm-posterior is the *evidence* of the model with its prior. A Bayes factor (@def:conj-bayes-factor) is a quotient of two such numbers. We write $\ell_n = \ln L_n$ and $J_n(\theta) = - P_n \dot s_\theta$, so $-n J_n(\theta)$ is the matrix of second derivatives of $\ell_n$.

::: theorem thm:brvm-laplace (Laplace's method for the evidence) {lean="none: not in Mathlib"}
Let the data come from $P_{\theta_0}$, and suppose:

1. the score $s_\theta = \nabla_\theta \ln p_\theta$ satisfies the classical conditions at $\theta_0$ (@def:mzes-classical), with $V = I = I(\theta_0)$;
2. on some ball around $\theta_0$ the prior has a density that is continuous at $\theta_0$ with $\pi(\theta_0) > 0$;
3. with a chance that goes to $1$ the function $\ell_n$ has a largest value at a measurable point $\hat\theta_n$. For each small $\delta > 0$ there is $\eta > 0$ such that, also with a chance that goes to $1$,
$$ \ell_n(\theta) \le \ell_n(\hat\theta_n) - n \eta \qquad \text{if } \lvert \theta - \theta_0 \rvert \ge \delta . $$ {#eq:brvm-peak}

Then
$$ \int_\Theta L_n \, d\pi = \Big( \frac{2\pi}{n} \Big)^{k/2} \, \frac{L_n(\hat\theta_n) \, \pi(\hat\theta_n)}{\sqrt{\det I}} \, ( 1 + o_P(1) ) . $$ {#eq:brvm-laplace}
:::

The right side without its last factor is the **Laplace approximation of the evidence** (@fig:brvm-laplace). In practice $J_n(\hat\theta_n)$ takes the place of $I$, and by @eq:brvm-curvature this is allowed.

::: proof
By condition 3 $\hat\theta_n \to \theta_0$ in probability. Let $0 < \tau < \frac12$. We write $A \le B$ for symmetric matrices if $B - A$ has no negative eigenvalue.

*Near $\theta_0$.* Let $q_\delta$ be the supremum of $\lvert \dot s_\theta - \dot s_{\theta_0} \rvert$ over $\lvert \theta - \theta_0 \rvert \le \delta$. By dominated convergence $E q_\delta \to 0$ as $\delta \to 0$, and $\lvert J_n(\theta) - J_n(\theta_0) \rvert \le P_n q_\delta$ on this ball. By the law of large numbers there is $\delta$ such that with a chance that goes to $1$
$$ (1 - \tau) I \le J_n(\theta) \le (1 + \tau) I \qquad \text{for all } \lvert \theta - \theta_0 \rvert \le \delta . $$ {#eq:brvm-curvature}
We choose $\delta$ so small that also $\lvert \pi(\theta) - \pi(\theta_0) \rvert \le \tau \pi(\theta_0)$ on the ball. Let $\hat\theta_n$ be in the inner half of the ball. There the gradient of $\ell_n$ is $0$. So Taylor's formula gives for all $\theta$ in the ball
$$ \begin{gathered} \ell_n(\theta) = \ell_n(\hat\theta_n) - \frac n2 (\theta - \hat\theta_n)^{\mathsf T} \tilde J \, (\theta - \hat\theta_n) , \\ (1 - \tau) I \le \tilde J \le (1 + \tau) I . \end{gathered} $$ {#eq:brvm-taylor}
Here $\tilde J$ is a weighted mean of the matrices $J_n$ on the segment from $\hat\theta_n$ to $\theta$.

*The two bounds.* Let $c_n = (2\pi/n)^{k/2} (\det I)^{-1/2} = \int e^{-\frac n2 u^{\mathsf T} I u} \, du$. By @eq:brvm-taylor and @eq:brvm-peak
$$ \frac{1}{L_n(\hat\theta_n)} \int_\Theta L_n \, d\pi \le (1 + \tau) \, \pi(\theta_0) \, (1 - \tau)^{-k/2} c_n + e^{-n\eta} . $$
The ball contains all $\theta$ with $\lvert \theta - \hat\theta_n \rvert \le \frac\delta2$. So the left side is at least
$$ (1 - \tau) \, \pi(\theta_0) \int_{\lvert u \rvert \le \delta/2} e^{-\frac n2 (1 + \tau) u^{\mathsf T} I u} \, du = (1 - \tau) \, \pi(\theta_0) \, (1 + \tau)^{-k/2} c_n \, (1 + o(1)) . $$
Since $e^{-n\eta}/c_n \to 0$ and $\tau$ is as small as we like, the left side divided by $\pi(\theta_0) c_n$ goes to $1$ in probability. And $\pi(\hat\theta_n) \to \pi(\theta_0)$.
:::

*Condition 3.* Let $\Theta$ be convex and $\ell_n$ concave, as in an exponential family with its natural parameter. By @prop:mzes-roots there is a zero $\hat\theta_n$ of the score that converges to $\theta_0$. By @eq:brvm-taylor $\ell_n$ is at least $\frac n4 \lambda (\frac\delta2)^2$ below its top on the sphere $\lvert \theta - \hat\theta_n \rvert = \frac\delta2$, with the least eigenvalue $\lambda$ of $I$. A concave function falls further outside the sphere. So @eq:brvm-peak holds with $\eta = \lambda \delta^2/16$. For a compact $\Theta$ and a one-to-one model the covering argument in the proof of @thm:mzes-wald gives it, if $\ln (p_\theta/p_{\theta_0})$ satisfies the conditions there.

::: figure fig:brvm-laplace {fig=p7-brvm-laplace width=0.98 panels=2}
The likelihood of a coin divided by its largest value (solid), and the normal curve of Laplace's method (dashed). (a) $3$ heads in $10$ tosses. The area under the dashed curve is $1.066$ times the other one. (b) $36$ heads in $100$ tosses, with the quotient $1.007$.
:::

## The price of a parameter

Let $M_0$ and $M_1$ be models with priors and with parameter sets $\Theta_j \subseteq \mathbb{R}^{k_j}$, $k_0 < k_1$. Then $M_0$ is *nested* in $M_1$ if its density at $\beta$ is the density of $M_1$ at $g(\beta)$, for a map $g \colon \Theta_0 \to \Theta_1$. Let $\hat\ell_j$ be the supremum of $\ell_n$ over $M_j$, and let $B_{10}$ be the evidence of $M_1$ divided by that of $M_0$. For $k_0 = 0$ the model $M_0$ is one law $P_{\theta_1}$ with $\theta_1 \in \Theta_1$ and the evidence $L_n(\theta_1)$, and $g(\Theta_0) = \{ \theta_1 \}$.

::: corollary cor:brvm-bic (The criterion of Schwarz) {lean="none: rests on thm:brvm-laplace"}
Let $M_0$ be nested in $M_1$, and let $M_1$ satisfy the conditions of @thm:brvm-laplace at the true parameter $\theta_0 \in \Theta_1$.

1. Let $\theta_0 = g(\beta_0)$ for a point $\beta_0$ at which $M_0$ satisfies these conditions, or let $k_0 = 0$ and $\theta_1 = \theta_0$. Then $\hat\ell_1 - \hat\ell_0 = O_P(1)$ and
$$ \ln B_{10} = \hat\ell_1 - \hat\ell_0 - \frac{k_1 - k_0}{2} \ln n + O_P(1) . $$ {#eq:brvm-bic}
So $B_{10} \to 0$ in probability.
2. Let $\theta_0$ have a positive distance from the set $g(\Theta_0)$. Then there is $\eta > 0$ with $\ln B_{10} \ge \frac{n \eta}{2}$ and $\hat\ell_1 - \hat\ell_0 \ge n\eta$ with a chance that goes to $1$.
:::

::: proof
By @eq:brvm-laplace the logarithm of the evidence of $M_1$ is $\hat\ell_1 - \frac{k_1}{2} \ln n + O_P(1)$.

*Part 1.* The same holds for $M_0$, and the difference is @eq:brvm-bic. We have $\hat\ell_1 \ge \hat\ell_0 \ge \ell_n(\theta_0)$. By @eq:brvm-taylor with $\theta = \theta_0$ the difference $\hat\ell_1 - \ell_n(\theta_0)$ is at most $n (\hat\theta_n - \theta_0)^{\mathsf T} I (\hat\theta_n - \theta_0)$ with a chance that goes to $1$. This is $O_P(1)$ by @thm:mzes-asymptotic-normal.

*Part 2.* Let $\delta > 0$ be at most the distance and so small that condition 3 holds for it. By @eq:brvm-peak $\hat\ell_0 \le \hat\ell_1 - n \eta$ with a chance that goes to $1$. The evidence of $M_0$ is at most $e^{\hat\ell_0}$, so $\ln B_{10} \ge n \eta - \frac{k_1}{2} \ln n + O_P(1)$.
:::

The *criterion of Schwarz* takes the model with the largest $\hat\ell_j - \frac{k_j}{2} \ln n$. Under the conditions of the corollary it takes the right one of two nested models with a chance that goes to $1$. Gideon Schwarz found it as the leading part of the Bayes solution [@schwarz1978].

::: example ex:brvm-coin-evidence ($36$ heads in $100$ tosses)
Let $M_0$ be the fair coin, and let $M_1$ have the uniform prior. The evidence of $M_1$ is $\int_0^1 \theta^{36} (1 - \theta)^{64} \, d\theta$, a beta function. This gives $\ln B_{10} = 1.8481$. Laplace's method with $J_n(\hat\theta_n) = \frac{1}{0.36 \cdot 0.64}$ for $I$ gives $1.8553$. The criterion gives $1.6703$, since it drops the constant $\frac12 \ln \frac{2\pi}{J_n}$.

For the prior chances $\frac12$ the posterior chance of the fair coin is $1/(1 + e^{1.8481}) = 0.1361$. The exact two-sided p-value is $0.0066$.
:::

::: check chk:brvm-laplace
1. Why does the factor $n^{-k/2}$ appear in @eq:brvm-laplace?
2. The prior density of $M_1$ becomes ten times smaller near $\hat\theta_n$. How does $\ln B_{10}$ change, and does the criterion see it?
:::
