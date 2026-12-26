---
title: Two machines and their failures
---

Two machines of the same type run for the same time. The first one fails $10$ times and the second one $22$ times. Is the first machine better, or is this chance?

Let the numbers of failures $X$ and $Y$ be independent [[poisson-distribution|Poisson]] variables with the means $\lambda_1$ and $\lambda_2$. The sum is $X + Y = 32$. By @ex:smod-two-poisson the law of $X$, given the sum $n$, is binomial with $n$ trials and the chance $p = \frac{\lambda_1}{\lambda_1 + \lambda_2}$. If the machines are equally good, then $p = \frac12$, whatever the common mean is. The unknown size of the two means has gone. So we can compute, as in @fig:umpt-two-machines,
$$ P(X \le 10 \mid X + Y = 32) = \sum_{j = 0}^{10} \binom{32}{j} 2^{-32} = 0.0251 . $$ {#eq:umpt-opening-tail}
That is the p-value against the alternative that the first machine is better. Against the alternative that the machines differ, we double it and get $0.0501$.

::: figure fig:umpt-two-machines {fig=p7-umpt-two-machines width=0.8}
The law of the number of failures of the first machine, given $32$ failures in all, if the machines are equally good. The filled bars are the values that are at most $10$. Their sum is $0.0251$. The tinted bars on the right are the values that are at least $22$.
:::

This is a convincing computation, and it leaves four questions open.

- We computed as if the sum $32$ had been fixed before the experiment. It was not. Do we lose something? Perhaps another test uses the data better, for example one that looks at the difference $X - Y$ or at $\sqrt X - \sqrt Y$.
- The test has a level for given data, but the values of $X$ are whole numbers. The chance of a rejection of $p = \frac12$ jumps from $0.0251$ to $0.0551$ when we add the value $11$. What do we do if the level must be $0.05$?
- Against two sides we doubled a tail. Why? By @prop:hyt-no-two-sided-ump no test is best against both sides. Is there a sense in which some two-sided test is best?
- What if the question is not "do they differ", but "are they nearly equal"?

The answer to the first question is that nothing is lost: among all tests of the kind called unbiased, the test with the sum given is the best one, for every pair $(\lambda_1, \lambda_2)$ in the alternative. This is @thm:umpt-umpu-nuisance, the main theorem of the chapter. The same theorem shows that the t test of Student is best, and it treats the comparison of two proportions.

## What we know

We test $H_0 : \theta \in \Theta_0$ against $H_1 : \theta \in \Theta_1$, where $\Theta_0$ and $\Theta_1$ are disjoint sets of parameters. A test is a measurable function $\phi$ from the sample space to $[0, 1]$: for the data $x$ we reject $H_0$ with the chance $\phi(x)$ (@def:hyt-randomized). Its [[power-function|power function]] is $\beta(\theta) = E_\theta \phi(X)$. It has the *level* $\alpha$ if $\beta(\theta) \le \alpha$ for all $\theta \in \Theta_0$. A [[uniformly-most-powerful-test|uniformly most powerful]] test, in short a UMP test, has the largest power at every $\theta \in \Theta_1$ among all tests with this level.

P2 found UMP tests in two cases. Between two laws, the test of Neyman and Pearson rejects where the ratio of the densities is large (@thm:hyt-neyman-pearson). In a family with a [[monotone-likelihood-ratio|monotone likelihood ratio]] the one-sided test is UMP (@thm:hyt-karlin-rubin). In both cases the hypothesis fixes one number, the size at one point. This chapter needs tests that satisfy two or more conditions at once, so it begins with a lemma for this.

::: check chk:umpt-opening
1. Compute the chance $P(X = 11 \mid X + Y = 32)$ for equally good machines from the numbers $0.0251$ and $0.0551$ in the text.
2. The second machine ran twice as long as the first one. Which value of $p$ belongs to equally good machines?
3. Which of the two p-values, $0.0251$ or $0.0501$, answers the question "Is the first machine better?" What must be true about the moment when the question was chosen?
:::
