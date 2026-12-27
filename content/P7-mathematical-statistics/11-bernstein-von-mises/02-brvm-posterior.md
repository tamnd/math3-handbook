---
title: The posterior law as a random measure
---

Let $\Theta$ be a Borel subset of $\mathbb{R}^k$, and let $X_1, X_2, \ldots$ be independent with the density $p_\theta$ for a $\sigma$-finite measure $\mu$, where $(\theta, x) \mapsto p_\theta(x)$ is jointly measurable. The prior $\pi$ is a probability law on $\Theta$. With $L_n(\theta) = \prod_{i=1}^n p_\theta(X_i)$ the posterior law of @eq:dcsn-posterior is
$$ \Pi_n(B) = \frac{\int_B L_n \, d\pi}{\int_\Theta L_n \, d\pi} \qquad \text{for Borel sets } B \subseteq \Theta . $$ {#eq:brvm-posterior}
If the denominator is not positive and finite, we put $\Pi_n = \pi$. It is finite for $\mu^n$-almost all data, since its integral over $\mu^n$ is $1$ (@thm:fub-tonelli). In the theorems below the chance that it is $0$ goes to $0$. So $\Pi_n$ is a random law. The distance $d_{TV}$ of two random laws on $\mathbb{R}^k$ is a random variable, since finite unions of boxes with rational corners give the same supremum.

If $\pi(B) = 0$, then $\Pi_n(B) = 0$ for all data (@pit:conj-zero-prior). From now on we fix a true parameter $\theta_0$ and take the data from $P_{\theta_0}$.

::: definition def:brvm-consistent (Posterior consistency)
The posterior law has **posterior consistency** at $\theta_0$ if under $P_{\theta_0}$ for each $\varepsilon > 0$
$$ \Pi_n \{ \theta : \lvert \theta - \theta_0 \rvert \ge \varepsilon \} \to 0 \quad \text{in probability} . $$ {#eq:brvm-consistent}
It is *strongly* consistent if the convergence holds with the chance $1$.
:::

::: example ex:brvm-two-priors (Two priors and the same tosses)
Let $30$ percent of the tosses be heads. For the priors $\operatorname{Beta}(1, 1)$ and $\operatorname{Beta}(20, 5)$ the posterior means are $\frac{0.3n + 1}{n + 2}$ and $\frac{0.3n + 20}{n + 25}$. For $n = 10$ they are $0.333$ and $0.657$, for $n = 100$ they are $0.304$ and $0.400$ (@fig:brvm-two-priors). By @prop:conj-concentration both posterior laws gather at the true chance.
:::

::: figure fig:brvm-two-priors {fig=p7-brvm-two-priors width=0.98 panels=3}
The densities of two posterior laws for a coin with $30$ percent heads: prior $\operatorname{Beta}(1, 1)$ (solid) and prior $\operatorname{Beta}(20, 5)$ (dashed). (a) $n = 0$, the two priors. (b) $n = 10$. (c) $n = 100$. The dotted line marks $0.3$.
:::

## The theorem of Schwartz

Recall the [[relative-entropy|relative entropy]] $D(P_{\theta_0} \Vert P_\theta) = E_{\theta_0} \ln \frac{p_{\theta_0}(X_1)}{p_\theta(X_1)}$ of @def:ldev-relative-entropy. For $\varepsilon > 0$ the set
$$ K_\varepsilon = \{ \theta \in \Theta : D(P_{\theta_0} \Vert P_\theta) < \varepsilon \} $$ {#eq:brvm-kl}
is a **Kullback-Leibler neighbourhood** of $\theta_0$. It is measurable by Tonelli's theorem.

A test function $\phi_n = \phi_n(X_1, \ldots, X_n)$ has values in $[0, 1]$. For a set $B \subseteq \Theta$ without $\theta_0$ we speak of **tests with exponentially small errors** if there are constants $C, c > 0$ with
$$ E_{\theta_0} \phi_n \le C e^{-cn} , \qquad \sup_{\theta \in B} E_\theta (1 - \phi_n) \le C e^{-cn} \qquad (n \ge 1) . $$ {#eq:brvm-exponential}

::: theorem thm:brvm-schwartz (Schwartz) {lean="none: not in Mathlib"}
Let $\pi(K_\varepsilon) > 0$ for each $\varepsilon > 0$, and let there be tests with exponentially small errors against $\{ \lvert \theta - \theta_0 \rvert \ge \varepsilon \}$ for each $\varepsilon > 0$. Then the posterior law is strongly consistent at $\theta_0$.
:::

::: proof
Fix $\varepsilon > 0$, let $B = \{ \lvert \theta - \theta_0 \rvert \ge \varepsilon \}$, and take $\phi_n$, $C$ and $c$ from @eq:brvm-exponential. With the chance $1$ all values $p_{\theta_0}(X_i)$ are positive and finite. Let $N_n$ and $I_n$ be the integrals of $L_n(\theta)/L_n(\theta_0)$ for the prior over $B$ and over $\Theta$. Then $\Pi_n(B) = N_n/I_n$ if $0 < I_n < \infty$. Since $E I_n \le 1$, we have $I_n < \infty$ with the chance $1$.

*The denominator.* Let $\delta > 0$ and $\theta \in K_\delta$. The variables $Y_i = \ln \frac{p_\theta}{p_{\theta_0}}(X_i)$ have the finite mean $-D(P_{\theta_0} \Vert P_\theta) > -\delta$. By the strong law (@prop:slaw-iid-truncation) $n\delta + \sum_{i \le n} Y_i \to \infty$ with the chance $1$. So by @thm:fub-tonelli for almost all data this limit holds for $\pi$-almost all $\theta \in K_\delta$. For such data Fatou's lemma (@thm:mct-fatou) gives
$$ \liminf_n \, e^{n\delta} I_n \ge \int_{K_\delta} \liminf_n \, e^{n\delta} \frac{L_n(\theta)}{L_n(\theta_0)} \, \pi(d\theta) = \infty . $$
Hence with the chance $1$ we have $I_n \ge e^{-n\delta}$ for all large $n$.

*The numerator.* Tonelli's theorem changes a mean under $\theta_0$ into a mean over the parameters $\theta \in B$. By @eq:brvm-exponential
$$ E [ (1 - \phi_n) N_n ] = \int_B \int_{\{L_n(\theta_0) > 0\}} (1 - \phi_n) L_n(\theta) \, d\mu^n \, \pi(d\theta) \le C e^{-cn} . $$ {#eq:brvm-swap}
By Markov's inequality $(1 - \phi_n) N_n > e^{-cn/2}$ has a chance of at most $C e^{-cn/2}$. By @thm:borel-cantelli-first this happens only finitely often, with the chance $1$. And $E \sum_n \phi_n < \infty$ gives $\phi_n \to 0$ with the chance $1$.

*The end.* Take $\delta = c/4$. With the chance $1$ for all large $n$
$$ \Pi_n(B) \le \phi_n + (1 - \phi_n) \frac{N_n}{I_n} \le \phi_n + e^{-cn/2} e^{cn/4} \to 0 . $$
This holds for $\varepsilon = 1, \frac12, \frac13, \ldots$ at once, and so for each $\varepsilon > 0$.
:::

::: example ex:brvm-schwartz-coin (The coin)
Let $\theta_0 \in (0, 1)$. The relative entropy is continuous in $\theta \in (0, 1)$, so each $K_\varepsilon$ contains an interval around $\theta_0$. It is enough that the prior gives a positive mass to each such interval. For the tests let $\phi_n = 1$ if the share of heads differs from $\theta_0$ by at least $\frac{\varepsilon}{2}$. By Hoeffding's inequality (@thm:hoeffding) both errors are at most $2 e^{-n\varepsilon^2/2}$.
:::

*Without tests.* A theorem of Doob needs less and says less. We state it without proof [@miller2018]. Let the $X_i$ have values in a Euclidean space, let $\theta \mapsto P_\theta(A)$ be measurable for each $A$, and let $\theta \mapsto P_\theta$ be one-to-one. Then the posterior law is strongly consistent at $\pi$-almost every $\theta_0$.

::: check chk:brvm-posterior
1. Why can $K_\varepsilon$ have the prior mass $0$ even if each ball around $\theta_0$ has a positive mass?
2. The prior for a coin is the uniform law on $(0, \frac12)$, and the truth is $0.6$. Can @eq:brvm-consistent hold?
:::
