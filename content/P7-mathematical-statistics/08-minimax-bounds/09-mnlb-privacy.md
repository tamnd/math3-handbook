---
title: Private answers
---

A survey asks whether a person takes a certain drug. Many persons do not want to give this answer to anybody.

In **randomized response** each person draws a random number in secret. With the chance $p > \frac12$ the person sends the true answer, and otherwise the opposite one. Stanley Warner proposed such a method in 1965 [@warner1965]. No single answer proves anything, but the share of "yes" still tells something about the proportion $\pi$ of true "yes". Its mean is $p \pi + (1 - p)(1 - \pi)$, so
$$ \hat\pi = \frac{\bar Z - (1 - p)}{2p - 1} $$ {#eq:mnlb-warner}
is unbiased, where $\bar Z$ is the share of "yes" among the $n$ answers. What does this protection cost?

## The definition

In this section $\varepsilon > 0$ is a level of privacy, not of noise. The person $i$ has the value $X_i$ and sends $Z_i$. The law of $Z_i$ depends on $X_i$ only: for the value $x$ it is the law $Q_i(\cdot \mid x)$, and $Q_i(A \mid x)$ is measurable in $x$ for each event $A$.

::: definition def:mnlb-privacy (Local differential privacy)
A family of laws $Q(\cdot \mid x)$ has **local differential privacy** at the level $\varepsilon$ if
$$ Q(A \mid x) \le e^\varepsilon \, Q(A \mid x') \quad \text{for all events } A \text{ and all values } x, x' . $$ {#eq:mnlb-privacy}
:::

Randomized response has this property if $\frac{p}{1 - p} \le e^\varepsilon$. We take $p = \frac{e^\varepsilon}{1 + e^\varepsilon}$. For $\varepsilon = 1$ this is $p = 0.7311$.

Each person here answers once, without a look at the answers of the others. The paper of Duchi, Jordan and Wainwright also treats methods in which a question may depend on earlier answers [@duchi2018].

## Private answers lose information

::: lemma lem:mnlb-privacy-contraction (Contraction) {lean="none: planned with InformationTheory.klDiv"}
Let $Q$ satisfy @eq:mnlb-privacy. Let $P_1$ and $P_2$ be two laws of $X$, and let $M_k(A) = \int Q(A \mid x) \, P_k(dx)$ for $k = 1, 2$ be the laws of the answer. Then
$$ D(M_1 \Vert M_2) + D(M_2 \Vert M_1) \le (e^\varepsilon - 1)^2 \, d_{TV}(P_1, P_2)^2 . $$ {#eq:mnlb-contraction}
:::

::: proof
Let $\kappa = (e^\varepsilon - 1) \, d_{TV}(P_1, P_2)$. Fix an event $A$, and let $a$ and $b$ be the infimum and the supremum of $Q(A \mid x)$ over $x$. Then $b \le e^\varepsilon a$, and $a \le M_k(A)$ for $k = 1, 2$. A function with values in $[a, b]$ has means under $P_1$ and $P_2$ that differ by at most $(b - a) \, d_{TV}(P_1, P_2)$. So
$$ \begin{aligned} \lvert M_1(A) - M_2(A) \rvert &\le (e^\varepsilon - 1) \, a \, d_{TV}(P_1, P_2) \\ &\le \kappa \min \big( M_1(A), M_2(A) \big) . \end{aligned} $$ {#eq:mnlb-event-bound}
Hence $M_1$ and $M_2$ have the same sets of mass $0$. Let $r$ be the density of $M_1$ with respect to $M_2$. Since @eq:mnlb-event-bound holds for all $A$, we have $\lvert r - 1 \rvert \le \kappa$ and $\lvert r - 1 \rvert \le \kappa r$ almost everywhere. For $r \ge 1$ this gives $\ln r \le r - 1 \le \kappa$, and for $r < 1$ it gives $\ln \frac1r \le \frac1r - 1 \le \kappa$. So $\lvert \ln r \rvert \le \kappa$, and
$$ D(M_1 \Vert M_2) + D(M_2 \Vert M_1) = \int (r - 1) \ln r \, dM_2 \le \kappa^2 . $$
:::

For $n$ persons with independent values the answers $Z_1, \ldots, Z_n$ are independent, and the relative entropies add. One of the two relative entropies of the samples is at most $\frac n2 \kappa^2$. By Pinsker's inequality the laws of all answers, which we write as $M_1^n$ and $M_2^n$, satisfy
$$ d_{TV}(M_1^n, M_2^n) \le \tfrac12 \sqrt n \, (e^\varepsilon - 1) \, d_{TV}(P_1, P_2) . $$ {#eq:mnlb-private-sample}

::: proposition prop:mnlb-private-mean (The price for a proportion) {lean="none: planned, after the contraction lemma"}
Let $X_1, \ldots, X_n$ be independent with $P(X_i = 1) = \pi = 1 - P(X_i = 0)$. Let each person send one answer with @eq:mnlb-privacy, as described above.

1. If $n (e^\varepsilon - 1)^2 \ge \frac{16}{9}$, then each estimator $T$ from the answers has
$$ \sup_{0 \le \pi \le 1} E_\pi (T - \pi)^2 \ge \frac{4}{27} \cdot \frac{1}{n (e^\varepsilon - 1)^2} . $$ {#eq:mnlb-private-lower}
2. Randomized response with $p = \frac{e^\varepsilon}{1 + e^\varepsilon}$ and the estimator @eq:mnlb-warner has the error
$$ \frac1n \Big( \pi (1 - \pi) + \frac{e^\varepsilon}{(e^\varepsilon - 1)^2} \Big) . $$ {#eq:mnlb-private-variance}
For $\varepsilon \le 1$ this is at most $\frac{3.46}{n (e^\varepsilon - 1)^2}$.
:::

::: proof
*Part 1.* Take $\pi = \frac12 \pm s$, two laws with $d_{TV} = 2s$. By @eq:mnlb-private-sample the laws of the answers have $d_{TV} \le v$ with $v = \sqrt n \, (e^\varepsilon - 1) s$. By @eq:mnlb-direct the larger risk is at least $s^2 (1 - v)$. For $v = \frac23$ this is the claim. The condition says that $s \le \frac12$.

*Part 2.* Let $\rho = p \pi + (1 - p)(1 - \pi)$. The variance of one answer is $\rho(1 - \rho) = p(1 - p) + (2p - 1)^2 \pi (1 - \pi)$. Divide by $n (2p - 1)^2$, and use $\frac{p (1 - p)}{(2p - 1)^2} = \frac{e^\varepsilon}{(e^\varepsilon - 1)^2}$. For the last claim we have $\frac14 (e^\varepsilon - 1)^2 + e^\varepsilon = \frac14 (e^\varepsilon + 1)^2$, and $\frac14 (e + 1)^2 < 3.46$.
:::

So for $\varepsilon \le 1$ and $n (e^\varepsilon - 1)^2 \ge \frac{16}{9}$ no method with one such answer from each person has a better order than $\frac{1}{n (e^\varepsilon - 1)^2}$, and Warner's method has this order (@fig:mnlb-privacy).

::: example ex:mnlb-private-survey (What is a private answer worth?)
Let $\pi = \frac12$. An open answer has the variance $\frac14$, and a private one $\frac14 \big( \frac{e^\varepsilon + 1}{e^\varepsilon - 1} \big)^2$. For $\varepsilon = 1$ the ratio is $4.683$. So $1000$ private answers are worth $214$ open ones, and one private answer is worth $0.21$ of an open one. For $\varepsilon = 0.1$ the ratio is $400.7$.
:::

::: figure fig:mnlb-privacy {fig=p7-mnlb-privacy width=0.8}
The price of privacy for the proportion $\frac12$, on a logarithmic axis. The solid curve is $n$ times the variance of the estimator from randomized response. The dotted line is the value $\frac14$ for open answers. The dashed curve is $\frac{4}{27 (e^\varepsilon - 1)^2}$. This is $n$ times the lower bound of @prop:mnlb-private-mean for the largest error over all proportions.
:::

::: check chk:mnlb-privacy
1. Which $\varepsilon$ belongs to the chance $p = 0.75$ of a true answer?
2. What does @eq:mnlb-privacy say for $\varepsilon = 0$?
3. With $\varepsilon = 1$ the share of "yes" among the private answers is $0.4$. What is $\hat\pi$?
:::
