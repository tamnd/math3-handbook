---
title: Exercises
---

::: exercise exr:mis-bars {level=1}
A bar chart shows the values 40 and 44 on an axis that starts at 38. Find the ratio of the drawn lengths of the two bars, and the true ratio of the values.
:::

::: exercise exr:mis-circle {level=1}
A map shows the sales of two shops by two circles. The radius of the larger circle is 3 times the radius of the smaller one. What ratio of the areas does the reader see? Which ratio of the radii would show a ratio of sales of 3 honestly?
:::

::: exercise exr:mis-points {level=1}
The unemployment rate of a country rises from 5% to 6%. Give the rise in percentage points and in percent. Write one honest headline that uses each number.
:::

::: exercise exr:mis-updown {level=1}
A share price of 100 euros rises by 30% in one month and falls by 30% in the next month. Find the final price, and the total change in percent.
:::

::: exercise exr:mis-library {level=1}
A town opens a new library. In the next year the number of burglaries in the town falls. A council member says: "Libraries reduce crime." Name the mistake, and give two other possible reasons for the fall.
:::

::: exercise exr:mis-grid {level=1}
The numbers of this exercise are invented. A field tests 2000 null hypotheses. In 400 of them there is a real effect. Each test uses the level 0.05 and has the power 0.5. Find the numbers of significant results from real effects and from true null hypotheses, and the fraction of significant results that come from a true $H_0$.
:::

::: exercise exr:mis-cut {level=2}
A bar chart shows the values 50 and 60. Where must the axis start for the drawn ratio of the two bars to be 3? Where must it start for the drawn ratio to be 6?
:::

::: exercise exr:mis-berkeley {level=2}
Use the Berkeley table of Section 2.

(a) Find the admission rate of department F for men and women together. (b) Find the percent of all men and the percent of all women who applied to department A or B. (c) Explain in two sentences why the total rate of the men is pulled up.
:::

::: exercise exr:mis-make {level=2}
Make up a table for two treatments S and T and two groups of patients. Treatment S must have the higher rate of recovery in each group, and T the higher rate over all patients. Check your table with @prop:mis-rate-weights.
:::

::: exercise exr:mis-top {level=2}
In @ex:mis-skill-luck, take the students with the first score 5 or more. Find their number, their mean first score and their mean second score.
:::

::: exercise exr:mis-back {level=2}
(a) A price falls by 20%. By what percent must it rise to return to its old value? (b) Show that after a fall by $a \cdot 100\%$, with $0 < a < 1$, the rise that brings the price back is $\frac{a}{1 - a} \cdot 100\%$.
:::

::: exercise exr:mis-fifty {level=2}
A study tests 50 genes for a link with an illness. In fact no gene has a link, and the tests are independent. (a) Find the chance of at least one significant result when each test uses the level 0.05. (b) Find the level of each test with the Bonferroni correction and the overall level 0.05, and the chance of at least one significant result with this level.
:::

::: exercise exr:mis-mix {level=3}
Two clinics P and Q treat mild and severe cases. Clinic P has the recovery rates $p_m$ and $p_s$, and clinic Q has the rates $q_m$ and $q_s$, with $p_m > q_m$ and $p_s > q_s$. The share of mild cases is $a$ at clinic P and $b$ at clinic Q, and $q_m \geq q_s$. Prove that if $a \geq b$, then clinic P has the higher total rate. Explain why this shows that the reversal of @ex:mis-clinics needs the better clinic to treat more severe cases.
:::

::: exercise exr:mis-small-luck {level=3}
Change @ex:mis-skill-luck so that the luck $\ell_1$ and $\ell_2$ is one of $-1$, 0 and 1, and the skill is again one of 1 to 5. Find the mean second score of the students with each first score $t$ from 0 to 6. For which $t$ is there no regression at all? Compare with @prop:mis-regression, and explain the difference.
:::

::: exercise exr:mis-falls {level=3}
Prove that the fraction in @prop:mis-false-share becomes smaller when $f$ grows, for fixed $\alpha > 0$ and $w > 0$.
:::

::: exercise exr:mis-bonferroni-lower {level=4 source=bonferroni1936}
Prove the lower inequality of Bonferroni: for any events $A_1, \ldots, A_k$,
$$ P(A_1 \cup \cdots \cup A_k) \geq \sum_{i=1}^{k} P(A_i) - \sum_{1 \leq i < j \leq k} P(A_i \cap A_j) . $$
Check it first for $k = 2$ and $k = 3$.
:::

## Talk about it

1. Explain to a friend how the Berkeley data can show a lower total rate for women and a higher rate for women in most departments. Use @fig:mis-opening and @fig:mis-shares, and the words "weighted mean".
2. A friend says: "The study found p = 0.04, so the result is 96% sure." Explain what the p-value says and what it does not say, with @ex:mis-thousand.
3. A small project with real data. Find a graph or a percent in a newspaper, on a news site or in an advertisement of the last month. Check where the axes start, whether areas grow with the numbers, and what the base of each percent is. If it misleads, draw an honest version and explain the difference to the class.
