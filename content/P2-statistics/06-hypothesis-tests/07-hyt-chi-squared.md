---
title: Chi-squared tests
---

P1 used the [[chi-squared-statistic|chi-squared statistic]] of a table of counts (@def:sim-chi-squared) to check a simulation, and stated Pearson's limit law without proof. This section derives it from Wilks's theorem, then treats estimated parameters and tables with two factors.

Let $n$ values fall into $k$ cells, independently, with the probabilities $p_1, \ldots, p_k$, and let $O_i$ be the count of cell $i$. The vector of counts has the multinomial law, and its log-likelihood is $\sum_i O_i \ln p_i$ up to a constant. The unrestricted maximum likelihood estimate is $\hat p_i = \frac{O_i}{n}$.

## A fixed law

To test $H_0 : p = p^0$ for a given vector $p^0$, put $E_i = n p_i^0$. Pearson's statistic is $X^2 = \sum_i \frac{(O_i - E_i)^2}{E_i}$. The likelihood ratio statistic is
$$ G = -2 \ln \Lambda_n = 2 \sum_{i=1}^k O_i \ln \frac{O_i}{E_i} , $$
with $0 \ln 0 = 0$.

::: proposition prop:hyt-pearson-lr (Pearson's statistic approximates the likelihood ratio) {lean="none: needs the limit law of the multinomial counts in several dimensions and the second order expansion of the logarithm; the proof is long"}
Let all $p_i^0 > 0$. Under $H_0$, $G - X^2 \to 0$ in probability, and both $G$ and $X^2$ converge in law to $\chi^2(k-1)$.
:::

::: proof
Write $O_i = E_i + \Delta_i$. Then $\sum_i \Delta_i = 0$, and $\frac{\Delta_i}{\sqrt n}$ converges in law by the central limit theorem (@thm:clt), so $\frac{\Delta_i}{E_i} \to 0$ in probability. For $|u| \le \frac12$, Taylor's theorem gives $(1 + u) \ln(1 + u) = u + \frac{u^2}{2} + \rho(u)$ with $|\rho(u)| \le |u|^3$. With $u_i = \frac{\Delta_i}{E_i}$, on the event that all $|u_i| \le \frac12$,
$$ G = 2 \sum_i E_i (1 + u_i) \ln(1 + u_i) = 2 \sum_i \Delta_i + \sum_i \frac{\Delta_i^2}{E_i} + 2 \sum_i E_i \rho(u_i) = X^2 + 2 \sum_i E_i \rho(u_i) . $$
The absolute value of the last term is at most $2 \sum_i \frac{|\Delta_i|^3}{E_i^2}$, which is of the order $\frac{n^{3/2}}{n^2}$ and tends to 0 in probability. The event has a probability that tends to 1, so $G - X^2 \to 0$ in probability.

The model is the open simplex of the vectors $p$ with positive entries and the sum 1, of dimension $k - 1$, and $H_0$ fixes all $k - 1$ free coordinates. Part 2 of @thm:hyt-wilks gives $G \to \chi^2(k-1)$ in law, and Slutsky's theorem gives the same limit for $X^2 = G - (G - X^2)$.
:::

The test that rejects when $X^2 > \chi^2_{k-1, \alpha}$ is Pearson's **goodness-of-fit test**. Karl Pearson published it in 1900, with the statistic and the chance of a value as large, which he called the "value of P" [@pearson1900; @miller2026p].

## Estimated parameters

Most models are families, not single laws. A die may be fair; the counts of the horse kicks may be Poisson with an unknown mean. Then $H_0$ says that $p = p(\theta)$ for some $\theta$ in an open set of $\mathbb R^d$, with $d < k - 1$.

::: proposition prop:hyt-pearson-df (Degrees of freedom with estimated parameters) {lean="none: the regularity conditions are not listed in the statement; Mathlib has no limit law of the maximum likelihood estimate of a multinomial model"}
Let $\hat\theta$ be the maximum likelihood estimate of $\theta$ from the counts $O_1, \ldots, O_k$, and let $E_i = n p_i(\hat\theta)$. Under $H_0$ and regularity conditions, $X^2 = \sum_i \frac{(O_i - E_i)^2}{E_i}$ converges in law to $\chi^2(k-1-d)$.
:::

::: proof
The likelihood ratio statistic for $H_0$ is $G = 2 \sum_i O_i \ln \frac{O_i}{E_i}$, with the $E_i$ of the statement. The set of $p(\theta)$ has the dimension $d$ inside the simplex of dimension $k - 1$, so part 2 of @thm:hyt-wilks gives $G \to \chi^2(k-1-d)$. The Taylor argument of @prop:hyt-pearson-lr applies with these $E_i$, because $\hat\theta$ is consistent and $O_i - E_i$ is again of the order $\sqrt n$. So $G - X^2 \to 0$ in probability.
:::

Each estimated parameter removes one degree of freedom: the fit pulls the $E_i$ towards the $O_i$, and $X^2$ shrinks. Fisher brought the degrees of freedom into statistics in 1922, in a paper on the chi-squared test of contingency tables [@fisher1922b; @miller2026d].

::: example ex:hyt-horse-fit (The horse kicks)
The 200 corps-years of Bortkiewicz (@ex:desc-horse-kicks) have the counts 109, 65, 22, 3 and 1 for 0, 1, 2, 3 and 4 deaths. Group 3 and 4 into one cell "3 or more", with the count 4, so that no expected count is tiny. The Poisson mean estimated from the data is $\hat\lambda = 0.61$ (@ex:cint-horse-kicks). The expected counts $200\,e^{-0.61} \frac{0.61^j}{j!}$ and the rest are

| deaths | 0 | 1 | 2 | 3 or more |
|---|---|---|---|---|
| observed | 109 | 65 | 22 | 4 |
| expected | 108.67 | 66.29 | 20.22 | 4.82 |

So $X^2 = 0.324$, with $4 - 1 - 1 = 2$ degrees of freedom, and the p-value is $P(\chi^2(2) > 0.324) = 0.851$. The likelihood ratio statistic is $G = 0.328$. The Poisson law fits the data well. Strictly, $\hat\lambda$ should come from the four grouped counts; the mean of the raw data differs from it by little.
:::

The function `PearsonFit` of `examples/P2/hypothesis` takes the counts, the cell probabilities and the number $d$ of estimated parameters, and returns $X^2$, $k - 1 - d$ and the p-value.

## Independence in a table

A sample of $n$ units is classified by two factors, with $r$ and $c$ levels. The count $O_{ij}$ is the number of units with level $i$ of the first factor and level $j$ of the second. Let $R_i$ and $C_j$ be the row and the column totals. The null hypothesis is that the two factors are independent: $p_{ij} = a_i b_j$ for some row probabilities $a_i$ and column probabilities $b_j$.

::: proposition prop:hyt-independence-test (The test of independence) {lean="none: rests on prop:hyt-pearson-df"}
Under independence, with all $a_i, b_j > 0$, the statistic
$$ X^2 = \sum_{i=1}^r \sum_{j=1}^c \frac{(O_{ij} - E_{ij})^2}{E_{ij}} , \qquad E_{ij} = \frac{R_i C_j}{n} , $$
converges in law to $\chi^2((r-1)(c-1))$.
:::

::: proof
The table has $k = rc$ cells. Under $H_0$, the log-likelihood is $\sum_i R_i \ln a_i + \sum_j C_j \ln b_j$, which the estimates $\hat a_i = \frac{R_i}{n}$ and $\hat b_j = \frac{C_j}{n}$ maximize, so $E_{ij} = n \hat a_i \hat b_j = \frac{R_i C_j}{n}$. The null has $d = (r - 1) + (c - 1)$ free parameters, and @prop:hyt-pearson-df gives the degrees of freedom $rc - 1 - (r - 1) - (c - 1) = (r - 1)(c - 1)$.
:::

The test that rejects when $X^2 > \chi^2_{(r-1)(c-1), \alpha}$ is the **chi-squared test of independence**. The function `Independence` computes it from a table of counts.

::: example ex:hyt-study-places (Where students study)
Minh asks 100 students who live on campus and 100 who live at home where they study most: in the library, at home or in a cafe. The counts here are simulated with a fixed seed from two sets of probabilities that differ.

| | library | home | cafe | total |
|---|---|---|---|---|
| campus | 44 | 35 | 21 | 100 |
| home | 28 | 36 | 36 | 100 |
| total | 72 | 71 | 57 | 200 |

The expected counts are 36, 35.5 and 28.5 in each row. The six terms of $X^2$ are 1.778, 0.007 and 1.974 in each row, so $X^2 = 7.517$, with $(2 - 1)(3 - 1) = 2$ degrees of freedom. The p-value is $P(\chi^2(2) > 7.517) = 0.0233$, and the data reject independence at 5 percent. The terms show where the table departs from independence: students on campus use the library more and cafes less (@fig:hyt-table).
:::

::: figure fig:hyt-table {fig=p2-hyt-table width=1}
Mosaic plots of Minh's table. Each column has the width of its total: library 72, home 71, cafe 57. The shaded lower part is the share of students living on campus. Left: under independence, every share is 0.5. Right: the observed shares 0.61, 0.49 and 0.37 fall from left to right.
:::

::: pitfall pit:hyt-small-counts (Small expected counts)
The chi-squared law is a limit, and it can be poor when some $E_i$ are small. A common rule asks for every $E_i \ge 5$, as P1 said. When the rule fails, group the rare cells, as for the horse kicks, or compute the p-value by simulation from the null law, as in P1, Chapter 13. Do not drop the rare cells: that changes the hypothesis.
:::

::: check chk:hyt-chi-squared
1. A model for a table of 6 cells has 2 parameters estimated from the counts. How many degrees of freedom does Pearson's test have?
2. Show that the row totals of the $E_{ij}$ equal the row totals $R_i$ of the table.
3. In a 2 by 2 table, show that all four $O_{ij} - E_{ij}$ have the same absolute value.
:::
