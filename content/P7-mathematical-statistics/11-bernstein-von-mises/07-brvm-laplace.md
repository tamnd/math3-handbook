---
title: Laplace's method and the comparison of models
---

The number $\int L_n \, d\pi$ in the denominator of @eq:brvm-posterior is the *evidence* of the model with its prior. A Bayes factor (@def:conj-bayes-factor) is a quotient of two such numbers. Now we find its size for large $n$.

## The integral of a sharp peak

We write $\ell_n = \ln L_n$ and $J_n(\theta) = - P_n \dot s_\theta$, so $-n J_n(\theta)$ is the matrix of second derivatives of $\ell_n$.

::: theorem thm:brvm-laplace (Laplace's method for the evidence) {lean="none: Mathlib has no asymptotic theory of likelihoods"}
Let the data come from $P_{\theta_0}$, and suppose:

1. the score $s_\theta = \nabla_\theta \ln p_\theta$ satisfies the classical conditions at $\theta_0$ (@def:mzes-classical), with $V = I = I(\theta_0)$;
2. on some ball around $\theta_0$ the prior has a density that is continuous at $\theta_0$ with $\pi(\theta_0) > 0$;
3. for each small $\delta > 0$ there are $\eta > 0$ and events $F_n$ with $P(F_n) \to 1$, on which $\ell_n$ has a largest value at a measurable point $\hat\theta_n$, and
$$ \ell_n(\theta) \le \ell_n(\hat\theta_n) - n \eta \qquad \text{if } \lvert \theta - \theta_0 \rvert \ge \delta . $$ {#eq:brvm-peak}

Then
$$ \int_\Theta L_n \, d\pi = \Big( \frac{2\pi}{n} \Big)^{k/2} \, \frac{L_n(\hat\theta_n) \, \pi(\hat\theta_n)}{\sqrt{\det I}} \, \big( 1 + o_P(1) \big) . $$ {#eq:brvm-laplace}
:::

In the first factor $\pi$ is the number $3.14159\ldots$, and $\pi(\hat\theta_n)$ is the prior density. The right side without its last factor is the **Laplace approximation of the evidence**. In practice $J_n(\hat\theta_n)$ takes the place of $I$. The proof shows that this is allowed.

::: proof
By condition 3 $\hat\theta_n \to \theta_0$ in probability. Let $0 < \tau < \frac12$. We write $A \le B$ for symmetric matrices if $B - A$ has no negative eigenvalue.

*Near $\theta_0$.* Let $q_\delta$ be the supremum of $\lvert \dot s_\theta - \dot s_{\theta_0} \rvert$ over $\lvert \theta - \theta_0 \rvert \le \delta$. It goes to $0$ as $\delta \to 0$ and is at most $2M$, so $E q_\delta \to 0$. Also $\lvert J_n(\theta) - J_n(\theta_0) \rvert \le P_n q_\delta$ on this ball. By the law of large numbers we can fix $\delta$ such that with a chance that goes to $1$
$$ (1 - \tau) I \le J_n(\theta) \le (1 + \tau) I \qquad \text{for all } \lvert \theta - \theta_0 \rvert \le \delta . $$ {#eq:brvm-curvature}
We choose $\delta$ so small that also $\lvert \pi(\theta) - \pi(\theta_0) \rvert \le \tau \pi(\theta_0)$ on the ball. Let $\hat\theta_n$ be in the inner half of the ball. The gradient of $\ell_n$ at $\hat\theta_n$ is $0$, so Taylor's formula on the segment from $\hat\theta_n$ to $\theta$ gives for $\lvert \theta - \theta_0 \rvert \le \delta$
$$ \begin{gathered} \ell_n(\theta) = \ell_n(\hat\theta_n) - \frac n2 (\theta - \hat\theta_n)^{\mathsf T} \tilde J \, (\theta - \hat\theta_n) , \\ (1 - \tau) I \le \tilde J \le (1 + \tau) I . \end{gathered} $$ {#eq:brvm-taylor}
Here $\tilde J = 2 \int_0^1 (1 - t) J_n(\hat\theta_n + t(\theta - \hat\theta_n)) \, dt$ is a weighted mean of matrices from @eq:brvm-curvature.

*The two bounds.* Let $c_n = (2\pi/n)^{k/2} (\det I)^{-1/2}$. This is the integral of $\exp(-\frac n2 u^{\mathsf T} I u)$. By @eq:brvm-taylor and @eq:brvm-peak
$$ \frac{1}{L_n(\hat\theta_n)} \int_\Theta L_n \, d\pi \le (1 + \tau) \, \pi(\theta_0) \, (1 - \tau)^{-k/2} c_n + e^{-n\eta} . $$
The ball contains all $\theta$ with $\lvert \theta - \hat\theta_n \rvert \le \frac\delta2$. So the left side is at least
$$ (1 - \tau) \, \pi(\theta_0) \int_{\lvert u \rvert \le \delta/2} e^{-\frac n2 (1 + \tau) u^{\mathsf T} I u} \, du = (1 - \tau) \, \pi(\theta_0) \, (1 + \tau)^{-k/2} c_n \, (1 + o(1)) . $$
Since $e^{-n\eta}/c_n \to 0$, the quotient of the left side and $\pi(\theta_0) c_n$ lies between two numbers that are as near to $1$ as we like for small $\tau$. So it goes to $1$ in probability. By continuity $\pi(\hat\theta_n) \to \pi(\theta_0)$ in probability.
:::

*When condition 3 holds.* Let $\Theta$ be convex and $\ell_n$ concave, as in an exponential family with its natural parameter. By @prop:mzes-roots there is a zero $\hat\theta_n$ of the score that converges to $\theta_0$. By @eq:brvm-taylor $\ell_n$ is at least $\frac n4 \lambda (\frac\delta2)^2$ below its top on the sphere $\lvert \theta - \hat\theta_n \rvert = \frac\delta2$, with the least eigenvalue $\lambda$ of $I$. A concave function falls further outside the sphere. So @eq:brvm-peak holds with $\eta = \lambda \delta^2/16$. For a compact $\Theta$ the covering argument of Section 5.3 gives the condition.

::: figure fig:brvm-laplace {fig=p7-brvm-laplace width=0.98 panels=2}
The likelihood $\theta^k (1 - \theta)^{n - k}$ of a coin, divided by its largest value (solid), and the normal curve of Laplace's method (dashed). (a) $n = 10$ and $k = 3$. The area under the dashed curve is $1.066$ times the other one. (b) $n = 100$ and $k = 36$, with the quotient $1.007$.
:::

## The price of a parameter

Let $M_1$ be a model with the parameter set $\Theta_1 \subseteq \mathbb{R}^{k_1}$ and the prior $\pi_1$. A model $M_0$ with $\Theta_0 \subseteq \mathbb{R}^{k_0}$, $k_0 < k_1$ and the prior $\pi_0$ is *nested* in $M_1$ if its law at $\beta$ is the law of $M_1$ at $g(\beta)$, for a map $g \colon \Theta_0 \to \Theta_1$. Let $\hat\ell_j$ be the supremum of $\ell_n$ over the model $M_j$, and let $B_{10}$ be the quotient of the evidence of $M_1$ and that of $M_0$. We allow $k_0 = 0$: then $M_0$ is one law $P_{\theta_0}$ and its evidence is $L_n(\theta_0)$.

::: corollary cor:brvm-bic (The criterion of Schwarz) {lean="none: rests on thm:brvm-laplace"}
Let $M_1$ satisfy the conditions of @thm:brvm-laplace at the true parameter $\theta_0 \in \Theta_1$.

1. Let $\theta_0 = g(\beta_0)$, and let $M_0$ satisfy these conditions at $\beta_0$, or let $k_0 = 0$. Then $\hat\ell_1 - \hat\ell_0 = O_P(1)$ and
$$ \ln B_{10} = \hat\ell_1 - \hat\ell_0 - \frac{k_1 - k_0}{2} \ln n + O_P(1) . $$ {#eq:brvm-bic}
So $B_{10} \to 0$ in probability.
2. Let $\theta_0$ have a positive distance from the set $g(\Theta_0)$. Then there is $\eta > 0$ with $\ln B_{10} \ge \frac{n \eta}{2}$ and $\hat\ell_1 - \hat\ell_0 \ge n\eta$ with a chance that goes to $1$.
:::

::: proof
By @eq:brvm-laplace the logarithm of the evidence of $M_1$ is $\hat\ell_1 - \frac{k_1}{2} \ln n + O_P(1)$, since $\pi(\hat\theta_n)$ goes to a positive number.

*Part 1.* The same holds for $M_0$, and the difference is @eq:brvm-bic. We have $\hat\ell_1 \ge \hat\ell_0 \ge \ell_n(\theta_0)$. By @eq:brvm-taylor with $\theta = \theta_0$
$$ 0 \le \hat\ell_1 - \hat\ell_0 \le \hat\ell_1 - \ell_n(\theta_0) \le n \, (\hat\theta_n - \theta_0)^{\mathsf T} I (\hat\theta_n - \theta_0) $$
with a chance that goes to $1$. The right side is $O_P(1)$ by @thm:mzes-asymptotic-normal.

*Part 2.* Let $2\delta$ be the distance. By @eq:brvm-peak $\hat\ell_0 \le \hat\ell_1 - n \eta$ with a chance that goes to $1$. The evidence of $M_0$ is at most $e^{\hat\ell_0}$, so $\ln B_{10} \ge n \eta - \frac{k_1}{2} \ln n + O_P(1)$.
:::

So a further parameter costs $\frac12 \ln n$. The *criterion of Schwarz* takes the model with the largest value of
$$ \hat\ell_j - \frac{k_j}{2} \ln n . $$ {#eq:brvm-schwarz}
By the corollary it takes the right one of two nested models with a chance that goes to $1$, and the priors do not matter for this. Gideon Schwarz found it as the leading part of the Bayes solution [@schwarz1978].

::: example ex:brvm-coin-evidence ($36$ heads in $100$ tosses)
Let $M_0$ be the fair coin, and let $M_1$ have the uniform prior. The exact evidence of $M_1$ is $\int_0^1 \theta^{36} (1 - \theta)^{64} \, d\theta$, a beta function. The logarithm of $B_{10}$ is

- $1.8481$ exactly;
- $1.8553$ by Laplace's method, with $J_n(\hat\theta_n) = \frac{1}{0.36 \cdot 0.64}$ for $I$;
- $1.6703$ by the criterion, without the constant $\frac12 \ln \frac{2\pi}{J_n}$.

If both models have the prior chance $\frac12$, the posterior chance of the fair coin is $1/(1 + e^{1.8481}) = 0.1361$. The exact two-sided p-value is $0.0066$. The two numbers answer different questions. By @eq:brvm-bic data at a fixed p-value speak more and more for the fair coin as $n$ grows.
:::

::: check chk:brvm-laplace
1. Compare @eq:brvm-laplace with an integral of a normal density. Why does the factor $n^{-k/2}$ appear?
2. The prior density of $M_1$ is spread out: $\pi_1(\theta)$ becomes ten times smaller near $\hat\theta_n$. How does $\ln B_{10}$ change, and does the criterion see it?
3. In part 1 of @cor:brvm-bic, is the $O_P(1)$ in @eq:brvm-bic small?
:::
