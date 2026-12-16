---
title: "Reading p-values"
---

A study reports a [[statistically-significant|significant]] result with the p-value 0.03. What is the chance that its null hypothesis is true? The tempting answer, 0.03 or at most 0.05, is wrong. This section shows why, with the counting of S21.

## The p-value is not the chance that the null hypothesis is true

The [[p-value-school|p-value]] is a chance computed under the assumption that $H_0$ is true (@def:tst-pvalue). The chance that $H_0$ is true, given our result, is a different conditional chance, and S21 showed that $P(A \mid B)$ and $P(B \mid A)$ can be far apart. A positive result of a medical test can be most likely a [[false-positive|false positive]] when the illness is rare (@ex:bay-table). The same happens with tests of significance.

::: example ex:mis-thousand (A thousand tests)
The numbers of this example are invented. A field of science tests 1000 null hypotheses in one year. In 100 of them there is a real effect, and in the other 900, $H_0$ is true. Each test uses the level $\alpha = 0.05$. The [[power-of-a-test|power]] of each test against its real effect is 0.8. Then 80 of the 100 real effects give a significant result. About 5% of the 900 true null hypotheses also give a significant result, that is 45 tests. So there are $80 + 45 = 125$ significant results, and 45 of them come from a true $H_0$ (@fig:mis-pvalue). That is $\frac{45}{125} = 36\%$, not 5%.
:::

::: figure fig:mis-pvalue {fig=s22-mis-pvalue width=1}
The 1000 invented tests of @ex:mis-thousand, one square for each test. Of the 125 significant results, 80 come from real effects and 45 from true null hypotheses.
:::

The share of real effects among all hypotheses plays the part of the [[base-rate|base rate]] of S21.

::: proposition prop:mis-false-share (Significant results from true null hypotheses)
Among many tested hypotheses, let a fraction $f$ with $0 < f < 1$ have a real effect, so that $H_0$ is false. Let each test use the level $\alpha$ and have the power $w$ against the real effects. Then the fraction of the significant results that come from a true $H_0$ is
$$ \frac{(1 - f)\,\alpha}{(1 - f)\,\alpha + f\,w} . $$
:::

::: proof
Let there be $N$ hypotheses. On average, $(1 - f)N\alpha$ of the $(1 - f)N$ true null hypotheses and $fNw$ of the $fN$ real effects give a significant result. The fraction of the significant results that come from a true $H_0$ is $\frac{(1 - f)N\alpha}{(1 - f)N\alpha + fNw}$. Cancel $N$.
:::

With $f = 0.1$, $\alpha = 0.05$ and $w = 0.8$ the formula gives $\frac{0.045}{0.045 + 0.08} = 0.36$, as in the example. @fig:mis-prior shows the fraction for $f$ from 0.01 to 0.5. When real effects are rare, most significant results come from true null hypotheses. Small studies, with a small power, make it worse. With $w = 0.2$ and $f = 0.1$ the fraction is $\frac{0.045}{0.045 + 0.02} \approx 0.69$.

::: figure fig:mis-prior {fig=s22-mis-prior width=0.8}
The fraction of significant results that come from true null hypotheses, by @prop:mis-false-share, against the fraction $f$ of hypotheses with a real effect, for $\alpha = 0.05$ and the power 0.8 or 0.2.
:::

In 2005 John Ioannidis used this calculation, with more factors such as the bias of a study, in a paper with the title "Why most published research findings are false" [@ioannidis2005].

## Many tests and the correction of Bonferroni

Chapter 10 showed a second danger. With $k$ independent tests at the level $\alpha$, all with a true $H_0$, the chance of at least one significant result is $1 - (1 - \alpha)^k$ (@prop:tst-many). For 20 tests at the level 0.05 it is about 0.64. A study that tests 20 foods for a link with an illness, and reports only the one significant food, has found little.

The simplest correction uses a smaller level for each test.

::: definition def:mis-bonferroni (Bonferroni correction)
To run $k$ tests with an overall level $\alpha$, the **Bonferroni correction** uses the level $\frac{\alpha}{k}$ for each test. A result is called significant only if its p-value is smaller than $\frac{\alpha}{k}$.
:::

The correction works even when the tests are not independent. It rests on the bound for the probability of a union.

::: proposition prop:mis-union (The union bound)
For any events $A_1, \ldots, A_k$,
$$ P(A_1 \cup \cdots \cup A_k) \leq P(A_1) + \cdots + P(A_k) . $$
:::

::: proof
We use induction on $k$. For $k = 1$ both sides are equal. Suppose that the claim holds for $k - 1$ events, and let $B = A_1 \cup \cdots \cup A_{k-1}$. By @prop:eql-at-most for two events,
$$ P(B \cup A_k) \leq P(B) + P(A_k) \leq P(A_1) + \cdots + P(A_{k-1}) + P(A_k) , $$
where the second step uses the claim for $k - 1$ events. So the claim holds for $k$ events.
:::

::: proposition prop:mis-bonferroni (The Bonferroni correction keeps the level)
Run $k$ tests, each with the chance at most $\frac{\alpha}{k}$ of a significant result when its $H_0$ is true. If all $k$ null hypotheses are true, the chance of at least one significant result is at most $\alpha$.
:::

::: proof
Let $A_i$ be the event that test $i$ gives a significant result. Then $P(A_i) \leq \frac{\alpha}{k}$ for each $i$. "At least one significant result" is the union of the $A_i$. By @prop:mis-union its chance is at most $k \cdot \frac{\alpha}{k} = \alpha$.
:::

The proof does not use independence. The price is a loss of power: each test needs stronger evidence. With 20 tests and $\alpha = 0.05$, each test uses the level 0.0025. The name comes from Carlo Emilio Bonferroni, who proved inequalities for the probability of a union of events in 1936 [@bonferroni1936].

::: pitfall pit:mis-hidden-tests (Tests that nobody reports)
The correction needs the true number of tests. A team that tries 20 ways to measure a result and reports only the one that worked has run 20 tests, even if its paper shows one. A journal that prints only significant results hides the studies that found nothing in the same way.
:::

In 2016 the American Statistical Association published a statement on p-values [@wasserstein2016]. It says that a p-value measures neither the probability that the hypothesis is true, which this section explains, nor the size of an effect (@sec:tst-important).

::: check chk:mis-pvalue
1. In @ex:mis-thousand, change the number of real effects to 500 out of 1000. Find the fraction of significant results that come from a true $H_0$.
2. A study runs 50 tests with the Bonferroni correction and the overall level 0.05. Which level does each test use?
3. A newspaper writes: "The p-value was 0.01, so there is a 99% chance that the drug works." Explain the mistake.
:::
