---
title: Symmetry
---

Thirty people measure one length with the same instrument. If we move the zero of the scale by $3$ cm, all data grow by $3$, and the estimate should grow by $3$ too. This condition removes the constant rules, and among the rules that satisfy it there is a best one.

## Equivariant estimators

Write $\mathbf{1} = (1, \ldots, 1) \in \mathbb{R}^n$. Let $f$ be a probability density on $\mathbb{R}^n$. In a *location family* the data are
$$ X = \theta \mathbf{1} + \varepsilon , \qquad \theta \in \mathbb{R} , $$ {#eq:dcsn-location}
where $\varepsilon$ has the known density $f$. The coordinates of $\varepsilon$ may be dependent. The density of $P_\theta$ is $f(x - \theta \mathbf{1})$. The loss is $(a - \theta)^2$.

An **equivariant estimator** is a measurable $\delta \colon \mathbb{R}^n \to \mathbb{R}$ with $\delta(x + c \mathbf{1}) = \delta(x) + c$ for all $x \in \mathbb{R}^n$ and $c \in \mathbb{R}$. The mean, the median and every single coordinate are equivariant. For such a rule $\delta(X) - \theta = \delta(\varepsilon)$, so the risk is the number $E_0 \, \delta(X)^2$ for every $\theta$. All risk functions are constant, and to compare two rules we compare two numbers.

::: theorem thm:dcsn-pitman (Pitman) {lean="none: Mathlib has no equivariant estimators"}
Suppose that some equivariant estimator $\delta_0$ has a finite risk. Let $N$ be the set of all $x$ for which $\int f(x - \theta \mathbf{1}) \, d\theta$ is $0$ or $\int (1 + \theta^2) f(x - \theta \mathbf{1}) \, d\theta$ is infinite. Then $P_\theta(N) = 0$ for all $\theta$. The rule
$$ \delta_P(x) = \frac{\int \theta \, f(x - \theta \mathbf{1}) \, d\theta}{\int f(x - \theta \mathbf{1}) \, d\theta} \ \text{ for } x \notin N , \qquad \delta_P(x) = x_n \ \text{ for } x \in N , $$ {#eq:dcsn-pitman}
is equivariant and has the least risk of all equivariant estimators. Every other one with this risk agrees with $\delta_P$ outside a set that is null under every $P_\theta$.
:::

::: proof
*All equivariant rules.* Let $D(x) = (x_1 - x_n, \ldots, x_{n - 1} - x_n)$ be the vector of the differences. If $\delta$ is equivariant, then $\delta_0 - \delta$ does not change under a shift by $c\mathbf{1}$. A shift by $-x_n$ shows that it is a function of $D(x)$. So the equivariant rules are $\delta_0 - v(D)$ with measurable functions $v$.

*The best $v$.* The risk is $E_0 (\delta_0(X) - v(D))^2$. By @prop:cexp-best-predictor it is smallest for $v(D) = E_0(\delta_0(X) \mid D)$, and only for this $v$ up to a null set.

*A formula for it.* The linear map $x \mapsto (D(x), x_n)$ has the determinant $1$. So under $P_0$ the pair $(D, X_n)$ has the density $f(y + t \mathbf{1})$ at $(u, t)$, where $y = (u, 0)$. Also $\delta_0(y + t \mathbf{1}) = \delta_0(y) + t$. The finite risk gives $\int (\delta_0(y) + t)^2 f(y + t \mathbf{1}) \, dt < \infty$ for almost every $u$, and for almost every $u$ in the sense of the law of $D$ the integral of $f(y + t \mathbf{1})$ is positive and finite. For these $u$
$$ v(u) = \delta_0(y) + \frac{\int t \, f(y + t \mathbf{1}) \, dt}{\int f(y + t \mathbf{1}) \, dt} . $$
Let $x = y + x_n \mathbf{1}$ and substitute $t = x_n - \theta$. Then $y + t \mathbf{1} = x - \theta \mathbf{1}$, and
$$ \delta_0(x) - v(D(x)) = x_n - \frac{\int (x_n - \theta) \, f(x - \theta \mathbf{1}) \, d\theta}{\int f(x - \theta \mathbf{1}) \, d\theta} = \delta_P(x) . $$

*The set $N$.* It does not change under shifts, so it is described by $D$, and the last step shows $P_0(N) = 0$. Hence $P_\theta(N) = P_0(N) = 0$. By the substitution $\theta \mapsto \theta + c$ the quotient in @eq:dcsn-pitman is equivariant outside $N$, and $x_n$ is equivariant. The same argument with shifts holds for the null set in the uniqueness, since the difference of two equivariant rules depends only on $D$.
:::

The rule $\delta_P$ is the **Pitman estimator** [@pitman1939]. The formula is a posterior mean: $\delta_P$ is the generalized Bayes rule for Lebesgue measure. The measure that does not change under shifts gives the best rule with this symmetry. @fig:dcsn-shifts shows the likelihoods for a sample and for its shift.

::: figure fig:dcsn-shifts {fig=p7-dcsn-shifts width=0.8}
Five values (points on the lower axis) and their likelihood $\theta \mapsto f(x - \theta \mathbf{1})$ for independent errors with the density $\frac12 e^{-\lvert t \rvert}$. The same five values after a shift by $4$, with their likelihood. The curve moves with the data, and so does its center of mass, the Pitman estimate (vertical lines).
:::

::: example ex:dcsn-pitman-two (Normal and uniform errors)
For independent errors with the law $N(0, 1)$, $f(x - \theta \mathbf{1})$ is a constant in $\theta$ times $e^{-n (\theta - \bar x)^2/2}$. So $\delta_P = \bar X$.

For independent errors that are uniform on $(-\frac12, \frac12)$, $f(x - \theta \mathbf{1})$ is $1$ if $\max_i x_i - \frac12 < \theta < \min_i x_i + \frac12$, and $0$ otherwise. So $\delta_P$ is the *midrange* $\frac12 (\min_i X_i + \max_i X_i)$. Its risk is $\frac{1}{2(n + 1)(n + 2)}$, and the mean has the risk $\frac{1}{12 n}$. For $n = 5$ these are $\frac{1}{84} = 0.0119$ and $\frac{1}{60} = 0.0167$. For large $n$ the first one is of the order $n^{-2}$.
:::

## The best equivariant rule is minimax

::: proposition prop:dcsn-pitman-minimax (Errors with a bounded support) {lean="none: Mathlib has no equivariant estimators"}
Let $f = 0$ outside $[-b, b]^n$ for some $b > 0$. Then $\delta_P$ is minimax among all rules.
:::

::: proof
The rule $X_n$ has a risk of at most $b^2$, so @thm:dcsn-pitman applies. Let $R_0$ be the constant risk of $\delta_P$. For $M > 2b$ let $\pi_M$ be the uniform prior on $[-M, M]$, and let $\delta_M$ be its posterior mean. If $\lvert x_n \rvert \le M - b$, then $f(x - \theta \mathbf{1}) > 0$ needs $\lvert x_n - \theta \rvert \le b$, so $\lvert \theta \rvert \le M$. For such $x \notin N$ the prior density is constant where the likelihood is positive, and $\delta_M(x) = \delta_P(x)$. If $\lvert \theta \rvert \le M - 2b$, then $\lvert X_n \rvert \le M - b$ almost surely under $P_\theta$. Hence
$$ R_0 \ge r(\pi_M) = \frac{1}{2M} \int_{-M}^{M} R(\theta, \delta_M) \, d\theta \ge \frac{1}{2M} \int_{-M + 2b}^{M - 2b} R_0 \, d\theta = \Big( 1 - \frac{2b}{M} \Big) R_0 . $$ {#eq:dcsn-pitman-bound}
So $r(\pi_M) \to R_0$ for $M \to \infty$, and @thm:dcsn-minimax-limit proves the claim.
:::

The same is true for every $f$ for which some equivariant estimator has a finite risk (stated, [@lehmann1998]). The mean of normal data is an example that we know. The reason behind such results is an invariant measure on the group of the shifts. For tests this idea gives the theorem of Hunt and Stein, which is stated in Section 4.7.

The symmetry does not always lead to an admissible rule. The mean of normal data in $\mathbb{R}^3$ is the best rule that is equivariant under all shifts of $\mathbb{R}^3$, and @thm:dcsn-james-stein improves it. The James-Stein rule is not equivariant under shifts, since it knows the point $0$.

::: check chk:dcsn-equivariance
1. Which of these rules are equivariant: the largest value, $\frac{1}{n + 1} \sum_i X_i$, the trimmed mean, the rule $\bar X + 1$?
2. Let $n = 1$ and let $\varepsilon$ have a finite second moment. What is $\delta_P$?
3. Let $\varepsilon$ have a density with $\int \lvert t \rvert f(t) \, dt = \infty$ and $n = 1$. Which hypothesis of @thm:dcsn-pitman fails?
:::
