---
title: Exercises
---

::: exercise exr:cint-t-data {level=1}
Give the 95 percent $t$ interval for the mean life of brand B from Ana's ten batteries in @ex:cint-batteries. Compare it with the $t$ interval for brand A. If two such intervals overlap, does it follow that the means may be equal?
:::

::: exercise exr:cint-variance {level=1}
Give the 90 percent interval for $\sigma^2$ and for $\sigma$ from the eight batteries of brand A ($s_1^2 = 3.945$), with $\chi^2_{7, 0.05} = 14.067$ and $\chi^2_{7, 0.95} = 2.167$.
:::

::: exercise exr:cint-wilson-eight {level=1}
A survey finds that 8 of 20 students walk to school. Give the 95 percent Wald and Wilson intervals for the proportion, and compare their centres.
:::

::: exercise exr:cint-sleep-99 {level=2}
For the sleep differences, give the 99 percent paired interval for the mean gain, with $t_{9, 0.005} = 3.250$, and the 99 percent lower confidence bound, with $t_{9, 0.01} = 2.821$. Does the conclusion that the second drug adds sleep survive at this level?
:::

::: exercise exr:cint-pooled {level=2}
Two methods of teaching are tried on independent groups of students. Group 1 has $m = 12$ students, with the mean gain 5.2 points and $s_1 = 0.8$. Group 2 has $n = 15$, with the mean gain 4.6 and $s_2 = 0.9$. Assume normal laws with a common variance.

1. Give the pooled 95 percent interval for $\mu_1 - \mu_2$.
2. Give Welch's interval, and compare.
:::

::: exercise exr:cint-welch-df {level=2}
Show that Welch's $\nu$ of @prop:cint-welch satisfies $\min(m, n) - 1 \le \nu \le m + n - 2$. When is $\nu = m + n - 2$?
:::

::: exercise exr:cint-plan {level=2}
1. A poll is to give a 95 percent interval for a proportion with the half width 2 points. How many people does it need? How many for 99 percent?
2. A factory wants the mean mass of its bags within 2 g at 95 percent, and past data give $\sigma \approx 15$ g. How many bags must it weigh?
:::

::: exercise exr:cint-zero {level=2}
A new process makes 10 parts and none fails. Give the 95 percent Wald, Wilson and Clopper-Pearson intervals for the failure rate $p$. Which of them would you report?
:::

::: exercise exr:cint-exponential-mean {level=2}
For Lan's five waiting times with the sum 6.5 minutes (@ex:cint-exponential-rate), give the 95 percent interval for the mean waiting time $\frac1\lambda$, and the 95 percent lower confidence bound for it, with $\chi^2_{10, 0.05} = 18.307$.
:::

::: exercise exr:cint-coverage-curves {level=2 compute=true}
Use the package `examples/P2/interval`.

1. Compute the exact coverage of the Wald, Wilson and Clopper-Pearson 95 percent intervals with `Coverage` for $n = 30$ at $p = 0.01, 0.02, \ldots, 0.99$, and plot the three curves.
2. Repeat for $n = 100$ and $n = 1000$. Does the Wald curve approach 0.95 everywhere?
3. Add the interval of Agresti and Coull as a new `Method`, and compare its curve with Wilson's.
:::

::: exercise exr:cint-one-sided-exact {level=3}
Let $X$ be binomial with the parameters $n$ and $p$. For $x < n$ let $p_U^1(x)$ solve $P_p(X \le x) = \alpha$, and let $p_U^1(n) = 1$.

1. Prove that $P_p(p \le p_U^1(X)) \ge 1 - \alpha$ for every $p$.
2. Show that $p_U^1(0) = 1 - \alpha^{1/n}$, and that $p_U^1(0) \approx \frac3n$ for $\alpha = 0.05$ and large $n$. This is the rule of three.
:::

::: exercise exr:cint-arcsine {level=3}
1. Let $\hat p$ be the proportion of successes in $n$ trials. Prove that $\sqrt n\,(\arcsin\sqrt{\hat p} - \arcsin\sqrt p) \to \mathcal N(0, \frac14)$ in law for $0 < p < 1$.
2. Give the arcsine interval for 8 of 20, and compare it with the intervals of @exr:cint-wilson-eight.
:::

::: exercise exr:cint-wald-low {level=3}
Prove that for every $n$ there is a $p \in (0, 1)$ at which the coverage of the 95 percent Wald interval for a proportion is below 0.95. Hint: consider the event $X = 0$.
:::

::: exercise exr:cint-predict-exponential {level=3}
Let $X_1, \ldots, X_{n+1}$ be i.i.d. exponential with the rate $\lambda$.

1. Prove that $\frac{X_{n+1}}{\bar X_n}$ has the law $F(2, 2n)$, so it is a pivot.
2. Derive a prediction interval for $X_{n+1}$ with the level $1 - \alpha$.
3. Compute it for Lan's five times, $\bar x = 1.3$, with $F_{2,10,0.025} = 5.456$ and $F_{2,10,0.975} = 0.0254$.
:::

::: exercise exr:cint-neyman {level=4 source=neyman1937}
Read the part of Neyman's paper of 1937 that defines confidence intervals. State his definition in the notation of @def:cint-confidence-set, and explain how his reading of the confidence coefficient matches @pit:cint-probability-of-mu.
:::

::: exercise exr:cint-brown {level=4 source=brown2001}
Brown, Cai and DasGupta call the coverage of the Wald interval for a proportion erratic and persistent. Use @alg:cint-coverage to compute it at $p = 0.2$ for each $n$ from 10 to 100. Find the values of $n$ with the lowest coverage, and explain why the curve oscillates.
:::

::: exercise exr:cint-wilson-1927 {level=4 source=wilson1927}
Wilson's note of 1927 solves an inequality in $p$ in place of putting $\hat p$ into the standard error. Follow his argument, derive @prop:cint-wilson-solves in his notation, and explain how the centre of his interval relates to the law of succession named in his title.
:::

## Talk about it

- A newspaper writes: "the poll has a margin of error of 3 points, so the true support is between 47 and 53 percent." What is right and what is missing in this sentence?
- The Clopper-Pearson interval never covers less than 95 percent, and the Wilson interval sometimes does. Which would you use for a medical device, and which for a survey of opinions?
- A study reports 20 intervals at the level 95 percent, and one of them excludes zero. How would you read it?
