---
title: One table and three tests
---

A treatment helps $12$ of $20$ patients, and the control helps $5$ of $20$:

| | Success | Failure |
| --- | --- | --- |
| Treatment | 12 | 8 |
| Control | 5 | 15 |

Are the two chances of success $p_1$ and $p_2$ equal? Fisher's exact test has the p-value $0.054$ (@ex:umpt-table). P2 has two more statistics: Pearson's $X^2$, and twice the logarithm $G$ of the [[likelihood-ratio-test|likelihood ratio]]. Under the hypothesis the estimate of the common chance is $\frac{17}{40}$, so the expected counts are $8.5$ and $11.5$ in each row. With the observed counts $O$ and the expected counts $E$
$$ \begin{aligned} X^2 &= \sum \frac{(O - E)^2}{E} = 3.5^2 \Big( \frac{2}{8.5} + \frac{2}{11.5} \Big) = 5.013 , \\ G &= 2 \sum O \ln \frac OE = 5.134 . \end{aligned} $$
A third test starts from the estimate of the log odds ratio, $\hat\beta = \ln \frac{12 \cdot 15}{8 \cdot 5} = 1.504$. The usual estimate of its variance is the sum of the inverse counts, $0.475$. This gives the statistic $W = 1.504^2/0.475 = 4.763$.

Each value is compared with the same law, $\chi^2_1$. The p-values are $0.025$, $0.023$ and $0.029$. Why do different statistics have one limit law, and where does the number $1$ come from? What is the variance of a function of an estimate, such as $\hat\beta$?

## One curve, three distances

Write $\beta = \ln \frac{p_1 (1 - p_2)}{(1 - p_1) p_2}$ for the log odds ratio. For each $\beta$ take the largest log-likelihood over all pairs $(p_1, p_2)$ with this value (@fig:dlth-three-tests). The highest point of this curve is $\hat\beta$, and the hypothesis is the point $\beta = 0$. There are three distances between them:

- the difference of the heights, which is $\frac12 G$;
- the horizontal distance $\hat\beta$ in units of its standard error, whose square is $W$;
- the slope of the curve at $0$, in units of its standard deviation under the hypothesis. The slope is $12 - 8.5 = 3.5$, its variance is $2.44375$, and $3.5^2/2.44375 = 5.013$ is Pearson's statistic.

For a parabola with the right curvature the three answers would agree. Near its highest point a smooth curve is almost a parabola, and in a large sample only a short piece matters. Section 6.6 makes this precise. The number of degrees of freedom is the number of conditions that the hypothesis sets, here the one condition $\beta = 0$.

## What we know

P2 has the delta method for one variable (@prop:sdist-delta-method). It states three results without a full proof: Wilks's theorem for several parameters (@thm:hyt-wilks), the degrees of freedom of Pearson's statistic (@prop:hyt-pearson-df) and the $F$ test in large samples (@prop:nlm-large-sample). We prove them here.

One idea joins the sections. A complicated statistic is a mean of independent terms, or a smooth function of such means, plus an error that vanishes in the limit. We find the means, bound the error, and apply the central limit theorem.

::: check chk:dlth-opening
1. Compute $G$ for a table with the rows $(10, 10)$ and $(5, 15)$.
2. Both columns of a table are exchanged. Which of $X^2$, $G$ and $W$ change?
3. One cell of a table has the count $0$. Which of the three statistics is not defined?
:::
