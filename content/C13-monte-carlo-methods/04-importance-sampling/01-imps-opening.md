---
title: Five standard deviations
---

A rare event is hard to estimate because almost no sample hits it. Importance sampling draws the samples from another law, under which the event is common, and it corrects each sample by a weight. This section shows the gain on one tail of the normal law.

## A tail that crude Monte Carlo cannot see

Let $Z$ be a standard normal variable, with the density $\varphi(x) = (2\pi)^{-1/2} e^{-x^2/2}$. In this formula, and in every normal density of this chapter, $\pi$ is the number $3.14159\ldots$; everywhere else $\pi$ is the target law. We want

$$ p = \mathbb{P}(Z > 5) = 2.86651572 \cdot 10^{-7} . $$

The program in examples/C13/impsamp computes $p$ from the complementary error function. @sec:mcin-cost found the price of the crude estimator, the fraction of hits among $n$ draws of $Z$. Its relative error is $\sqrt{(1 - p)/(np)}$ by @eq:mcin-relative-error, so a relative error of $0.1$ needs $3.49 \cdot 10^8$ draws. With $n = 10^6$ draws, the chance of no hit at all is $(1 - p)^{10^6} = 0.75$. The program drew $10^6$ values with the seed $(2026, 4)$ of the PCG generator of Go, and none of them was above 5. The estimate is 0 and its sample variance is 0, so the run reports 0 with an error bar of width 0 (@pit:mcin-zero-hits).

## Draw where the event is

Draw $X$ from the normal law $\mathcal{N}(5, 1)$ instead, with the density $\varphi(x - 5)$. Now half the draws land above 5. These draws come from the wrong law, so we correct each of them by the ratio of the two densities,

$$ w(x) = \frac{\varphi(x)}{\varphi(x - 5)} = e^{-5x + 25/2} . $$

For each bounded function $g$ the weight undoes the change of law:

$$ \mathbb{E}[g(X) w(X)] = \int g(x) \frac{\varphi(x)}{\varphi(x - 5)} \varphi(x - 5) \, dx = \mathbb{E}[g(Z)] . $$

With $g = \mathbf{1}_{(5, \infty)}$, the mean of the $n$ terms $w(X_i) \mathbf{1}\{X_i > 5\}$ is an unbiased estimate of $p$. The program ran it with the seed $(2026, 4)$. The standard error is $s_n/\sqrt{n}$, with $s_n$ the sample standard deviation of the terms.

| $n$ | estimate | standard error | standard error over estimate | error over standard error |
| --- | --- | --- | --- | --- |
| $10^2$ | $2.893489 \cdot 10^{-7}$ | $6.542 \cdot 10^{-8}$ | $0.226$ | $0.04$ |
| $10^4$ | $3.000162 \cdot 10^{-7}$ | $7.014 \cdot 10^{-9}$ | $0.0234$ | $1.91$ |
| $10^6$ | $2.879810 \cdot 10^{-7}$ | $6.853 \cdot 10^{-10}$ | $0.00238$ | $1.94$ |

A hundred draws already give the right order of magnitude, and $10^4$ draws give two digits. At $n = 10^4$ the error is $4.7\%$, about twice the standard error. An error of this size or more happens in about $6\%$ of runs. The interval of @thm:mcin-clt-interval with $z = 1.96$ covers $p$ in all three runs, narrowly at $n = 10^4$ and $n = 10^6$.

We can compute the variance exactly. One term has the second moment $\mathbb{E}[w(X)^2 \mathbf{1}\{X > 5\}] = e^{25} \, \mathbb{P}(Z > 10) = 5.486667 \cdot 10^{-13}$, by @exr:imps-shift-variance. So the variance of one term divided by $p^2$ is $5.486667 \cdot 10^{-13}/p^2 - 1 = 5.6773$. For the crude estimator the same ratio is $(1 - p)/p = 3.4886 \cdot 10^6$. A relative error of $0.1$ needs $5.6773/0.01 = 568$ shifted draws, against $3.49 \cdot 10^8$ crude draws. The saving is a factor of $6 \cdot 10^5$.

::: figure fig:imps-opening {fig=c13-imps-opening width=0.85}
The standard normal density $\varphi$ and the shifted density $\varphi(x - 5)$, on a log scale for the density. The tail $x > 5$ is shaded. The tail holds the mass $2.9 \cdot 10^{-7}$ under $\varphi$ and the mass $0.5$ under the shifted density. The weight $w = \varphi(x)/\varphi(x - 5)$ is the vertical gap between the two curves on the log scale.
:::

@fig:imps-opening shows why the shift works. Under $\varphi$, the mass beyond 5 is tiny but it sits near 5, since the density falls like $e^{-x^2/2}$. The shifted law puts its mass near 5 as well, so each of its draws in the tail carries a weight of about the right size.

## The questions of this chapter

The example raises four questions, and the chapter answers them in turn.

1. Which proposal law is best? @sec:imps-estimator finds the law with the least variance, and @sec:imps-tilting and @sec:imps-siegmund build proposals for rare events of sums and of random walks.
2. What if the target density is known only up to a constant? @sec:imps-self-normalized divides by the sum of the weights.
3. How many samples does a proposal need, and how can a run show that the proposal is bad? @sec:imps-sample-size and @sec:imps-ess answer with the relative entropy and the effective sample size.
4. How can we guard against a bad proposal? @sec:imps-mixtures mixes the proposal with the target or with other proposals.

::: check chk:imps-opening

1. With the shifted proposal, how many draws give a relative standard error of $0.01$ for $p$?
2. Where does the weight $w(x) = e^{-5x + 25/2}$ exceed 1? Do such points add to the estimate of $p$?
3. Why would the proposal $\mathcal{N}(10, 1)$ do worse than $\mathcal{N}(5, 1)$? Give a reason in words.
:::
