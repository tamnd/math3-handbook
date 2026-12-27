---
title: A mean without tails
---

Sometimes the mean of the law is itself the question, for example a mean claim or a mean loss. Then a robust center of another kind is no answer. Suppose that we know only that the variance $\sigma^2$ is finite. Chebyshev's inequality gives
$$ P \Big( \lvert \bar X - \mu \rvert \le \frac{\sigma}{\sqrt{n \delta}} \Big) \ge 1 - \delta , $$ {#eq:mzes-chebyshev}
and for the sample mean the order of this bound cannot be improved in this class of laws (@exr:mzes-mean-tail). For $\delta = 0.001$ the factor $1/\sqrt \delta$ is $32$. For normal data the factor would be about $3.3$. A better estimator exists.

## The median of means

Let $n = K b$. Cut the data into $K$ blocks of the size $b$ in a way that does not depend on their values. The **median of means** is the median of the $K$ block means. For even $K$ this is the mean of the two middle ones.

::: theorem thm:mzes-median-of-means (Error of the median of means) {lean="none: Mathlib has Hoeffding's inequality, but not this estimator"}
Let $X_1, \ldots, X_n$ be independent with one law, the mean $\mu$ and the variance $\sigma^2 < \infty$, and let $n$ be a multiple of $K$. The median of means $\hat\mu$ with $K$ blocks satisfies
$$ P \Big( \lvert \hat\mu - \mu \rvert \le 2 \sigma \sqrt{K/n} \Big) \ge 1 - e^{-K/8} . $$ {#eq:mzes-mom}
:::

::: proof
Each block mean has the variance $\sigma^2 K / n$. Call a block bad if its mean differs from $\mu$ by more than $2 \sigma \sqrt{K/n}$. By Chebyshev's inequality the chance of this is at most $\frac14$. If less than $\frac K2$ blocks are bad, then more than half of the block means lie in the interval around $\mu$. Then the middle one lies there too, and for even $K$ both middle ones. So an error needs at least $\frac K2$ bad blocks. Their number is a sum of $K$ independent variables in $[0, 1]$ with a mean of at most $\frac K4$. By Hoeffding's inequality (@thm:hoeffding) the chance of a value of at least $\frac K4 + \frac K4$ is at most $\exp(-2 K (\frac14)^2) = e^{-K/8}$.
:::

For a given $\delta$ take $K$ near $8 \ln \frac1\delta$. The error is then about $5.7 \, \sigma \sqrt{\ln(1/\delta)/n}$. The factor $1/\sqrt\delta$ has become a root of a logarithm, as for normal data. But we must choose $\delta$ before we compute the estimate, since $K$ depends on it.

::: example ex:mzes-mom (A chance of 0.999)
Let $n = 1008$ and $K = 56$, with $18$ values in a block. Then $e^{-7} < 0.001$, and the error is at most $2 \sigma \sqrt{56/1008} = 0.471 \sigma$ with a chance of at least $0.999$. Chebyshev's inequality for the sample mean gives $0.996 \sigma$ for the same chance. For normal data the sample mean has an error of at most $0.104 \sigma$ with this chance. @fig:mzes-median-of-means compares the two estimators for a law with heavy tails.
:::

::: figure fig:mzes-median-of-means {fig=p7-mzes-median-of-means width=0.8}
FIGMOM
:::

## Better constants and many dimensions

The results of this part are stated from their sources, without proof.

*One dimension.* **Catoni's estimator** is the zero of $\sum_i \psi(\alpha (x_i - \theta))$ for a nondecreasing $\psi$ with
$$ - \ln \big( 1 - u + \tfrac{u^2}{2} \big) \le \psi(u) \le \ln \big( 1 + u + \tfrac{u^2}{2} \big) . $$ {#eq:mzes-catoni}
It is a Z-estimator that grows only like a logarithm. For a known variance $\sigma^2$, a suitable $\alpha$ that depends on $\delta$, and $n > 2 \ln \frac2\delta$, its error is at most $\sigma \sqrt{2 \ln(2/\delta) / (n - 2 \ln(2/\delta))}$ with a chance of at least $1 - \delta$ [@catoni2012]. For $n = 1008$ and $\delta = 0.001$ this is $0.124 \sigma$. Jasper Lee and Paul Valiant have an estimator for given $\delta$ and $n$ that does not need the variance. Its error is at most $(1 + o(1)) \, \sigma \sqrt{2 \ln(1/\delta)/n}$ with a chance of at least $1 - \delta$, where $o(1) \to 0$ as $\delta \to 0$ and $\ln(1/\delta)/n \to 0$. The constant $\sqrt 2$ cannot be smaller [@leevaliant2022]. No single estimator without $\delta$ can have such a bound for all small $\delta$ in the class of all laws with a finite variance [@devroye2016].

*Many dimensions.* Let the data lie in $\mathbb{R}^d$ with the covariance matrix $\Sigma$, and let $\lambda$ be its largest eigenvalue. Gábor Lugosi and Shahar Mendelson describe an estimator from block means, for a given $\delta$, whose error is at most a constant times
$$ \sqrt{\frac{\operatorname{tr} \Sigma}{n}} + \sqrt{\frac{\lambda \ln(2/\delta)}{n}} $$ {#eq:mzes-lugosi-mendelson}
with a chance of at least $1 - \delta$ [@lugosimendelson2019]. This is the order of the error of the mean for normal data. If a share $\varepsilon$ of the data is wrong, the median of each coordinate has an error that grows with $\sqrt d$ in the worst case. Two groups found fast algorithms that do much better in 2016. For normal data with unknown $\mu$ and $\Sigma$ one of them finds, in polynomial time, a normal law whose distance $d_{TV}$ from the true one is of the order $\varepsilon \, (\ln \frac1\varepsilon)^{3/2}$, without a factor $d$, if $n$ is large enough [@diakonikolas2019]. The other one needs only bounded fourth moments, and has an error with a factor $\sqrt{\ln d}$ [@lairaovempala2016].

::: check chk:mzes-heavy-tails
1. Compute the median of means with $K = 3$ for the data $1, 3, 10, 20, 5, 7$ in this order.
2. For $n = 1008$ and $\delta = 0.01$, which $K$ would you take, and what is the bound for the error?
3. Why must the blocks not depend on the values? Think of blocks of sorted data.
:::
