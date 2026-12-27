---
title: Fifteen p-values
---

A trial with $421$ patients after a heart attack compared a new way to give the drug rt-PA with a standard treatment, APSAC. One part of the analysis has fifteen comparisons of events after the start of the treatment. The fifteen p-values, in increasing order, are [@benjaminihochberg1995]
$$ \begin{aligned} &0.0001, \ 0.0004, \ 0.0019, \ 0.0095, \ 0.0201, \\ &0.0278, \ 0.0298, \ 0.0344, \ 0.0459, \ 0.3240, \\ &0.4262, \ 0.5719, \ 0.6528, \ 0.7590, \ 1.0000 . \end{aligned} $$ {#eq:mltp-fifteen}
Nine of them are below $0.05$. The value $0.0095$ belongs to the most serious event, the death of a patient. Which of the nine differences may the report announce?

## Many tests give many errors

Twenty independent tests of true hypotheses, each with an error of the chance $0.05$, give at least one false result with the chance $1 - 0.95^{20} = 0.6415$. The [[bonferroni-correction|Bonferroni correction]] protects against this: compare each p-value with $\frac{0.05}{15} = 0.0033$. Then the chance of even one false result is at most $0.05$. Only the first three of the fifteen results remain, and the difference in mortality is not among them.

::: example ex:mltp-ten-thousand (Ten thousand tests)
A study has $10{,}000$ tests on one side with the level $0.05$. Let $9500$ of the hypotheses be true. In the other $500$ cases let the statistic have the law $N(3, 1)$ in place of $N(0, 1)$. The cut is $z_{0.05} = 1.645$, and a test finds an effect with the chance $1 - \Phi(1.645 - 3) = 0.912$. So on average $475$ results are false and $456$ are true: more than half are false. Bonferroni's rule uses the cut $4.417$. It gives almost no false results, but on average it finds only $39$ of the $500$ effects.
:::

## Two kinds of error

If one false result does great harm, its chance must be small. But if a second study will check all results, a few false ones among many true ones are acceptable. Then we want a small *share* of false results.

Yoav Benjamini and Yosef Hochberg proposed in 1995 to control the mean of this share [@benjaminihochberg1995]. Their rule compares the $k$-th smallest of $m$ p-values with $0.05 k / m$. For the trial it keeps four results, and the fourth is the difference in mortality (@fig:mltp-fifteen). When is such a rule valid, and what does it not promise?

::: check chk:mltp-opening
1. How many independent tests of true hypotheses, each with an error of the chance $0.05$, make a false result more likely than not?
2. In @ex:mltp-ten-thousand let all hypotheses be true. Which share of the results is false?
3. Which p-values does Bonferroni's rule keep for $1000$ tests and the level $0.05$?
:::
