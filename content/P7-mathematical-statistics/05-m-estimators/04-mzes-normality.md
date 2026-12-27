---
title: Asymptotic normality
---

Near the target a smooth equation is almost linear, so the central limit theorem gives the law of the error.

## The classical conditions

For a map $\theta \mapsto \psi_\theta(x) \in \mathbb{R}^k$ let $\dot\psi_\theta(x)$ be the $k \times k$ matrix of its partial derivatives, and let $\lvert \cdot \rvert$ be the operator norm for matrices.

::: definition def:mzes-classical (Classical conditions)
Let $\Theta \subseteq \mathbb{R}^k$. The functions $\psi_\theta$ satisfy the *classical conditions* at $\theta_0$ under $P$ if:

1. $\theta_0$ is an interior point of $\Theta$, and $P \psi_{\theta_0} = 0$;
2. there are a ball $U$ around $\theta_0$ and a function $M$ with $P M < \infty$ such that for $P$-almost every $x$ the map $\theta \mapsto \psi_\theta(x)$ is continuously differentiable on $U$, with $\lvert \dot\psi_\theta(x) \rvert \le M(x)$;
3. $P \lvert \psi_{\theta_0} \rvert^2 < \infty$, and the matrix $V = -P \dot\psi_{\theta_0}$ is invertible.

We write $S = P \psi_{\theta_0} \psi_{\theta_0}^{\mathsf T}$.
:::

The following fact is used several times. Let $f_\theta(x)$ be a number, a vector or a matrix that is continuous in $\theta \in U$, with $\lvert f_\theta \rvert \le M$ and $PM < \infty$. Then for measurable $\tilde\theta_n$
$$ \tilde\theta_n \to \theta_0 \text{ in probability} \quad \Rightarrow \quad P_n f_{\tilde\theta_n} \to P f_{\theta_0} \text{ in probability.} $$ {#eq:mzes-local-lln}
For the proof let $q_\delta = \sup \{ \lvert f_\theta - f_{\theta_0} \rvert : \lvert \theta - \theta_0 \rvert \le \delta \}$. It is at most $2M$ and goes to $0$ with $\delta$, so $P q_\delta \to 0$ by dominated convergence (@thm:mct-dominated). For $\lvert \tilde\theta_n - \theta_0 \rvert \le \delta$ we have $\lvert P_n f_{\tilde\theta_n} - P_n f_{\theta_0} \rvert \le P_n q_\delta$. By Markov's inequality this exceeds $\varepsilon$ with a chance of at most $P q_\delta / \varepsilon$. The rest is the law of large numbers for $f_{\theta_0}$.

::: theorem thm:mzes-asymptotic-normal (Asymptotic normality of Z-estimators) {lean="none: Mathlib has no asymptotic theory of estimators"}
Let $\psi_\theta$ satisfy the classical conditions at $\theta_0$. Let $\hat\theta_n \to \theta_0$ in probability and $P_n \psi_{\hat\theta_n} = o_P(1/\sqrt n)$. Then
$$ \sqrt n \, (\hat\theta_n - \theta_0) = V^{-1} G_n \psi_{\theta_0} + o_P(1) \Rightarrow N \big( 0, V^{-1} S V^{-\mathsf T} \big) . $$ {#eq:mzes-linear}
:::

::: proof
With a chance that goes to $1$ the segment from $\theta_0$ to $\hat\theta_n$ lies in $U$. The mean value theorem with one point is false for maps into $\mathbb{R}^k$ with $k \ge 2$. So we integrate the derivative along the segment:
$$ P_n \psi_{\hat\theta_n} - P_n \psi_{\theta_0} = - W_n (\hat\theta_n - \theta_0) , \quad W_n = - \int_0^1 P_n \dot\psi_{\theta_0 + u (\hat\theta_n - \theta_0)} \, du . $$ {#eq:mzes-segment}
The proof of @eq:mzes-local-lln for $f = \dot\psi$ covers this mean along the segment too. So $W_n \to V$ in probability. Hence $W_n$ is invertible with a chance that goes to $1$, and $W_n^{-1} \to V^{-1}$. We multiply @eq:mzes-segment by $\sqrt n$. Since $P \psi_{\theta_0} = 0$, we get $\sqrt n \, (\hat\theta_n - \theta_0) = W_n^{-1} (G_n \psi_{\theta_0} + o_P(1))$. By the central limit theorem $G_n \psi_{\theta_0} \Rightarrow N(0, S)$, so this sequence is $O_P(1)$, and we may replace $W_n^{-1}$ by $V^{-1}$ with an error $o_P(1)$. This error does not change the limit law, by @thm:wconv-slutsky for each linear form and @thm:chf-cramer-wold. The map $V^{-1}$ takes $N(0, S)$ to $N(0, V^{-1} S V^{-\mathsf T})$.
:::

::: figure fig:mzes-linearization {fig=p7-mzes-linearization width=0.8}
For $30$ simulated values from the Cauchy law with the center $\theta_0 = 0$, the curve is the mean score $P_n \psi_\theta$. The line starts at the height $P_n \psi_{\theta_0} = 0.186$ and has the slope $-V = -\frac12$. Its zero $0.371$ is $V^{-1} P_n \psi_{\theta_0}$, the first term of @eq:mzes-linear without the factor $\sqrt n$. The zero of the curve is $\hat\theta_n = 0.280$.
:::

The matrix $V$ need not be symmetric, so the transpose in $V^{-\mathsf T} = (V^{-1})^{\mathsf T}$ matters. It is symmetric if $\psi_\theta$ is the gradient of a criterion.

## Maximum likelihood

::: corollary cor:mzes-mle (The limit law of maximum likelihood) {lean="none: Mathlib has no differentiable statistical models"}
Let the model satisfy the information conditions of @def:unbi-regular on a ball around $\theta_0$, and let the score $s_\theta$ satisfy the classical conditions at $\theta_0$ under $P_{\theta_0}$. Then $V = S = I(\theta_0)$. If $\hat\theta_n \to \theta_0$ in probability and $P_n s_{\hat\theta_n} = o_P(1/\sqrt n)$, then under $P_{\theta_0}$
$$ \sqrt n \, (\hat\theta_n - \theta_0) = I(\theta_0)^{-1} G_n s_{\theta_0} + o_P(1) \Rightarrow N \big( 0, I(\theta_0)^{-1} \big) . $$ {#eq:mzes-mle-law}
:::

::: proof
By definition $S = I(\theta_0)$. We show $V = I(\theta_0)$ by two expansions of $D_t = D(P_{\theta_0} \Vert P_{\theta_0 + t h})$ for a fixed $h$ and $t \to 0$. Let $P = P_{\theta_0}$, $s = s_{\theta_0}$, $p_t = p_{\theta_0 + th}$ and $l_t = \ln (p_t/p_0)$ on the common set $\mathcal{X}_0$.

*With the logarithm.* On $\mathcal{X}_0$ Taylor's formula gives $l_t = t h^{\mathsf T} s + t^2 \int_0^1 (1 - u) \, h^{\mathsf T} \dot s_{\theta_0 + uth} h \, du$. Here $P s = 0$. By the bound $M$ and dominated convergence
$$ D_t = - P l_t = \tfrac12 t^2 \, h^{\mathsf T} V h + o(t^2) , \qquad \lvert l_t \rvert \le t \lvert h^{\mathsf T} s \rvert + t^2 \lvert h \rvert^2 M . $$ {#eq:mzes-first-expansion}

*With the root of the density.* Let $W = 2(\sqrt{p_t/p_0} - 1)$ on $\mathcal{X}_0$. By part 2 of @lem:unbi-interchange $W/t \to h^{\mathsf T} s$ in $L^2(P)$, so $P W^2 = t^2 h^{\mathsf T} I(\theta_0) h + o(t^2)$. Both densities live on $\mathcal{X}_0$, so $\int_{\mathcal{X}_0} p_t \, d\mu = 1$ and
$$ P W = 2 \int_{\mathcal{X}_0} \sqrt{p_t p_0} \, d\mu - 2 = - \int_{\mathcal{X}_0} \big( \sqrt{p_t} - \sqrt{p_0} \big)^2 d\mu = - \tfrac14 P W^2 . $$
Now $l_t = 2 \ln(1 + \frac W2) = W - \frac14 W^2 + R$. For $\lvert W \rvert \le 1$ the series of the logarithm gives $\lvert R \rvert \le \lvert W \rvert^3$. For $\lvert W \rvert > 1$ we have $\lvert R \rvert \le \lvert l_t \rvert + 2 W^2$. For $0 < \eta < 1$ we get
$$ P \lvert R \rvert \le \eta P W^2 + 2 P W^2 \mathbf{1}\{\lvert W \rvert > \eta\} + P \lvert l_t \rvert \mathbf{1}\{\lvert W \rvert > 1\} . $$
The second term is $o(t^2)$, since $W/t$ converges in $L^2(P)$ and $P(\lvert W \rvert > \eta) \to 0$. For the third term we need the bound in @eq:mzes-first-expansion, since the logarithm has no lower bound where $W < -1$. The part with $M$ is $o(t^2)$. By the Cauchy-Schwarz inequality the part with $h^{\mathsf T} s$ is at most
$$ t \, \big( P (h^{\mathsf T} s)^2 \mathbf{1}\{\lvert W \rvert > 1\} \big)^{1/2} P(\lvert W \rvert > 1)^{1/2} = t \cdot o(1) \cdot O(t) , $$
because $P(\lvert W \rvert > 1) \le P W^2 = O(t^2)$. Let $t \to 0$ and then $\eta \to 0$. We get $P \lvert R \rvert = o(t^2)$, so
$$ D_t = - P W + \tfrac14 P W^2 + o(t^2) = \tfrac12 P W^2 + o(t^2) = \tfrac12 t^2 h^{\mathsf T} I(\theta_0) h + o(t^2) . $$

So $h^{\mathsf T} V h = h^{\mathsf T} I(\theta_0) h$ for every $h$. The matrix $V$ is symmetric, since $-\dot s_\theta$ is a matrix of second derivatives. Hence $V = I(\theta_0)$, and @thm:mzes-asymptotic-normal gives @eq:mzes-mle-law.
:::

@thm:mle-asymptotic-normal has the same conclusion for $k = 1$, but it needs a third derivative with an integrable bound $K$ near $\theta_0$. This is stronger, since it gives the integrable bound $\lvert \dot s_\theta \rvert \le \lvert \dot s_{\theta_0} \rvert + \delta K$ for $\lvert \theta - \theta_0 \rvert < \delta$.

::: example ex:mzes-cauchy-law (The limit law for the Cauchy center)
The score is $s_\theta(x) = \frac{2u}{1 + u^2}$ with $u = x - \theta$. Its derivative is bounded by $2$, and $I = \frac12$. So the maximum likelihood estimator, which is consistent by @ex:mzes-cauchy-consistent, has $\sqrt n \, (\hat\theta_n - \theta_0) \Rightarrow N(0, 2)$. The sample mean of these data does not converge at all.
:::

::: pitfall pit:mzes-support (The two matrices can differ)
Let $X$ be $1$ with the chance $\theta^2$ and $0$ otherwise, and let $\theta_0 = 0$. Under $P_0$ only $X = 0$ occurs, with $\ln p_\theta(0) = \ln(1 - \theta^2)$. At $\theta = 0$ its first derivative is $0$ and its second one is $-2$, so $S = 0$ and $V = 2$. The set where the density is positive changes at $\theta_0$, so the information conditions fail.
:::

## Zeros exist, but which one?

::: proposition prop:mzes-roots (One zero near the target) {lean="none: Mathlib has the fixed point theorem, but no theory of estimators"}
Let $\psi_\theta$ satisfy the classical conditions at $\theta_0$. Then there is $\varepsilon > 0$ such that, with a chance that goes to $1$, the equation $P_n \psi_\theta = 0$ has exactly one solution $\hat\theta_n$ with $\lvert \theta - \theta_0 \rvert \le \varepsilon$. Let $\hat\theta_n = \theta_0$ on the other events. Then $\hat\theta_n$ is measurable, and $\hat\theta_n \to \theta_0$ in probability.
:::

::: proof
Let $B$ be the closed ball around $\theta_0$ with the radius $\varepsilon$, and let $g_n(\theta) = \theta + V^{-1} P_n \psi_\theta$. The fixed points of $g_n$ are the solutions. With $q_\varepsilon$ as in the proof of @eq:mzes-local-lln for $f = \dot\psi$, the norm of the derivative $V^{-1} (V + P_n \dot\psi_\theta)$ of $g_n$ on $B$ is at most $\lvert V^{-1} \rvert \, \big( \lvert V + P_n \dot\psi_{\theta_0} \rvert + P_n q_\varepsilon \big)$. Choose $\varepsilon$ with $\lvert V^{-1} \rvert \, P q_\varepsilon < \frac14$. By the law of large numbers, with a chance that goes to $1$ this norm is at most $\frac12$ on $B$, and $\lvert V^{-1} P_n \psi_{\theta_0} \rvert \le \frac\varepsilon2$. Then $g_n$ is a contraction on $B$, and $\lvert g_n(\theta) - \theta_0 \rvert \le \frac12 \lvert \theta - \theta_0 \rvert + \lvert V^{-1} P_n \psi_{\theta_0} \rvert \le \varepsilon$. So $g_n$ maps $B$ into $B$, and by Banach's fixed point theorem (@thm:cmap-banach) it has exactly one fixed point. This is a limit of iterates from $\theta_0$, so it is measurable. The last inequality for $\theta = \hat\theta_n$ gives $\lvert \hat\theta_n - \theta_0 \rvert \le 2 \lvert V^{-1} P_n \psi_{\theta_0} \rvert \to 0$.
:::

The ball depends on the unknown $\theta_0$, so the proposition does not say which zero is the good one.

::: pitfall pit:mzes-several-zeros (A zero of the likelihood equation need not be consistent)
The six values $-5.1$, $-4.3$, $0.2$, $0.9$, $6.4$, $7.0$ from a Cauchy law have a log-likelihood with three local maxima, near $-4.21$, $0.51$ and $6.34$. Each is a zero of the score. More data do not cure this [@reeds1985]. Let $\theta_0 = 0$, and suppose that the largest value $X_{(n)}$ is above $3n + 1$ and all others are at most $n$. At $\theta = X_{(n)} - 1$ the largest value adds $1$ to the sum of the scores, and each other value adds more than $-\frac1n$. So the sum is positive there, and at $\theta = X_{(n)}$ it is negative. Between them is a zero beyond $3n$. The chance of this event is $n \, P(X > 3n + 1) \, P(X \le n)^{n - 1} \to \frac{1}{3 \pi} e^{-1/\pi} = 0.077$. So the largest zero is not consistent.
:::

::: check chk:mzes-normality
1. Compute $V$ and $S$ for $\psi_\theta(x) = 2(x - \theta)$. Why does the factor $2$ not matter for the limit law?
2. In which step of the proof of @cor:mzes-mle do we use that all densities are positive on the same set?
3. For the Cauchy law, which standard error does the theorem give for $n = 200$?
:::
