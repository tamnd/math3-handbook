---
title: The bootstrap for prediction
---

The bootstrap of P2 Chapter 9 draws new data sets from the data themselves. This section uses it to estimate a prediction error, shows why the plain estimate is too small, and counts the rows that a bootstrap sample leaves out.

## The plain bootstrap estimate

A bootstrap sample draws $n$ rows from the $n$ rows of the data at random with replacement (@def:boot-bootstrap-law). Draw $B$ samples, and let $\hat f^{*b}$ be the fit to the sample $b$. The plain bootstrap estimate of the prediction error measures each fit on the original rows:
$$ \widehat{\operatorname{Err}}_{\text{boot}} = \frac{1}{B} \sum_{b=1}^B \frac{1}{n} \sum_{i=1}^n L\big(y_i, \hat f^{*b}(x_i)\big) . $$
This estimate is too small. The original rows play the part of the test set, but each bootstrap sample contains many of them, and the fit $\hat f^{*b}$ has seen those rows. How many?

::: proposition prop:msel-bootstrap-distinct (Rows in a bootstrap sample)
In a bootstrap sample of size $n$, a given row appears with the probability $1 - (1 - 1/n)^n$. This is also the expected fraction of distinct rows in the sample, and it tends to $1 - 1/e \approx 0.632$ as $n \to \infty$.
:::

::: proof
Each of the $n$ draws misses the row $i$ with the probability $1 - 1/n$, independently of the others. So all draws miss it with the probability $(1 - 1/n)^n$. The number of distinct rows is the sum of the $n$ indicators of the events that row $i$ appears, and its mean is $n(1 - (1 - 1/n)^n)$. Finally $n \log(1 - 1/n) \to -1$, since $\log(1 - h)/h \to -1$ as $h \to 0$, so $(1 - 1/n)^n \to e^{-1}$.
:::

::: figure fig:msel-bootstrap {fig=c5-msel-bootstrap width=0.85}
The probability $1 - (1 - 1/n)^n$ that a given row appears in a bootstrap sample of size $n$, against $n$ from 1 to 1000 on a logarithmic scale. It falls from 1 at $n = 1$ toward the dotted limit $1 - 1/e = 0.632$.
:::

The probability is 1 for $n = 1$, 0.75 for $n = 2$, 0.672 for $n = 5$, 0.651 for $n = 10$, 0.634 for $n = 100$ and 0.632 for $n = 1000$ (@fig:msel-bootstrap). The test `TestBootstrap` draws 1000 samples of size 1000 with the seed 1 and finds the mean fraction of distinct rows within 0.01 of 0.632. So about 63 percent of the rows in the plain estimate are rows the fit has seen.

## Leaving the seen rows out

The leave-one-out bootstrap measures each row only on the samples that miss it. Let $C_i$ be the set of samples $b$ that do not contain row $i$. Then
$$ \widehat{\operatorname{Err}}^{(1)} = \frac{1}{n} \sum_{i=1}^n \frac{1}{\lvert C_i \rvert} \sum_{b \in C_i} L\big(y_i, \hat f^{*b}(x_i)\big) . $$
Each row is now a true test row for its fits. But each fit used only about $0.632n$ distinct rows, so it is worse than a fit to all $n$ rows, and $\widehat{\operatorname{Err}}^{(1)}$ is too large. Efron's .632 estimator mixes the two biases [@efron1983]:
$$ \widehat{\operatorname{Err}}^{(.632)} = 0.368\, \overline{\operatorname{err}} + 0.632\, \widehat{\operatorname{Err}}^{(1)} . $$
The training error pulls down and the leave-one-out bootstrap pulls up.

## Least squares on the wines

We fit least squares with the eleven measurements to the 1199 standardized training wines. We draw $B = 200$ bootstrap samples from SplitMix64 with the seed 9: each draw takes the row $\lfloor n u \rfloor$, counted from 0, for a uniform number $u$. The bootstrap estimates and two cross-validated errors are:

| estimate | value |
| --- | --- |
| training error $\overline{\operatorname{err}}$ | 0.412 |
| plain bootstrap | 0.417 |
| leave-one-out bootstrap | 0.427 |
| .632 estimator | 0.422 |
| 10-fold cross-validation, seed 6 | 0.423 |
| leave-one-out cross-validation | 0.422 |

The error on the 400 test wines is 0.436. The plain bootstrap moves from the training error only a little. The .632 estimator agrees with both kinds of cross-validation. All of them are below 0.436. One test set of 400 wines is itself a noisy estimate, as the optimism on it in @sec:msel-optimism showed.

With twelve parameters and 1199 rows, least squares overfits little, so every honest estimate is close to the training error. For flexible fits the plain bootstrap can be far too small, as the second question of the check below shows.

::: check chk:msel-bootstrap
1. A bootstrap sample of the 50 training cars is drawn. About how many distinct cars does it contain?
2. Why is $\widehat{\operatorname{Err}}^{(1)}$ for 1-nearest neighbour regression not 0, while the plain bootstrap estimate of 1-nearest neighbours is small?
3. Is the .632 estimator of a fit with $\hat y = y$ honest? Compute it in terms of $\widehat{\operatorname{Err}}^{(1)}$.
:::
