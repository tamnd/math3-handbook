---
title: The local asymptotic minimax theorem
---

We now admit every sequence of estimators, also those without any limit law.

## The theorem

The next result is the **local asymptotic minimax theorem**.

::: theorem thm:cvlm-minimax (Local asymptotic minimax) {lean="none: not in Mathlib"}
Let the model have local asymptotic normality at the inner point $\theta_0$ of $\Theta \subseteq \mathbb{R}^k$, with an invertible $I$. Let $\psi \colon \Theta \to \mathbb{R}^m$ be differentiable at $\theta_0$, let $\ell$ be bowl-shaped and $Z \sim N(0, \dot\psi I^{-1} \dot\psi^{\mathsf T})$. Then for every sequence of estimators $T_n$
$$ \sup_J \, \liminf_{n \to \infty} \, \max_{h \in J} \, E_{n,h} \, \ell \Big( \sqrt n \, \big( T_n - \psi(\theta_0 + \tfrac{h}{\sqrt n}) \big) \Big) \ge E \, \ell(Z) , $$ {#eq:cvlm-minimax}
where $J$ runs through all finite subsets of $\mathbb{R}^k$.
:::

The set $J$ is chosen before $n \to \infty$. So for every number $b < E \, \ell(Z)$ there is a finite set of points $h$ such that for all large $n$ the risk at one of the parameters $\theta_0 + h/\sqrt n$ is above $b$. The same holds for the largest risk over a fixed neighbourhood of $\theta_0$.

*Plan of the proof.*

1. A maximum over $J$ is at least a mean over a prior law on $J$.
2. The least mean loss for a finite prior is a continuous function of the likelihood ratios. These have a limit law.
3. A prior on a fine grid stands for the normal prior $N(0, \tau^2 \mathbf{1}_k)$.
4. The normal prior gives $r_\tau$ of Section 12.5. Then $\tau \to \infty$.

## Bayes risks in the limit

For a finite set $J$, weights $\pi_h > 0$ with sum $1$ and a Borel function $\ell_* \colon \mathbb{R}^m \to [0, K]$ let
$$ G(z) = \inf_{a \in \mathbb{R}^m} \sum_{h \in J} \pi_h z_h \, \ell_*(a - \dot\psi h) , \qquad z \in [0, \infty)^J . $$ {#eq:cvlm-g}
If $z_h$ is the likelihood ratio of $h$ against $0$, then $G(z)$ is the posterior loss of the best action, up to a factor. In the limit the likelihood ratio of $h$ against $0$ is, with $\Delta \sim N(0, I)$,
$$ \Lambda(h) = e^{h^{\mathsf T} \Delta - \frac12 h^{\mathsf T} I h} . $$ {#eq:cvlm-ratio}

::: lemma lem:cvlm-bayes-limit (Bayes risks in the limit) {lean="none: rests on thm:cgla-lan"}
Let the model have local asymptotic normality at $\theta_0$. Let $a_n$ be random vectors in $\mathbb{R}^m$ that are functions of the data and perhaps of an independent random number. Then
$$ \liminf_{n \to \infty} \sum_{h \in J} \pi_h E_{n,h} \, \ell_*(a_n - \dot\psi h) \ge E \, G \big( (\Lambda(h))_{h \in J} \big) . $$ {#eq:cvlm-bayes-limit}
:::

::: proof
*The function $G$ is continuous.* For each $a$ the sum in @eq:cvlm-g changes by at most $K \sum_h \pi_h \lvert z_h - z_h' \rvert$ if we replace $z$ by $z'$. An infimum of functions with this property has it too.

*The bound for each $n$.* Let $\Lambda_n(h)$ be the likelihood ratio for $n$ data: the density of the part of $P^n_{\theta_0 + h/\sqrt n}$ that has a density with respect to $P^n_{\theta_0}$. Since $\ell_* \ge 0$,
$$ E_{n,h} \, \ell_*(a_n - \dot\psi h) \ge E_{n,0} \big[ \Lambda_n(h) \, \ell_*(a_n - \dot\psi h) \big] . $$
We multiply by $\pi_h$ and add. The integrand is at least $G((\Lambda_n(h))_h)$ for every $a_n$. So the sum in @eq:cvlm-bayes-limit is at least $E_{n,0} \, G((\Lambda_n(h))_h)$.

*The limit.* By @eq:cgla-lan $\ln \Lambda_n(h) = h^{\mathsf T} \Delta_n - \frac12 h^{\mathsf T} I h + o_P(1)$ under $\theta_0$ for each of the finitely many $h \in J$, with the same $\Delta_n \Rightarrow \Delta$. So $(\Lambda_n(h))_{h \in J} \Rightarrow (\Lambda(h))_{h \in J}$ by @thm:wconv-slutsky and @thm:wconv-mapping. The function $G$ is continuous and not negative, so the argument of @eq:cvlm-lsc applies to it.
:::

## The proof

The loss must allow small moves of its argument. For $\varepsilon > 0$ the *lower envelope* of $\ell$ is
$$ \ell_\varepsilon(x) = \inf_{\lvert y - x \rvert \le \varepsilon} \ell(y) . $$ {#eq:cvlm-envelope}
A lower semicontinuous function has a minimum on each closed ball, so the infimum is attained. It follows that $\{\ell_\varepsilon \le c\}$ is the set of all sums of a point of $\{\ell \le c\}$ and a point of the ball $\{\lvert y \rvert \le \varepsilon\}$. Such a set is closed, convex and symmetric, so $\ell_\varepsilon$ is bowl-shaped. We need three more facts:

- $\ell(x) \ge \ell_\varepsilon(x')$ if $\lvert x - x' \rvert \le \varepsilon$;
- $\ell_\varepsilon(x) \ge \ell_{2 \varepsilon}(x')$ if $\lvert x - x' \rvert \le \varepsilon$;
- $\ell_\varepsilon(x)$ goes up to $\ell(x)$ as $\varepsilon$ goes down to $0$.

For the last one let $\ell_\varepsilon(x) = \ell(y_\varepsilon)$ with $\lvert y_\varepsilon - x \rvert \le \varepsilon$. Then $\liminf \ell(y_\varepsilon) \ge \ell(x)$, since $\ell$ is lower semicontinuous.

::: proof (Proof of @thm:cvlm-minimax)
Let $r$ be the left side of @eq:cvlm-minimax. Fix $K, \varepsilon, \tau > 0$, and let $\ell^K = \min \{\ell, K\}$. This loss is bowl-shaped, and so are its envelopes $\ell^K_\varepsilon$.

*Step 1: a finite prior.* Let $J$ be finite with weights $\pi_h$, and let $a_n = \sqrt n \, (T_n - \psi(\theta_0))$. By @eq:cvlm-target the error at $h$ differs from $a_n - \dot\psi h$ by less than $\varepsilon$ for all $h \in J$, if $n$ is large. Then the loss at $h$ is at least $\ell^K_\varepsilon(a_n - \dot\psi h)$. A maximum is at least a mean. So @lem:cvlm-bayes-limit with $\ell_* = \ell^K_\varepsilon$ gives
$$ r \ge E \, \inf_a \sum_{h \in J} \pi_h \Lambda(h) \, \ell^K_\varepsilon(a - \dot\psi h) . $$ {#eq:cvlm-step-one}

*Step 2: the grid.* Let $p$ be the density of $N(0, \tau^2 \mathbf{1}_k)$, and let $Q$ be a cube around $0$. Cut $Q$ into equal small cubes $Q_j$ with centres $h_j$, so small that $\lvert \dot\psi (h - h_j) \rvert \le \varepsilon$ for $h \in Q_j$. Let $J$ be the set of the centres, with weights $\pi_j = \int_{Q_j} p / \int_Q p \ge \int_{Q_j} p$. For $h \in Q_j$ we have $\ell^K_\varepsilon(a - \dot\psi h_j) \ge \ell^K_{2 \varepsilon}(a - \dot\psi h)$. So for every $a$
$$ \begin{aligned} & \sum_j \pi_j \Lambda(h_j) \, \ell^K_\varepsilon(a - \dot\psi h_j) \\ & \quad \ge \sum_j \int_{Q_j} p(h) \Lambda(h_j) \, \ell^K_{2 \varepsilon}(a - \dot\psi h) \, dh \\ & \quad \ge \int_{\mathbb{R}^k} p(h) \Lambda(h) \, \ell^K_{2 \varepsilon}(a - \dot\psi h) \, dh - K (B_1 + B_2) , \end{aligned} $$
with the two errors
$$ B_1 = \int_{\mathbb{R}^k \setminus Q} p(h) \Lambda(h) \, dh , \qquad B_2 = \sum_j \int_{Q_j} p(h) \lvert \Lambda(h) - \Lambda(h_j) \rvert \, dh . $$
They do not depend on $a$. First, $E \Lambda(h) = 1$, so $E B_1 = \int_{\mathbb{R}^k \setminus Q} p$, which is small for a large cube. Second, $E \Lambda(h) \Lambda(g) = e^{h^{\mathsf T} I g}$, and so
$$ E \big( \Lambda(h) - \Lambda(g) \big)^2 = e^{h^{\mathsf T} I h} - 2 e^{h^{\mathsf T} I g} + e^{g^{\mathsf T} I g} . $$
This is a continuous function on $Q \times Q$ that is $0$ for $g = h$. So $E \lvert \Lambda(h) - \Lambda(h_j) \rvert$ is small for all $j$ and all $h \in Q_j$ together if the cubes are small, and then $E B_2$ is small.

*Step 3: the normal prior.* By @eq:cvlm-shift-ratio $\Lambda(h)$ is the likelihood ratio in the experiment $N(h, I^{-1})$ at the observation $I^{-1} \Delta$. So $p(h) \Lambda(h)$ is, as a function of $h$, a number $c(\Delta)$ times the density of $N(V_\tau \Delta, V_\tau)$. By @eq:cvlm-posterior-loss for the loss $\ell^K_{2 \varepsilon}$, for every $a$,
$$ \int p(h) \Lambda(h) \, \ell^K_{2 \varepsilon}(a - \dot\psi h) \, dh \ge c(\Delta) \, E \, \ell^K_{2 \varepsilon}(Z_\tau) , $$
where $Z_\tau$ is the vector of @eq:cvlm-bayes-risk. Here $c(\Delta) = \int p(h) \Lambda(h) \, dh$, and $E \, c(\Delta) = 1$. We take the infimum over $a$ and the mean in @eq:cvlm-step-one. For each cube the grid becomes fine, and then the cube grows. The result is
$$ r \ge E \, \ell^K_{2 \varepsilon}(Z_\tau) . $$ {#eq:cvlm-step-three}

*Step 4: the last limits.* Let $\tau \to \infty$. By @thm:cvlm-gaussian-minimax for the loss $\ell^K_{2 \varepsilon}$ we get $r \ge E \, \ell^K_{2 \varepsilon}(Z)$. Let $\varepsilon \to 0$ and then $K \to \infty$. In both limits the losses go up, to $\ell^K$ and to $\ell$. By monotone convergence $r \ge E \, \ell(Z)$.
:::

## The bound is reached

::: corollary cor:cvlm-attained (Estimators that reach the bound) {lean="none: rests on thm:cvlm-minimax"}
Let $T_n$ be regular for $\psi$ at $\theta_0$ with the limit law $N(0, \Sigma)$ of $Z$. Let $\ell$ be bounded and bowl-shaped. Let $\ell$ be continuous, or let $\dot\psi$ have the rank $m$. Then for every $h$
$$ E_{n,h} \, \ell \Big( \sqrt n \, \big( T_n - \psi(\theta_0 + \tfrac{h}{\sqrt n}) \big) \Big) \to E \, \ell(Z) . $$ {#eq:cvlm-attained}
So in @eq:cvlm-minimax equality holds for $T_n$.
:::

::: proof
The error converges to $Z$ in law under $\theta_0 + h/\sqrt n$. A bounded function that is continuous off a set of chance $0$ for $Z$ keeps the limit (@thm:wconv-mapping). This settles the first case.

In the second case $\Sigma$ is invertible, so $Z$ has a density. We show that $\ell$ is continuous off a set of Lebesgue measure $0$. Let $\ell$ jump at $x$. Since $\ell$ is lower semicontinuous, there are $x_n \to x$ and a rational $c$ with $\ell(x_n) > c > \ell(x)$. So $x$ lies in $C = \{\ell \le c\}$ but not in its interior. It is enough that $C$ without its interior has measure $0$.

The set $C$ is convex and symmetric. If it lies in a subspace of a smaller dimension, its measure is $0$. If not, it contains $m$ independent vectors and their negatives, so it contains a ball $B$ around $0$. For $x \in C$ and $0 < t < 1$ the set $t x + (1 - t) B$ lies in $C$, so $t x$ is an inner point. Let $C'$ be the part of $C$ in a large ball around $0$. Then $t C'$ lies in the interior of $C$ and in the same large ball. So the points of $C'$ that are not in the interior of $C$ have a measure of at most $(1 - t^m) \lvert C' \rvert$. Let $t \to 1$.
:::

For a loss that is not bounded, like $\lvert x \rvert^2$, one needs more: the losses of $T_n$ must be uniformly integrable under $\theta_0 + h/\sqrt n$ (@prop:wconv-ui-means).

A rule can have a smaller risk at some $h$ (@fig:cvlm-minimax). For one normal mean and the squared loss the minimax risk is also smaller if only $\lvert h \rvert \le c$ is admitted for a fixed $c$ (@exr:cvlm-ball).

::: figure fig:cvlm-minimax {fig=p7-cvlm-minimax width=0.8}
The risk $n E_{n,h} (T_n - h/\sqrt n)^2$ for one normal mean, $\theta_0 = 0$ and $n = 100$, against $h$: the mean (solid), Hodges's estimator (thick, colored) and $\frac34 \bar X$ (dashed). The bound of @thm:cvlm-minimax for the largest risk is $1$.
:::

::: check chk:cvlm-local-minimax
1. Let $T_n = \psi(\theta_0)$. Compute the left side of @eq:cvlm-minimax for $k = m = 1$, $\dot\psi = 1$ and the squared loss.
2. Is the bound true for the one set $J = \{0\}$ in place of the supremum over $J$?
3. Let $m = 1$, $\ell = \mathbf{1}\{\lvert x \rvert > 0\}$ and $\dot\psi \ne 0$. What is the bound? What is it for $\dot\psi = 0$?
:::
