---
title: Exercises
---

::: exercise exr:hyt-t-data {level=1}
The ten batteries of brand B in @ex:cint-batteries have the mean 17.58 hours and $s^2 = 1.753$. Carry out the two-sided t test of $\mu = 18$ at the level 0.05, with $t_{9, 0.025} = 2.262$, and give the p-value as a range from the table of $t_9$. Does the test show that the mean is 18?
:::

::: exercise exr:hyt-binomial-p {level=1}
A survey finds that 8 of 20 students walk to school. Test $H_0 : p = \frac12$ against $H_1 : p < \frac12$, where $p$ is the proportion of walkers. Give the exact p-value and the two-sided p-value.
:::

::: exercise exr:hyt-size-region {level=1}
A coin is tossed five times, and $X$ is the number of heads. Test $H_0 : p = \frac12$ against $H_1 : p > \frac12$.

1. Give the size of the test that rejects when $X = 5$, and of the test that rejects when $X \ge 4$.
2. Give the power of both tests at $p = 0.8$.
3. Which sizes can a nonrandomized test of this form have?
:::

::: exercise exr:hyt-exponential-np {level=2}
Let $X_1, \ldots, X_5$ be independent exponential waiting times with the rate $\lambda$.

1. Use @thm:hyt-neyman-pearson to find the best test of size 0.05 of $\lambda = 1$ against $\lambda = 2$. Use the fact that $2 \lambda \sum_i X_i$ has the law $\chi^2_{10}$, and $\chi^2_{10, 0.95} = 3.940$.
2. Compute its power.
3. Explain why the same test is the UMP test of $\lambda \le 1$ against $\lambda > 1$.
:::

::: exercise exr:hyt-z-power {level=2}
For the one-sided z test of @prop:hyt-power-normal at the level 0.05:

1. Find the sample size that gives the power 0.8 at the effect $d = 0.3$, with $z_{0.2} = 0.842$.
2. Find the sample size for the two-sided test at the same power and effect, ignoring the small far tail.
3. Show that $\beta$ is a distribution function in $d$ for fixed $n$, and find its median.
:::

::: exercise exr:hyt-die {level=2}
A die is thrown 60 times, with the counts 5, 8, 9, 8, 10 and 20 for the faces 1 to 6. Test whether the die is fair with Pearson's test at the level 0.05, with $\chi^2_{5, 0.05} = 11.070$. Which face contributes most to $X^2$?
:::

::: exercise exr:hyt-two-by-two {level=2}
A 2 by 2 table has the counts $a$, $b$ in the first row and $c$, $d$ in the second, with $n = a + b + c + d$.

1. Show that
$$ X^2 = \frac{n\,(ad - bc)^2}{(a + b)(c + d)(a + c)(b + d)} . $$
2. Of 50 patients on a new treatment, 30 recover; of 50 on the old one, 15 recover. Test independence at the level 0.01, with $\chi^2_{1, 0.01} = 6.635$.
:::

::: exercise exr:hyt-sleep-paired {level=2}
Use the sleep differences of @ex:hyt-sleep-t.

1. Test $H_0 : \mu \le 1$ against $H_1 : \mu > 1$, where $\mu$ is the mean gain in hours, with $t_{9, 0.05} = 1.833$.
2. Forget the pairing and run Welch's test on the two columns, which have the means 0.75 and 2.33 and the variances 3.201 and 4.009. Compare the p-value with that of the paired test, and explain the difference.
:::

::: exercise exr:hyt-t-power-compute {level=2 compute=true}
Use the package `examples/P2/hypothesis`.

1. With `TPower`, find the smallest $n$ for which the two-sided t test of size 0.05 has the power 0.8 at $d = 0.5$. Compare with the z formula of @sec:hyt-logic for the two-sided test.
2. Check your $n$ with `TPowerSim` and 20,000 runs. How far apart are the two numbers, and how far apart should they be?
3. Repeat for $d = 0.2$ and $d = 0.8$, and plot $n$ against $d$ on a log scale.
:::

::: exercise exr:hyt-prove-np {level=3}
1. Let $\phi^*$ be a best test of size $\alpha \in (0, 1)$ of $f_0$ against $f_1$. Prove that its power is at least $\alpha$. Hint: compare it with the test $\phi \equiv \alpha$.
2. Prove that the power equals $\alpha$ only if $f_0 = f_1$ almost everywhere.
3. Prove the lemma for discrete laws directly, by writing $E_1 \phi^* - E_1 \phi$ as a sum over the points of the sample space.
:::

::: exercise exr:hyt-prove-p-uniform {level=3}
1. Let $T$ have a continuous distribution function, and let $p = P_0(T \ge t)$ be the p-value of a simple null. Prove the second part of @thm:hyt-p-uniform again, from @thm:quantile-transform.
2. Let $p_1, \ldots, p_k$ be independent p-values of true simple nulls with continuous statistics. Prove that $-2 \sum_i \log p_i$ has the law $\chi^2_{2k}$.
3. Use part 2 to combine the p-values 0.08, 0.11 and 0.06 of three independent studies into one test at the level 0.05, with $\chi^2_{6, 0.05} = 12.592$.
:::

::: exercise exr:hyt-t-lrt {level=3}
For two independent normal samples with the sizes $m$ and $n$, unknown means and a common unknown variance, prove that the likelihood ratio statistic for $H_0 : \mu_1 = \mu_2$ satisfies
$$ \Lambda^{2/(m+n)} = \Bigl(1 + \frac{T^2}{m + n - 2}\Bigr)^{-1} , $$
where $T$ is the statistic of the two-sample t test.
:::

::: exercise exr:hyt-prove-holm {level=3}
For sorted p-values $p_{(1)} \le \cdots \le p_{(m)}$, define the adjusted p-values
$$ \tilde p_{(j)} = \max_{i \le j} \min\bigl(1, (m - i + 1)\, p_{(i)}\bigr) . $$
1. Prove that Holm's procedure at the level $\alpha$ rejects $H_{(j)}$ exactly when $\tilde p_{(j)} \le \alpha$.
2. Compute the adjusted p-values of @ex:hyt-ten-p-values, and check the three rejections.
3. Prove @prop:hyt-holm again in this form: show that $\tilde p_{(j)} \le \alpha$ for some true null implies $\min_{i \in I_0} p_i \le \frac{\alpha}{m_0}$.
:::

::: exercise exr:hyt-uniform-ump {level=3}
Let $X_1, \ldots, X_n$ be a sample from the uniform law on $(0, \theta)$, and test $H_0 : \theta \le 1$ against $H_1 : \theta > 1$.

1. Show that the test that rejects when $\max_i X_i > (1 - \alpha)^{1/n}$ has the size $\alpha$, and find its power function.
2. Prove that it is a UMP test of the level $\alpha$, without @thm:hyt-karlin-rubin. Hint: for $\theta_1 > 1$, bound the power of any test of the level $\alpha$ on the two sets $\{\max_i x_i \le 1\}$ and $\{\max_i x_i > 1\}$.
3. Find the power at $\theta = 1.2$ for $n = 10$ and $\alpha = 0.05$.
:::

::: exercise exr:hyt-neyman-pearson-1933 {level=4 source=neyman1933}
Read the first sections of the paper of Neyman and Pearson of 1933. Find their two kinds of error and their way of choosing a critical region, and state their main result in the notation of @thm:hyt-neyman-pearson. How would a randomized test fit into their argument?
:::

::: exercise exr:hyt-pearson-1900 {level=4 source=pearson1900}
Pearson's paper of 1900 applies his criterion to data. Pick one of his examples and redo the computation of $X^2$. How did he count the degrees of freedom, and would @prop:hyt-pearson-df change his verdict? Compare his "value of P" with the p-value of @def:hyt-p-value.
:::

::: exercise exr:hyt-holm-1979 {level=4 source=holm1979}
Follow the proof of the level in Holm's paper of 1979, and compare it with the proof of @prop:hyt-holm. Then give each hypothesis a weight $w_i > 0$ with $\sum_i w_i = 1$, sort the hypotheses by $\frac{p_i}{w_i}$, replace the thresholds by $\alpha w_{(j)} / \sum_{i \ge j} w_{(i)}$ for the remaining hypotheses, and prove that the new procedure controls the family-wise error rate.
:::

## Talk about it

- A drug trial reports $p = 0.049$ for its main outcome, and another reports $p = 0.051$. A newspaper calls the first drug a success and the second a failure. What would you tell the reader?
- A lab tests a hypothesis, does not reject, collects twenty more values, tests again, and stops when it rejects. Why does this raise the chance of a false rejection above the level?
- Should a large study that rejects $\mu = 0$ with the estimate 0.03 be reported in the same way as a small study with the estimate 0.5 and the same p-value?
