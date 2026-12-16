---
title: Exercises
---

::: exercise exr:tst-state {level=1}
Write $H_0$ and $H_a$ for each question. Say whether the test is one-sided or two-sided. (a) Does a die show a six more often than one time in six? (b) Is the mean height of the pupils of a school different from 165 cm? (c) Do fewer than half of the voters of a town support a new road?
:::

::: exercise exr:tst-read-p {level=1}
A test of $H_0\colon p = 0.5$ gives the p-value 0.08. Which of these statements are true? (a) If $p = 0.5$, a result at least as extreme as ours comes up about 8 times in 100. (b) There is an 8% chance that $p = 0.5$. (c) The result is significant at the level 0.05. (d) The result is significant at the level 0.10.
:::

::: exercise exr:tst-z-compute {level=1}
A random sample of 900 adults finds that 315 of them read a newspaper every day. Compute the $z$ statistic for $H_0\colon p = 0.4$.
:::

::: exercise exr:tst-sides-p {level=1}
A test gives $z = 1.5$. Find the one-sided p-value for $H_a\colon p > p_0$ and the two-sided p-value. Is either significant at 5%?
:::

::: exercise exr:tst-level-decide {level=1}
Four studies give the p-values 0.003, 0.04, 0.06 and 0.3. Which are significant at the level 0.05? Which at the level 0.01?
:::

::: exercise exr:tst-errors-name {level=1}
A smoke alarm tests $H_0$: "there is no fire". Describe a Type I error and a Type II error of the alarm. Which one is worse?
:::

::: exercise exr:tst-tea-six {level=2}
A taster gets 6 cups, 3 with the milk first, in a random order, and must pick the 3 milk-first cups. Find the chance under $H_0$ of each number $k = 0, 1, 2, 3$ of cups found. Can this design ever give a result that is significant at the level 0.05?
:::

::: exercise exr:tst-dice {level=2}
A die is rolled 600 times and shows a six 120 times. Test $H_0\colon p = \frac16$ against $H_a\colon p > \frac16$. Find $z$ and the p-value.
:::

::: exercise exr:tst-mean-test {level=2}
A random sample of 100 batteries has the mean life $\bar{x} = 52.1$ hours with $s = 8$ hours. The maker claims $\mu = 50$. Test the claim with a two-sided test, and give the p-value.
:::

::: exercise exr:tst-interval-test {level=2}
A 95% confidence interval for a mean, from a large sample, is from 3.2 to 4.8. For which of the values 3.0, 3.5, 4.0 and 5.0 does a two-sided test at 5% reject $H_0\colon \mu = \mu_0$? Use @thm:tst-duality.
:::

::: exercise exr:tst-restate {level=2}
Write the one-sentence reading of the p-value from Section 2 in your own words. Then explain what is wrong with each statement. (a) "The p-value is the chance that the result is due to chance." (b) "A p-value of 0.2 proves that $H_0$ is true."
:::

::: exercise exr:tst-power-200 {level=2}
For the coin test of @ex:tst-power-coin with $n = 200$ tosses, find the cut for $\hat{p}$ and the power at $p = 0.6$. Compare with @fig:tst-power-n.
:::

::: exercise exr:tst-many-10 {level=2}
A company tests 10 new adverts against the old one, each at the level 0.05, and the tests are independent. If no new advert is better, what is the chance that at least one test is significant? What level for each test makes this chance about 0.05?
:::

::: exercise exr:tst-big-n {level=2}
Two coins both give $\hat{p} = 0.51$, the first in 100 tosses and the second in 10 000 tosses. Compute $z$ and the two-sided p-value for $H_0\colon p = 0.5$ for each. Explain the difference.
:::

::: exercise exr:tst-t-small {level=2}
Five bottles have the volumes 498, 502, 497, 495 and 498 ml. Test $H_0\colon \mu = 500$ with a two-sided $t$ test at 5%. Use $t^{*} = 2.776$ for 4 degrees of freedom.
:::

::: exercise exr:tst-duality-level {level=3}
Let $0 < C < 1$, and let $z^{*} > 0$ satisfy $\Phi(z^{*}) = \frac{1 + C}{2}$. Prove that the two-sided test at the level $1 - C$ is significant exactly when $\mu_0$ is outside the interval $\bar{x} \pm z^{*}\operatorname{SE}$.
:::

::: exercise exr:tst-half {level=3}
Prove that if $z > 0$, the one-sided p-value for $H_a\colon p > p_0$ is half the two-sided p-value. What is the one-sided p-value when $z < 0$?
:::

::: exercise exr:tst-tea-general {level=3}
A taster gets $2m$ cups, $m$ with the milk first, and must pick the $m$ milk-first cups. Prove that the chance under $H_0$ to find all of them is $\frac{1}{\binom{2m}{m}}$. Find the smallest $m$ for which this chance is below 0.01.
:::

::: exercise exr:tst-bonferroni {level=3}
Run $k$ tests, not necessarily independent, each with the chance $\alpha$ of a Type I error, and let every null hypothesis be true. Prove that the chance of at least one significant result is at most $k\alpha$. Use $P(A \text{ or } B) \le P(A) + P(B)$.
:::

::: exercise exr:tst-power-grow {level=3}
In the coin test of Section 5 with $n$ tosses, show that the power at $p = 0.6$ is $1 - \Phi(w)$ with
$$ w = \frac{0.5 + 1.645\sqrt{0.25/n} - 0.6}{\sqrt{0.24/n}} = \frac{0.8225}{\sqrt{0.24}} - \frac{0.1\sqrt{n}}{\sqrt{0.24}} . $$
Deduce that the power grows with $n$ and comes as close to 1 as we like.
:::

::: exercise exr:tst-arbuthnot-ex {level=4 source=arbuthnot1710}
Arbuthnot's argument assumes that the 82 years are independent and that each year has the chance $\frac12$ of more boys. Suppose instead that in each year the number of boys among $N$ births is binomial with $p = \frac12$. For $N = 10\,000$ births a year, compute the chance that boys are more than girls in a year. Then discuss which part of $H_0$ the data of Arbuthnot reject.
:::

::: exercise exr:tst-fisher-tea {level=4 source=fisher1935}
Fisher's design gives the taster 8 cups and tells the taster that 4 are of each kind. Another design tosses a coin for each of 8 cups to choose the kind, and the taster names the kind of each cup. Under $H_0$, find the chance that the taster names all 8 cups right in the second design. Which design is more sensitive, and what are the drawbacks of each?
:::

::: exercise exr:tst-neyman {level=4 source=neyman1933}
For the coin test with $n = 100$ and $H_a\colon p > 0.5$, compare two rules at the level 0.05: the one-sided rule "reject when $z > 1.645$" and the two-sided rule "reject when $|z| > 1.96$". Compute the power of each rule at $p = 0.6$. Explain why Neyman and Pearson preferred the first rule for this alternative.
:::

## Talk about it

1. Explain to a friend who has not read this chapter what a p-value of 0.01 means. Use the tea test, and do not say "the chance that $H_0$ is true".
2. Some scientists want to stop using the words "statistically significant" and the line at 0.05. Give one reason for the line and one reason against it.
3. Project. Find a news report of a study that calls a result "significant". Find the sample size, the size of the effect and, if possible, the p-value or a confidence interval. Decide whether the effect is important, and whether the study could have run many tests.
