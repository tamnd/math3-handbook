---
title: A mean without tails
---

Sometimes the mean $\mu$ of the law is itself the question, for example the mean loss of an insurer. Suppose that we know only that the variance $\sigma^2$ is finite. By Chebyshev's inequality the error of $\bar X$ is at most $\sigma / \sqrt{n \delta}$ with a chance of at least $1 - \delta$. In this class of laws the order of this bound cannot be improved (@exr:mzes-mean-tail). For $\delta = 0.001$ the factor $1/\sqrt \delta$ is $32$. For normal data it would be about $3.3$.

## The median of means

Let $n = K b$. Cut the data into $K$ blocks of the size $b$ in a way that does not depend on their values. The **median of means** is the median of the $K$ block means. For even $K$ this is the mean of the two middle ones.

::: theorem thm:mzes-median-of-means (Error of the median of means) {lean="none: Mathlib has Hoeffding's inequality, but not this estimator"}
Let $X_1, \ldots, X_n$ be independent with one law, the mean $\mu$ and the variance $\sigma^2 < \infty$, and let $n$ be a multiple of $K$. With a chance of at least $1 - e^{-K/8}$ the median of means $\hat\mu$ with $K$ blocks satisfies $\lvert \hat\mu - \mu \rvert \le 2 \sigma \sqrt{K/n}$.
:::

::: proof
Each block mean has the variance $\sigma^2 K / n$. Call a block bad if its mean differs from $\mu$ by more than $2 \sigma \sqrt{K/n}$. By Chebyshev's inequality the chance of this is at most $\frac14$. If less than $\frac K2$ blocks are bad, then more than half of the block means lie in the interval around $\mu$. So the middle one lies there too, or for even $K$ both middle ones. So an error needs at least $\frac K2$ bad blocks. Their number is a sum of $K$ independent variables in $[0, 1]$ with a mean of at most $\frac K4$. By Hoeffding's inequality (@thm:hoeffding) the chance of a value of at least $\frac K4 + \frac K4$ is at most $\exp(-2 K (\frac14)^2) = e^{-K/8}$.
:::

For a given $\delta$ take $K$ near $8 \ln \frac1\delta$. The bound is then about $5.7 \, \sigma \sqrt{\ln(1/\delta)/n}$, with a root of a logarithm as for normal data. But we must choose $\delta$ before we compute the estimate.

::: example ex:mzes-mom (A chance of 0.999)
Let $n = 1008$ and $K = 56$, with $18$ values in a block. Then $e^{-7} < 0.001$, and the error is at most $2 \sigma \sqrt{56/1008} = 0.471 \sigma$ with a chance of at least $0.999$. For the sample mean Chebyshev's inequality gives $0.996 \sigma$ for the same chance. For normal data it would be $0.104 \sigma$. @fig:mzes-median-of-means shows a simulation.
:::

::: figure fig:mzes-median-of-means {fig=p7-mzes-median-of-means width=0.8}
The chance that the error is larger than $t \sigma$, from $200000$ simulated samples with $n = 1008$. The values are $\pm U^{-0.4}$ with a random sign and $U$ uniform on $(0, 1)$. Their variance is $5$, and their law has heavy tails. The solid curve is the mean and the dashed curve is the median of $56$ block means. The point is the bound of @ex:mzes-mom.
:::

## Better constants and many dimensions

The results of this part are stated from their sources, without proof. **Catoni's estimator** is a zero of $\sum_i \psi(\alpha (x_i - \theta))$ for a nondecreasing $\psi$ with $-\ln(1 - u + \frac{u^2}{2}) \le \psi(u) \le \ln(1 + u + \frac{u^2}{2})$. For a known variance $\sigma^2$, a suitable $\alpha$ that depends on $\delta$, and $n > 2 \ln \frac2\delta$, its error is at most $\sigma \sqrt{2 \ln(2/\delta) / (n - 2 \ln(2/\delta))}$ with a chance of at least $1 - \delta$ [@catoni2012]. For $n = 1008$ and $\delta = 0.001$ this is $0.124 \sigma$. Jasper Lee and Paul Valiant have an estimator for given $\delta$ and $n$ that does not need the variance. Its error is at most $(1 + o(1)) \, \sigma \sqrt{2 \ln(1/\delta)/n}$ with a chance of at least $1 - \delta$, where $o(1) \to 0$ as $\delta \to 0$ and $\ln(1/\delta)/n \to 0$. The constant $\sqrt 2$ cannot be smaller [@leevaliant2022]. For each constant $L$ in place of $\sqrt 2$ there is a $\delta_L > 0$ that does not depend on $n$, with this property. No single estimator has the error bound $L \sigma \sqrt{(1 + \ln(1/\delta))/n}$ for all $\delta$ between $\delta_L$ and $1$ and all laws with a finite variance [@devroye2016].

In many dimensions let the data lie in $\mathbb{R}^d$ with the covariance matrix $\Sigma$, and let $\lambda$ be its largest eigenvalue. Gábor Lugosi and Shahar Mendelson describe an estimator from block means, for a given $\delta$, whose error is at most a constant times $\sqrt{\operatorname{tr} \Sigma / n} + \sqrt{\lambda \ln(2/\delta) / n}$ with a chance of at least $1 - \delta$ [@lugosimendelson2019]. This is the order of the error of the mean for normal data. If a share $\varepsilon$ of the data is wrong, the vector of the medians has an error that grows with $\sqrt d$ in the worst case. Two groups found fast algorithms with much smaller errors. One treats normal data with unknown $\mu$ and $\Sigma$, and finds a normal law in polynomial time. For large $n$ its distance $d_{TV}$ from the true law is of the order $\varepsilon \, (\ln \frac1\varepsilon)^{3/2}$, without a factor $d$ [@diakonikolas2019]. The other one needs only bounded fourth moments, and has an error with a factor $\sqrt{\ln d}$ [@lairaovempala2016].

::: check chk:mzes-heavy-tails
1. Compute the median of means with $K = 3$ for the data $1, 3, 10, 20, 5, 7$ in this order.
2. For $n = 1008$ and $\delta = 0.01$, which $K$ would you take, and what is the bound for the error?
3. Why must the blocks not depend on the values? Think of blocks of sorted data.
:::
