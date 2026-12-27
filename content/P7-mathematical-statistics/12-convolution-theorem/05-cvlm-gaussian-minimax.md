---
title: The minimax theorem for the normal shift
---

Now we admit all estimators. We begin with the experiment that a smooth model approaches: one observation $X$ with the law $N(h, I^{-1})$, where $h \in \mathbb{R}^k$ is unknown.

## The problem

The matrix $I$ is symmetric with positive eigenvalues, $\dot\psi$ is an $m \times k$ matrix, and $\ell$ is a bowl-shaped loss on $\mathbb{R}^m$. We estimate $\dot\psi h$ by an action $a \in \mathbb{R}^m$ and pay $\ell(a - \dot\psi h)$. A [[randomized-decision-rule|randomized rule]] $\delta$ draws $a$ from a law $\delta(X, \cdot)$ (@def:dcsn-risk). Its risk at $h$ is
$$ R(h, \delta) = E_h \int \ell(a - \dot\psi h) \, \delta(X, da) . $$ {#eq:cvlm-shift-risk}

The rule $\dot\psi X$ has the error $\dot\psi (X - h) \sim N(0, \Sigma)$ with $\Sigma = \dot\psi I^{-1} \dot\psi^{\mathsf T}$, for every $h$. So its risk is the constant $E \, \ell(Z)$ with $Z \sim N(0, \Sigma)$. Has any rule a smaller largest risk? To show that the answer is no, we use normal priors.

## Normal priors

Let $\tau > 0$, let $h$ have the prior law $N(0, \tau^2 \mathbf{1}_k)$, and let
$$ V_\tau = \Big( I + \frac{1}{\tau^2} \mathbf{1}_k \Big)^{-1} . $$ {#eq:cvlm-posterior-cov}
The product of the prior density and the likelihood ratio $e^{h^{\mathsf T} I x - \frac12 h^{\mathsf T} I h}$ from @eq:cgla-gauss-ratio is a constant times
$$ e^{h^{\mathsf T} I x - \frac12 h^{\mathsf T} V_\tau^{-1} h} . $$
This is a constant times the density of $N(V_\tau I x, V_\tau)$ at $h$. So this is the posterior law of $h$, given $X = x$. Let $\zeta \sim N(0, V_\tau)$. For every $x$ and every action $a$ the posterior mean of the loss is
$$ E \, \ell \big( a - \dot\psi V_\tau I x - \dot\psi \zeta \big) \ge E \, \ell(\dot\psi \zeta) , $$ {#eq:cvlm-posterior-loss}
by @lem:cvlm-anderson for the normal vector $- \dot\psi \zeta$ and a constant $W$. For $a = \dot\psi V_\tau I x$ both sides are equal. So $\dot\psi$ times the posterior mean is a [[bayes-rule|Bayes rule]] for every bowl-shaped loss, and the least Bayes risk is
$$ r_\tau = E \, \ell(Z_\tau) , \qquad Z_\tau \sim N \big( 0, \, \dot\psi V_\tau \dot\psi^{\mathsf T} \big) . $$ {#eq:cvlm-bayes-risk}

::: theorem thm:cvlm-gaussian-minimax (Minimax for the normal shift) {lean="none: rests on lem:cvlm-anderson"}
Let $\ell$ be bowl-shaped and $Z \sim N(0, \Sigma)$. Then $r_\tau \to E \, \ell(Z)$ as $\tau \to \infty$, and
$$ \inf_\delta \sup_{h \in \mathbb{R}^k} R(h, \delta) = E \, \ell(Z) , $$ {#eq:cvlm-shift-minimax}
where $\delta$ runs through all randomized rules. The rule $\dot\psi X$ attains it.
:::

::: proof
*The limit of $r_\tau$.* The eigenvalues of $I$ and $V_\tau^{-1} = I + \tau^{-2} \mathbf{1}_k$ belong to the same eigenvectors. So $V_\tau \le I^{-1}$ and $V_\tau \to I^{-1}$. Then $Z$ has the law of $Z_\tau + W$, where $W$ is normal with the covariance $\dot\psi (I^{-1} - V_\tau) \dot\psi^{\mathsf T}$ and independent of $Z_\tau$. So $r_\tau \le E \, \ell(Z)$ by @eq:cvlm-noise. On the other hand $Z_\tau \Rightarrow Z$, because the characteristic functions converge. By @eq:cvlm-lsc $\liminf r_\tau \ge E \, \ell(Z)$.

*The minimax risk.* The largest risk of a rule $\delta$ is at least its mean over the prior. This mean is an integral of the left side of @eq:cvlm-posterior-loss over $x$ and $a$, so it is at least $r_\tau$. Let $\tau \to \infty$. So no rule has a largest risk below $E \, \ell(Z)$, and $\dot\psi X$ has exactly this risk.
:::

The theorem also covers the case $E \, \ell(Z) = \infty$: then every rule has risks that are not bounded.

::: example ex:cvlm-three-losses (One normal mean)
Let $k = m = 1$, $I = 1$ and $\dot\psi = 1$, so $X \sim N(h, 1)$. The minimax risk is $1$ for the squared loss, $0.798$ for the absolute loss and $0.317$ for the loss $\mathbf{1}\{\lvert x \rvert > 1\}$ (@ex:cvlm-interval). The rule is $X$ in all three cases. For the prior with $\tau = 3$ we have $V_\tau = 0.9$, and the least Bayes risk for the squared loss is $0.9$.
:::

The rule $\dot\psi X$ is minimax, but it need not be the only minimax rule. For $X \sim N(h, \mathbf{1}_d)$ with $d \ge 3$ and the loss $\lvert a - h \rvert^2$ the James-Stein estimator has a smaller risk than $X$ at every $h$ (@thm:dcsn-james-stein). Its largest risk is the same. Section 12.8 comes back to this.

::: check chk:cvlm-gaussian-minimax
1. Let $k = m = 1$ and $I = 4$. What is the minimax risk for the absolute loss?
2. The loss is $\mathbf{1}\{\lvert x \rvert > 1\}$, and the posterior law is $N(3, 0.9)$. What is the best action?
3. Where does the proof use that $\ell$ is symmetric?
:::
