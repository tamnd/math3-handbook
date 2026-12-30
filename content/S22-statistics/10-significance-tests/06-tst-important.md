---
title: "Significant is not the same as important"
---

The word "significant" in everyday speech means "large" or "worth attention". In statistics it means only "hard to explain by chance". This section shows three ways in which the two meanings come apart.

## Large samples find small effects

::: example ex:tst-million (A million tosses)
A coin is tossed $n = 1\,000\,000$ times and gives 501 000 heads. So $\hat{p} = 0.501$. Under $H_0\colon p = 0.5$ the standard error is $\sqrt{0.25/1\,000\,000} = 0.0005$, and
$$ z = \frac{0.501 - 0.5}{0.0005} = 2 . $$
The two-sided p-value is $2\bigl(1 - \Phi(2)\bigr) \approx 0.046$, significant at 5%. But the 95% interval for $p$ is $0.501 \pm 1.96 \cdot 0.0005$, from 0.50002 to 0.50198. The coin is unfair by at most 0.2 percentage points, which matters to nobody who tosses a coin.
:::

The $z$ statistic is the difference divided by the standard error, and the standard error shrinks like $\frac{1}{\sqrt{n}}$ by @prop:sdi-square-root. So for a fixed difference $\hat{p} - p_0 \neq 0$, the value $|z|$ grows like $\sqrt{n}$. With enough data, every difference becomes significant, however small. A p-value measures the strength of the evidence, not the size of the effect.

So report the size of the effect with a confidence interval, as in Chapter 9, and not only the p-value. Then a reader can decide whether the effect matters.

::: pitfall
The reverse also happens. A small study can find a large effect that is not significant, because the standard error is large. "Not significant" in a small study does not mean "no effect". It can mean that the study had low power, as in Section 5.
:::

## Many tests

Suppose that a researcher tests 20 foods for a link with headaches, and none of them has any link. Each test has the level 0.05. How likely is it that at least one test is significant?

::: proposition prop:tst-many (Many tests)
Run $k$ independent tests, each with the chance $\alpha$ of a Type I error, and suppose that every null hypothesis is true. Then the chance that at least one test gives a significant result is $1 - (1 - \alpha)^k$.
:::

::: proof
Each test is not significant with the chance $1 - \alpha$. For tests at the level $\alpha$ this holds approximately, by @prop:tst-type-one. The tests are independent, so the chance that all $k$ are not significant is the product $(1 - \alpha)^k$. The event "at least one is significant" is the complement of "none is significant", so its chance is $1 - (1 - \alpha)^k$.
:::

For 20 tests at the level 0.05 the chance is $1 - 0.95^{20} \approx 0.64$. So a "significant" food is more likely than not, even when no food has any effect. @fig:tst-many shows the chance for 1 to 30 tests.

::: figure fig:tst-many {fig=s22-tst-many width=1}
The chance of at least one significant result among $k$ independent tests at the level 0.05, when every null hypothesis is true. It is 0.05 for one test, 0.23 for 5 tests and 0.64 for 20 tests.
:::

::: pitfall
A study that reports one significant result out of many tests, without saying how many tests it ran, can mislead. Ask how many comparisons were made. A result found this way needs a new study, with new data, to test it again.
:::

## What a test cannot see

A test measures only chance error. It assumes that the data are a random sample, or that the groups were formed at random. If the sample has [[selection-bias|selection bias]] or [[nonresponse-bias|nonresponse bias]], a small p-value does not repair it. If the data come from an [[observational-study|observational study]], a significant difference can come from a [[confounding-variable|confounding variable]], not from the cause that we have in mind. A test says that chance would rarely give such a result. It does not say why the result came.

::: check chk:tst-important
1. A study of 50 000 pupils finds that pupils who eat breakfast score 0.3 points higher on a test of 100 points, with $p = 0.001$. Is the effect significant? Is it important?
2. Ten independent tests are run at the level 0.05, and all ten null hypotheses are true. What is the chance of at least one significant result?
3. Why is a confidence interval often more useful than a p-value?
:::
