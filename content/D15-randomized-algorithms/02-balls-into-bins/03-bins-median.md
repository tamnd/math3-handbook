---
title: The median trick
---

Many randomized algorithms give an estimate that is good with a fixed probability, such as $\frac{3}{4}$. Suppose we need the error probability to be $10^{-6}$. We run the algorithm many times with independent coins and combine the answers. The mean of the answers is a poor way to combine them, since one wild answer can move the mean far. The median is a good way. It is bad only if many answers are bad, and a Chernoff bound makes that unlikely.

Let $\theta$ be the number to estimate, let $\varepsilon > 0$, and call an estimate $Z$ good if $|Z - \theta| \le \varepsilon$. For an odd number $2k + 1$ of real numbers, the median is the $(k + 1)$-th smallest of them, counted with repetition. The **median trick** replaces one estimate by the median of $2k + 1$ independent copies.

::: proposition prop:bins-median-trick (The median trick) {lean="none: planned for Math3/D15/Ch02BallsBins.lean, which is not written yet"}
Let $\theta$ be a real number, let $\varepsilon > 0$ and let $k \ge 0$ be an integer. Let $Z_1, \dots, Z_{2k+1}$ be independent random variables with $\mathbb{P}(|Z_j - \theta| > \varepsilon) \le \frac{1}{4}$ for each $j$, and let $M$ be their median. Then

$$ \mathbb{P}(|M - \theta| > \varepsilon) \le e^{-(2k+1)/8} . $$ {#eq:bins-median}

In particular, for $0 < \delta < 1$, if $2k + 1 \ge 8 \ln(1/\delta)$, then $\mathbb{P}(|M - \theta| > \varepsilon) \le \delta$.
:::

::: proof
Call the copy $j$ bad if $|Z_j - \theta| > \varepsilon$, and let $B$ be the number of bad copies. First we show that a bad median needs $k + 1$ bad copies. Suppose that $M > \theta + \varepsilon$. The median is the $(k+1)$-th smallest value, so the $(k+1)$-th, $(k+2)$-th, ..., $(2k+1)$-th smallest values are all at least $M$. These are $k + 1$ copies, and each of them is larger than $\theta + \varepsilon$, so each is bad. If $M < \theta - \varepsilon$, the $k + 1$ smallest values are at most $M$, and they are bad in the same way. So $|M - \theta| > \varepsilon$ implies $B \ge k + 1$.

The indicator of the event that the copy $j$ is bad is a function of $Z_j$ only. So the $2k + 1$ indicators are independent, with values in $[0, 1]$, and $B$ is their sum. Its mean is at most $(2k+1)/4$. Let $s = k + 1 - \mathbb{E}B$. Then
$$ s \ge k + 1 - \frac{2k+1}{4} = \frac{2k+3}{4} > 0 . $$
Hoeffding's inequality (@thm:hoeffding) with $b_j - a_j = 1$ for each $j$ gives
$$ \mathbb{P}(B \ge k + 1) = \mathbb{P}(B - \mathbb{E}B \ge s) \le \exp\Bigl(-\frac{2s^2}{2k+1}\Bigr) \le \exp\Bigl(-\frac{(2k+3)^2}{8(2k+1)}\Bigr) . $$
Since $(2k+3)^2 \ge (2k+1)^2$, the exponent is at most $-(2k+1)/8$, and @eq:bins-median follows. For the last claim, $2k + 1 \ge 8\ln(1/\delta)$ gives $e^{-(2k+1)/8} \le \delta$.
:::

The bound does not use the law of the $Z_j$ beyond the single number $\frac{1}{4}$. The copies need not have the same law, and their mean need not exist. Any fixed probability below $\frac{1}{2}$ works in place of $\frac{1}{4}$, with another constant in place of $8$.

For $\delta = 10^{-6}$ we get $8 \ln 10^6 = 110.52$, so $111$ copies suffice. The exact probability is smaller. When each copy is bad with probability exactly $\frac{1}{4}$, the median of $111$ copies is bad with probability $\mathbb{P}(\operatorname{Bin}(111, \frac{1}{4}) \ge 56) = 7.39642 \cdot 10^{-9}$, while the bound is $e^{-111/8} = 9.42245 \cdot 10^{-7}$. For $\delta = 10^{-3}$ the rule gives $8 \ln 10^3 = 55.26$, so $57$ copies suffice, since the number of copies is odd. The cost grows with $\ln(1/\delta)$, so each factor $10$ in $\delta$ costs only about $18.4$ more copies.

::: example ex:bins-median-five (Five copies)
Take $2k + 1 = 5$ copies, each bad with probability exactly $\frac{1}{4}$. The median is bad only if at least $3$ copies are bad, and
$$ \mathbb{P}\bigl(\operatorname{Bin}(5, \tfrac{1}{4}) \ge 3\bigr) = \frac{10 \cdot 9 + 5 \cdot 3 + 1}{4^5} = \frac{106}{1024} = 0.103516 . $$
The bound @eq:bins-median gives $e^{-5/8} = 0.535261$. So five copies already lower the error from $0.25$ to about $0.10$. In @fig:bins-median, two of the five copies are bad, one on each side, and the median is one of the three good copies.
:::

::: figure fig:bins-median {fig=d15-bins-median width=0.9}
The median trick. Left: five estimates of $\theta$; three lie in the good interval $[\theta - \varepsilon, \theta + \varepsilon]$, two lie outside it, one on each side, and the median (the larger dot) is good. Right: the exact probability $\mathbb{P}(\operatorname{Bin}(2k+1, \frac{1}{4}) \ge k + 1)$ that the median of $2k + 1$ copies is bad (solid) and the bound $e^{-(2k+1)/8}$ of @prop:bins-median-trick (dashed), as $\log_{10}$ values for $2k + 1 = 1, 3, \dots, 121$.
:::

::: pitfall pit:bins-median-mean (The mean of the copies)
The mean $\frac{1}{2k+1}\sum_j Z_j$ does not have the property of @prop:bins-median-trick. Let each $Z_j$ be $\theta$ with probability $\frac{3}{4}$ and $\theta + 4(2k+1)\varepsilon$ with probability $\frac{1}{4}$. Then one bad copy moves the mean by $4\varepsilon$, so the mean is bad whenever at least one copy is bad. This has probability $1 - (\frac{3}{4})^{2k+1}$, which tends to $1$. The median ignores the size of the bad values. It counts only how many there are.
:::

The trick comes back later in this volume. Chapter 6 (streaming and sketching) takes the median of several sketches, and Chapter 10 (approximate counting) takes the median of several product estimates.

::: check chk:bins-median

1. How many copies does @prop:bins-median-trick ask for when $\delta = 10^{-9}$?
2. Three copies take the values $1$, $5$ and $2$. What is their median?
3. Why does the proof need the copies to be independent?
:::
