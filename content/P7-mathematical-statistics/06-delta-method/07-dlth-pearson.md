---
title: "Pearson's statistic with estimated parameters"
---

Pearson's statistic compares counts with expected counts. If the expected counts contain estimated parameters, each parameter costs one degree of freedom. For which estimates is this true?

There are $m$ cells, and one observation falls into the cell $j$ with the chance $\pi_j(\theta)$, $\theta \in \Theta \subseteq \mathbb{R}^k$. Let $N_1, \ldots, N_m$ be the counts of $n$ independent observations. The estimate $\hat\theta$ is a maximum of the likelihood of the cells, $\sum_j N_j \ln \pi_j(\theta)$. The two statistics are
$$ X_n^2 = \sum_{j=1}^m \frac{(N_j - n \pi_j(\hat\theta))^2}{n \pi_j(\hat\theta)} , \qquad G_n^2 = 2 \sum_{j=1}^m N_j \ln \frac{N_j}{n \pi_j(\hat\theta)} . $$ {#eq:dlth-pearson-statistic}

::: theorem thm:dlth-pearson (Estimated cell chances) {lean="none: Mathlib has no asymptotic theory of estimators"}
Let $\theta_0$ be the true parameter and an inner point of $\Theta$, let all $\pi_j(\theta_0) > 0$, and let $\theta \mapsto \pi(\theta) \in \mathbb{R}^m$ be twice continuously differentiable near $\theta_0$ with a derivative of the rank $k$ at $\theta_0$. Let $k < m - 1$.

1. If $\hat\theta \to \theta_0$ in probability, then $X_n^2 \Rightarrow \chi^2_{m - 1 - k}$ and $G_n^2 - X_n^2 = o_P(1)$.
2. Each maximum $\hat\theta$ is consistent if $\pi(\theta_j) \to \pi(\theta_0)$ implies $\theta_j \to \theta_0$ for all sequences in $\Theta$.
:::

::: proof
*Part 1.* One observation is the number of a cell. Let $\pi = \pi(\theta_0)$, let $\dot\pi$ be the $m \times k$ derivative at $\theta_0$, let $D$ be the diagonal matrix of the $\pi_j$, and let $A = D^{-1/2} \dot\pi$. The score at $\theta_0$ for the cell $j$ is the row $j$ of $\dot\pi$ divided by $\pi_j$, so the information is $A^{\mathsf T} A$. It is invertible, since $A$ has the rank $k$. There are finitely many cells with positive chances near $\theta_0$, so all bounds in the conditions of @cor:mzes-mle hold. Let
$$ Y_n = \tfrac{1}{\sqrt n} D^{-1/2} (N - n \pi) \Rightarrow N(0, \mathbf{1}_m - u u^{\mathsf T}) , \qquad u = \big( \sqrt{\pi_1}, \ldots, \sqrt{\pi_m} \big)^{\mathsf T} , $$
by the central limit theorem for the vector of the $m$ indicators. The chances have the sum $1$, so the columns of $\dot\pi$ have the sum $0$. Hence $A^{\mathsf T} u = 0$ and $G_n s_{\theta_0} = A^{\mathsf T} Y_n$. Let $\Pi = A (A^{\mathsf T} A)^{-1} A^{\mathsf T}$ be the projection onto the range of $A$. By @eq:mzes-mle-law and @thm:dlth-delta
$$ \sqrt n \, D^{-1/2} \big( \pi(\hat\theta) - \pi \big) = A (A^{\mathsf T} A)^{-1} A^{\mathsf T} Y_n + o_P(1) = \Pi Y_n + o_P(1) . $$
We subtract this from $Y_n$:
$$ \tfrac{1}{\sqrt n} D^{-1/2} \big( N - n \pi(\hat\theta) \big) = (\mathbf{1}_m - \Pi) Y_n + o_P(1) . $$ {#eq:dlth-residuals}
In $X_n^2$ the denominators have $\pi_j(\hat\theta) \to \pi_j$. So $X_n^2 = \lvert (\mathbf{1}_m - \Pi) Y_n \rvert^2 + o_P(1)$. The limit law of $Y_n$ is the law of $(\mathbf{1}_m - u u^{\mathsf T}) Z$ with a standard normal $Z$. Since $\Pi u = 0$, we have $(\mathbf{1}_m - \Pi)(\mathbf{1}_m - u u^{\mathsf T}) = \mathbf{1}_m - \Pi - u u^{\mathsf T}$. This matrix is symmetric and idempotent, with the rank $m - k - 1$. So @thm:nlm-idempotent-chi-squared gives the limit law.

Let $E_j = n \pi_j(\hat\theta)$ and $N_j = E_j (1 + \delta_j)$. By @eq:dlth-residuals $\delta_j = O_P(1/\sqrt n)$. Now $(1 + \delta) \ln(1 + \delta) = \delta + \frac12 \delta^2 + O(\delta^3)$ and $\sum_j E_j \delta_j = 0$. So $G_n^2 = \sum_j E_j \delta_j^2 + o_P(1) = X_n^2 + o_P(1)$.

*Part 2.* For chances $p$ and $q$ the inequality $- \ln x \ge 2 (1 - \sqrt x)$ gives
$$ \sum_j p_j \ln \frac{p_j}{q_j} \ge 2 - 2 \sum_j \sqrt{p_j q_j} = \sum_j \big( \sqrt{p_j} - \sqrt{q_j} \big)^2 . $$
Let $p = N/n$, so $p \to \pi$ in probability. At a maximum $\hat\theta$ the left side for $q = \pi(\hat\theta)$ is at most the left side for $q = \pi(\theta_0)$, and this goes to $0$. So $\pi(\hat\theta) \to \pi(\theta_0)$ in probability, and $\hat\theta \to \theta_0$ by the hypothesis.
:::

This is the statement @prop:hyt-pearson-df, which does not list its conditions. R. A. Fisher brought the degrees of freedom into statistics in 1922, in a paper on contingency tables [@fisher1922b].

*Independence.* Let a table have $a$ rows and $b$ columns, and let $\pi_{ij} = \alpha_i \beta_j$ with positive $\alpha_i$ and $\beta_j$ of the sum $1$. There are $k = (a - 1) + (b - 1)$ free parameters. The sums of the rows and columns of $\pi$ give the parameters back by a linear map. So the derivative has the rank $k$, and the condition in part 2 holds. The number of degrees of freedom is $ab - 1 - k = (a - 1)(b - 1)$, as in @prop:hyt-independence-test. For the table of Section 6.1, read as one sample of $40$ patients, it is $1$, although no margin is fixed.

::: figure fig:dlth-pearson-df {fig=p7-dlth-pearson-df width=0.85}
The exact distribution function of $X^2$ (steps) for two groups of $20$ with the same chance $0.4$ of success, and the distribution functions of $\chi^2_1$ (solid) and of $\chi^2_3$ (dashed). With $3$ degrees of freedom, the number for known chances, the test would hardly ever reject.
:::

::: example ex:dlth-horse (Deaths by horse kick)
Bortkiewicz counted deaths by horse kick for $10$ corps in $20$ years [@bortkiewicz1898]. The counts for $0$, $1$, $2$ and at least $3$ deaths in a corps in one year are $109$, $65$, $22$ and $4$ (@ex:hyt-horse-fit). In the Poisson model the likelihood of these four cells has its maximum at $\hat\lambda = 0.608$. This gives $X^2 = 0.324$ with $4 - 1 - 1 = 2$ degrees of freedom and the p-value $0.850$. The mean of the full data is $0.61$, and here $X^2$ is $0.324$ too. But @thm:dlth-pearson does not cover this second estimate.
:::

What is the law for the estimate from the full data, before the grouping into cells? Under regularity conditions Chernoff and Lehmann found the limit law of
$$ \chi^2_{m - 1 - k} + \sum_{j=1}^k \lambda_j Z_j^2 , \qquad 0 \le \lambda_j < 1 , $$ {#eq:dlth-chernoff-lehmann}
with independent terms and numbers $\lambda_j$ that may depend on $\theta_0$ [@chernofflehmann1954]. We state this without a proof. So the distribution function of the limit lies between those of $\chi^2_{m - 1}$ and $\chi^2_{m - 1 - k}$. The critical value of $\chi^2_{m - 1 - k}$ rejects too often, and the one of $\chi^2_{m - 1}$ too seldom. For the horse kicks the p-value lies between $0.850$ and $0.955$, so the difference does not matter.

::: check chk:dlth-pearson
1. How many degrees of freedom has the test of a normal law with unknown mean and variance and $8$ cells, if the estimates come from the cells?
2. Why must the derivative of $\pi$ have the rank $k$? Take $\pi$ that depends on $\theta_1 + \theta_2$ only.
3. Why is $\hat\lambda = 0.608$ slightly different from $0.61$?
:::
