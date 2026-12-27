---
title: The F test without normal errors
---

The $F$ test of P2 is exact for normal errors. For other errors it is right in the limit if no single observation has a large influence on the fit. This is a condition on the design.

For each $n$ let $y = X \beta + e$ with a fixed $n \times p$ matrix $X$ of the rank $p$. Let $\mathcal{H} = X (X^{\mathsf T} X)^{-1} X^{\mathsf T}$ be the hat matrix, with the diagonal entries $h_{ii}$. The hypothesis is $C \beta = 0$ with a $q \times p$ matrix $C$ of the rank $q$, and $F$ is the statistic @eq:nlm-f. The numbers $p$ and $q$ do not depend on $n$, but $X$ and $C$ may.

::: theorem thm:dlth-f-test (The F test in large samples) {lean="none: Mathlib has no linear models"}
Let the errors $e_i$ be independent with one law, the mean $0$ and a variance $\sigma^2 \in (0, \infty)$. Let the hypothesis be true, and let $\max_i h_{ii} \to 0$ for $n \to \infty$. Then $q F \Rightarrow \chi^2_q$.
:::

::: proof
*The denominator.* Here $\operatorname{RSS} = \sum_i e_i^2 - e^{\mathsf T} \mathcal{H} e$, and $e^{\mathsf T} \mathcal{H} e \ge 0$ has the mean $\sigma^2 \operatorname{tr} \mathcal{H} = p \sigma^2$. So it is $O_P(1)$ by Markov's inequality. The law of large numbers for $e_i^2$ gives $\operatorname{RSS}/(n - p) \to \sigma^2$ in probability.

*The numerator.* Let $\mathcal{H}_0$ be the orthogonal projection onto $\{ X \beta : C \beta = 0 \}$, a subspace of the column space of $X$ with the dimension $p - q$. Under the hypothesis $\operatorname{RSS}_0 - \operatorname{RSS} = e^{\mathsf T} (\mathcal{H} - \mathcal{H}_0) e$. The matrix $\mathcal{H} - \mathcal{H}_0$ is a projection of the rank $q$. So it is $U U^{\mathsf T}$ with an $n \times q$ matrix $U$ and $U^{\mathsf T} U = \mathbf{1}_q$, and $\operatorname{RSS}_0 - \operatorname{RSS} = \lvert S_n \rvert^2$ with $S_n = U^{\mathsf T} e$. Let $u_i$ be the row $i$ of $U$. Then $\lvert u_i \rvert^2 = (\mathcal{H} - \mathcal{H}_0)_{ii} \le h_{ii}$.

*The limit of $S_n$.* Let $t \in \mathbb{R}^q$ with $\lvert t \rvert = 1$. Then $t^{\mathsf T} S_n = \sum_i a_i e_i$ with $a_i = t^{\mathsf T} u_i$, $\sum_i a_i^2 = 1$ and $a_i^2 \le m_n = \max_i h_{ii}$. Lindeberg's sum for $a_i e_i / \sigma$ is at most $\sigma^{-2} E e_1^2 \mathbf{1} \{ m_n e_1^2 > \varepsilon^2 \sigma^2 \} \to 0$. So @thm:lind-lindeberg-feller gives $t^{\mathsf T} S_n \Rightarrow N(0, \sigma^2)$, and @thm:chf-cramer-wold gives $S_n \Rightarrow N(0, \sigma^2 \mathbf{1}_q)$. Hence $\lvert S_n \rvert^2 / \sigma^2 \Rightarrow \chi^2_q$, and $q F$ is this divided by a variable that converges to $1$.
:::

This proves @prop:nlm-large-sample. The critical value of $F(q, n - p)$ times $q$ converges to the one of $\chi^2_q$, so the usual $F$ test has the right level in the limit.

::: example ex:dlth-signs (Errors plus and minus one)
Compare two groups of $10$ with errors $\pm 1$ with the chance $\frac12$ each. All $h_{ii}$ are $\frac1{10}$. The law of $F$ is discrete, and the sum over all outcomes gives $P(F > 3.841) = 0.052$. With the critical value $4.414$ of $F(1, 18)$ the size is $0.042$. For groups of $50$ the first chance is $0.057$. A discrete law cannot match $0.05$ exactly.

Now let the first group have one member and the second one $n - 1$, and let the means be equal. The first observation has $h_{11} = 1$ for every $n$. In the limit $F$ is the square of $e_1 / \sigma$, that is, of one error. For the errors $\pm 1$ we get $F \to 1$ in probability, and the test never rejects. Let the errors be $3$ with the chance $0.1$ and $-\frac13$ with the chance $0.9$, with the mean $0$ and the variance $1$. Then $F$ is near $9$ with the chance $0.1$ and near $\frac19$ otherwise. The test rejects with the chance $0.1$ in the limit, not $0.05$.
:::

::: check chk:dlth-f-test
1. Compute the $h_{ii}$ for $a$ groups with the sizes $n_1, \ldots, n_a$. When does the largest one go to $0$?
2. Why is $\sum_i h_{ii} = p$? What does $\max_i h_{ii} \to 0$ say about $p/n$?
3. Where does the proof use that all errors have the same variance?
:::
