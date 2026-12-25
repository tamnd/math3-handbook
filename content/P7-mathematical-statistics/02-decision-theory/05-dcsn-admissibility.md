---
title: Admissible rules
---

The mean of normal data is a generalized Bayes rule, and @prop:dcsn-bayes-admissible does not reach it. Colin Blyth found a method that compares such a rule with a sequence of Bayes rules [@blyth1951].

## Blyth's method

The definitions of $r(\pi, \delta)$ and $r(\pi)$ in @eq:dcsn-bayes-risk make sense for each finite measure $\pi$ on $\Theta$, also when $\pi(\Theta) \ne 1$. If we multiply $\pi$ by a number $c > 0$, we multiply both by $c$, and the Bayes rules stay the same.

::: theorem thm:dcsn-blyth (Blyth's method) {lean="none: Mathlib has no admissible rules"}
Suppose that each rule with a finite risk function has a continuous one. Let $\delta$ be a rule with a finite risk function, and let $\pi_1, \pi_2, \ldots$ be finite measures on $\Theta$ with the following properties.

1. $r(\pi_j, \delta) < \infty$ for every $j$.
2. For each nonempty open subset $U$ of $\Theta$ there are $c > 0$ and $j_0$ with $\pi_j(U) \ge c$ for all $j \ge j_0$.
3. $r(\pi_j, \delta) - r(\pi_j) \to 0$ for $j \to \infty$.

Then $\delta$ is admissible.
:::

::: proof
Suppose that $\delta'$ is better than $\delta$. Then $\delta'$ has a finite risk function too, and both risk functions are continuous. As in the proof of @prop:dcsn-bayes-admissible there are $\varepsilon > 0$ and a nonempty open set $U$ with $R(\theta, \delta') \le R(\theta, \delta) - \varepsilon$ for $\theta \in U$. Everywhere else $R(\theta, \delta') \le R(\theta, \delta)$. Integrate with respect to $\pi_j$. For $j \ge j_0$
$$ r(\pi_j, \delta) - r(\pi_j) \ge r(\pi_j, \delta) - r(\pi_j, \delta') \ge \varepsilon \, \pi_j(U) \ge \varepsilon c > 0 , $$
which contradicts property 3. The differences have a meaning by property 1.
:::

This is **Blyth's method**. Property 2 says that the measures do not fade away on any part of $\Theta$. Property 3 says that $\delta$ is nearly as good as the Bayes rule, in total and not in the mean. With probability measures instead of finite measures, properties 2 and 3 are often in conflict: a prior that is spread over all of $\mathbb{R}$ has little mass in $U$.

## The mean in one dimension

::: theorem thm:dcsn-mean-admissible (The mean of normal data is admissible) {lean="none: Mathlib has no admissible rules"}
Let $X_1, \ldots, X_n$ be a sample from $N(\theta, \sigma^2)$ with $\theta \in \mathbb{R}$ and a known $\sigma^2 > 0$. For the squared loss $\bar X$ is admissible.
:::

::: proof
*Reduction.* The mean $\bar X$ is sufficient. By @prop:dcsn-sufficient-rules it is enough to compare $\bar X$ with rules that use only $\bar X$. A change of the unit of length turns $\bar X$ into a variable with variance $1$ and multiplies all risks by one number. So let $X$ have the law $N(\theta, 1)$, and let $\delta(X) = X$, with the risk $1$.

*Finite risk functions are continuous.* Let a rule have a finite risk for all $\theta$. Its risk is
$$ R(\theta) = \int_{\mathbb{R}} h(\theta, x) \, \varphi_0(x - \theta) \, dx , \qquad h(\theta, x) = \int (a - \theta)^2 \, \delta'(x, da) . $$
Fix numbers $b < c$, and let $\theta \in [b, c]$. For real $x$ we have $e^{\theta x} \le e^{bx} + e^{cx}$, so there is a constant $C$ that depends only on $b$ and $c$ with
$$ \varphi_0(x - \theta) \le C \, (\varphi_0(x - b) + \varphi_0(x - c)) . $$ {#eq:dcsn-normal-dominated}
Also $(a - \theta)^2 \le 2 (a - b)^2 + 2 (c - b)^2$, and the same holds with $c$ in place of $b$ in the first term. So the integrand is at most
$$ C \, \big( 2 h(b, x) + 2 (c - b)^2 \big) \varphi_0(x - b) + C \, \big( 2 h(c, x) + 2 (c - b)^2 \big) \varphi_0(x - c) , $$
which is integrable, since $R(b)$ and $R(c)$ are finite. For almost every $x$ the function $h(\cdot, x)$ is a polynomial in $\theta$, so the integrand is continuous in $\theta$. By dominated convergence (@thm:mct-dominated) $R$ is continuous on $[b, c]$.

*The measures.* Let $\pi_j = \sqrt j \cdot N(0, j)$, a measure with the mass $\sqrt j$. By @eq:dcsn-normal-bayes-risk with $d = n = \sigma = 1$ and $\tau^2 = j$, the Bayes risk for the prior $N(0, j)$ is $\frac{j}{1 + j}$. The rule $X$ has the risk $1$ everywhere. So
$$ r(\pi_j, \delta) - r(\pi_j) = \sqrt j \, \Big( 1 - \frac{j}{1 + j} \Big) = \frac{\sqrt j}{1 + j} \to 0 . $$ {#eq:dcsn-blyth-gap}
The measure $\pi_j$ has the density $\sqrt j \cdot \frac{1}{\sqrt{2 \pi j}} \, e^{-\theta^2/(2j)} = \frac{1}{\sqrt{2\pi}} \, e^{-\theta^2/(2j)}$, where $\pi$ is the number. This grows with $j$. So $\pi_j(U) \ge \pi_1(U) > 0$ for each nonempty open $U$ and all $j$. All hypotheses of @thm:dcsn-blyth hold.
:::

@fig:dcsn-blyth shows why the method works. The Bayes rule for $N(0, j)$ is $\frac{j}{1 + j} X$. It has a smaller risk than $X$ near $0$ and a larger one far from $0$.

::: figure fig:dcsn-blyth {fig=p7-dcsn-blyth width=1.0 panels=2}
(a) The risk of $X$, which is $1$ (thick line), and the risks $(j^2 + \theta^2)/(1 + j)^2$ of the Bayes rules for the priors $N(0, j)$ with $j = 1$, $4$ and $16$. (b) The difference of the Bayes risks for the measures with the constant density $1/\sqrt{2\pi}$ at $0$ in each coordinate. In one dimension it is $\sqrt j/(1 + j)$ and tends to $0$. In two dimensions it is $2j/(1 + j)$ and tends to $2$.
:::

## Two dimensions, and more

For $d = 2$ the same measures do not work. The measure that keeps the density at $0$ is $j \cdot N(0, j \mathbf{1}_2)$, and the difference of the Bayes risks is $j \cdot \frac{2}{1 + j} \to 2$. The mean is still admissible for $d = 2$. Charles Stein proved this in 1956 [@stein1956a]. The proof needs priors whose density falls more slowly than a normal one, and @exr:dcsn-plane carries it out with Blyth's method. For $d \ge 3$ no choice of priors can work, because the statement is false.

::: pitfall pit:dcsn-admissible-good (Admissible is not the same as good)
The constant rule $3$ is admissible, and nobody would use it. On the other side, an inadmissible rule can be a sensible choice when each better rule is hard to compute, or when the gain is small. The word tells only that no rule is better everywhere. For the choice between two admissible rules we need something else: a prior, the largest risk, or a condition of symmetry as in @sec:dcsn-equivariance.
:::

::: check chk:dcsn-admissibility
1. Compute the risk of the rule $\frac{j}{1 + j} X$ for $N(\theta, 1)$. For which $\theta$ is it smaller than $1$?
2. Which property of @thm:dcsn-blyth fails for the probability measures $\pi_j = N(0, j)$? Which one fails for $\pi_j = j \cdot N(0, j)$?
3. Let $\Theta = \mathbb{R}$ and let $X$ have the law $N(\theta, 1)$. Is $X$ admissible if we know that $\theta \ge 0$?
:::
