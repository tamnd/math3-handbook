---
title: Exercises
---

::: exercise exr:crr-direction {level=1}
Say whether you expect a positive association, a negative association or none, and whether a line is a good form. (a) The age of a tree and the width of its trunk. (b) The price of a bus ticket and the number of passengers. (c) The age of an adult and the number of the adult's house. (d) The age of a person from 1 to 80 years and the distance the person can run in 10 minutes.
:::

::: exercise exr:crr-four {level=1}
Find the correlation coefficient of the four pairs $(1, 2)$, $(2, 1)$, $(3, 4)$, $(4, 3)$ with the z-scores.
:::

::: exercise exr:crr-five {level=1}
Five invented pairs are $(2, 9)$, $(4, 7)$, $(6, 8)$, $(8, 4)$, $(10, 2)$. Find $r$ twice: with the deviations, and with the second formula of @prop:crr-formula.
:::

::: exercise exr:crr-match {level=1}
Four scatter plots have the correlations $-0.9$, 0, 0.3 and 0.99. Match each value to a description. (a) A round cloud with no direction. (b) Points almost on a rising line. (c) A narrow band that falls from left to right. (d) A wide band that rises a little.
:::

::: exercise exr:crr-units {level=1}
For the adults of a town, the height in centimetres and the arm span in centimetres have $r = 0.8$ (an invented number). Find $r$ in each case. (a) The heights are in metres and the arm spans in millimetres. (b) Each arm span is replaced by 200 cm minus the arm span. (c) The arm span is across and the height is up.
:::

::: exercise exr:crr-true {level=1}
True or false? Give a reason. (a) If $r = 0$, there is no relation between $x$ and $y$. (b) If each $y$-value is doubled, $r$ doubles. (c) A correlation of $-0.8$ is stronger than a correlation of 0.6. (d) If $r = 1$, then $y_i = x_i$ for each $i$.
:::

::: exercise exr:crr-two-points {level=2}
Prove: two pairs $(x_1, y_1)$ and $(x_2, y_2)$ with $x_1 \ne x_2$ and $y_1 \ne y_2$ have $r = 1$ or $r = -1$. When is it 1?
:::

::: exercise exr:crr-differences {level=2}
In @ex:crr-study, list the differences $z_{y,i} - z_{x,i}$ of the z-scores. Check that the mean of their squares is $2(1 - r)$, as the proof of @thm:crr-range says.
:::

::: exercise exr:crr-spoil {level=2}
The four points $(1, 1)$, $(2, 2)$, $(3, 3)$, $(4, 4)$ lie on a line, so $r = 1$. Add the point $(5, 0)$. Find the new $r$. What does this say about a single point?
:::

::: exercise exr:crr-deviations {level=2}
Prove that $\sum_{i=1}^{n} (x_i - \bar{x})(y_i - \bar{y}) = \sum_{i=1}^{n} (x_i - \bar{x}) \, y_i$. Use it to give a third formula for $r$.
:::

::: exercise exr:crr-symmetric {level=2}
Suppose that the points of a scatter plot are symmetric about the vertical line $x = \bar{x}$: for each point $(\bar{x} + d, y)$ there is a point $(\bar{x} - d, y)$ with the same $y$. Prove that $r = 0$. Which example of @sec:crr-limits has this property?
:::

::: exercise exr:crr-classes {level=2}
Three classes have the mean reading hours 2, 4 and 6 and the mean scores 55, 60 and 68 (invented numbers). Find the correlation of the three pairs of means. Can you say from it how strong the correlation is for the pupils?
:::

::: exercise exr:crr-range {level=2}
Use a calculator. Take only the six days of @fig:crr-opening with 29 degrees or more: $(29, 135)$, $(30, 160)$, $(31, 150)$, $(32, 172)$, $(33, 165)$, $(35, 190)$. Find $r$ and compare it with $r = 0.966$ for all 12 days. Why is it smaller?
:::

::: exercise exr:crr-confound {level=2}
For each invented correlation, name a confounding variable and explain how it could cause the correlation. (a) Among the towns of a country, the number of churches and the number of crimes. (b) Among children, the size of the hands and the score in a spelling test. (c) Among the days of a year, the sales of umbrellas and the number of traffic accidents.
:::

::: exercise exr:crr-mean-point {level=3}
Add one new pair at the point of the means $(\bar{x}, \bar{y})$ to a list of $n$ pairs. Prove that $r$ does not change. Check it with @ex:crr-study.
:::

::: exercise exr:crr-sum-list {level=3}
Let two lists $x$ and $y$ have the same standard deviation $\sigma > 0$ and the correlation $r > -1$. Let $s_i = x_i + y_i$. Prove that the correlation of the pairs $(x_i, s_i)$ is $\sqrt{\frac{1 + r}{2}}$.
:::

::: exercise exr:crr-cauchy {level=3}
Let $a_1, \dots, a_n$ and $b_1, \dots, b_n$ be lists with the mean 0, and not all 0. Use @thm:crr-range to prove that
$$ \left( \sum_{i=1}^{n} a_i b_i \right)^2 \le \sum_{i=1}^{n} a_i^2 \cdot \sum_{i=1}^{n} b_i^2 . $$
:::

::: exercise exr:crr-zero-cases {level=3}
Find five pairs with $r = 0$ whose points all lie on a curve that is not a horizontal line, and that are not symmetric about a vertical line.
:::

::: exercise exr:crr-robinson {level=4 source=robinson1950}
In the census data of @ex:crr-robinson, Robinson also found the correlation between being black and being unable to read. It was 0.203 for persons, 0.773 for the 48 states and 0.946 for the 9 census divisions [@robinson1950]. Explain why the correlation grows as the groups grow. Use the idea that a mean hides the spread inside its group.
:::

::: exercise exr:crr-quartet {level=4 source=anscombe1973}
In the spirit of Anscombe [@anscombe1973], make two lists of five pairs with the same means, the same standard deviations and the same $r$. Their plots must look different: one is a cloud about a line, and the other is a curve or has one far point. Check all the numbers.
:::

## Talk about it

1. Explain to a friend why the correlation of hot days and cold drinks does not change when the shop counts the drinks in hundreds. Use the z-scores, not formulas.
2. A newspaper writes: "Children who eat breakfast do better at school, so schools should serve breakfast." Which explanations of @sec:crr-cause could explain the data? Which study would settle the question?
3. Why did Anscombe call his paper "Graphs in statistical analysis", and not "Correlation"? Discuss what a plot shows that one number cannot.
4. Project. Find real paired data, for example the heights and the arm spans of your class, or two variables of a data set from the free OpenIntro book [@diez2019]. Draw the scatter plot, compute $r$, and look for influential points. Write what $r$ tells and what it does not tell.
