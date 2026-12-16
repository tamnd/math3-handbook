---
title: "The regression effect"
---

The z-score form of the least-squares line hides a surprise. Since $-1 \le r \le 1$, the predicted z-score $r z_x$ is never farther from 0 than $z_x$. The prediction lies closer to the mean, in standard deviations, than the value it comes from.

## Closer to the mean

::: proposition prop:lsl-regression (Predictions regress to the mean)
Let the pairs have $\sigma_x > 0$, $\sigma_y > 0$ and $-1 < r < 1$. If $x$ has the z-score $z_x \ne 0$, the least-squares line predicts for $y$ the z-score $r z_x$, and $|r z_x| < |z_x|$.
:::

::: proof
The first part is the z-score form of @sec:lsl-line. For the second part, $|r z_x| = |r| \cdot |z_x|$, and $|r| < 1$ and $|z_x| > 0$ give $|r| \cdot |z_x| < |z_x|$.
:::

::: definition def:lsl-regression-effect (Regression effect)
The **regression effect** is the fact of @prop:lsl-regression: the pairs with $x$ far from its mean have, on average, $y$ closer to its mean, counted in standard deviations.
:::

The regression effect is also called regression to the mean. It is not a law of nature. It is a property of every cloud with $|r| < 1$: the points are scattered about the line, so an extreme $x$ is only partly matched by an extreme $y$.

::: example ex:lsl-tests (Two tests)
In an invented class of 40 pupils, the scores of two tests have the means 59.7 and 60.0, the standard deviations 9.8 and 9.9, and $r = 0.60$. @fig:lsl-regression shows the cloud.

The 8 pupils with 70 points or more in the first test had the mean 73.75 there. In the second test, their mean was 70.25: still above the mean, but less so. The 6 pupils with 50 points or less in the first test had the mean 45.5 there and 50.2 in the second test. The best pupils got worse on average, and the weakest got better.
:::

::: figure fig:lsl-regression {fig=s22-lsl-regression width=0.6}
Invented scores of 40 pupils in two tests, with $r = 0.60$. The dashed line rises by one standard deviation of the second test for each standard deviation of the first. The solid line is the least-squares line, which rises by only $r = 0.60$ of that. The open dots are the means of the strongest and the weakest pupils of the first test.
:::

Why does this happen? A test score is partly skill and partly luck on the day. The pupils with the highest scores in the first test are mostly good pupils, but many of them also had a lucky day. In the second test their luck is new, and on average it is ordinary. The same happens at the other end with the unlucky pupils.

The dashed line in @fig:lsl-regression goes through the point of the means with the slope $\frac{\sigma_y}{\sigma_x}$. It looks like the natural trend line of the cloud. But in each vertical strip of the plot, the mean of the points lies on the solid line, which is flatter.

## Galton and the heights of families

Francis Galton found the regression effect in 1886 in the heights of parents and their adult children [@galton1886]. Tall parents had tall children on average, but the children were less far from the mean than the parents. Short parents had short children, but less short. Galton measured that the deviation of a child from the mean was on average about two thirds of the deviation of the mean of the parents [@galton1886; @stigler1986]. He called the effect "regression towards mediocrity", and the name regression has stayed with the line.

::: remark rem:lsl-no-shrink
The regression effect does not make the heights of a people more and more alike from one generation to the next. In the two tests, the spread of the second test, 9.9, is about the spread of the first, 9.8. The effect works in both directions: the 6 pupils with 70 points or more in the second test had the mean 75.8 there, but only 69.2 in the first test. The pupils who are extreme in one test are mostly different pupils from those extreme in the other.
:::

## The regression fallacy

::: pitfall pit:lsl-fallacy (The regression fallacy)
After an extreme result, the next result is usually less extreme, whatever we do in between. It is a mistake to credit this change to an action taken in between. This mistake is the regression fallacy.
:::

::: example ex:lsl-coach (Praise and blame)
An invented coach praises the players after their best games and blames them after their worst games. The coach notes that after praise the players often do worse, and after blame they often do better, and concludes that blame works. But the best games were partly luck, and so were the worst games. By the regression effect, the next game is closer to the mean in both cases, with praise, with blame or with nothing.
:::

The same mistake appears with patients who start a treatment when they feel worst, and with schools that get help after their worst year. It also appears with roads that get a speed camera after a year with many accidents. To find the true effect of an action, we compare with a control group that has the same extreme start but gets no action, as in Chapter 1.

::: check chk:lsl-regression
For the pupils of a large school, the scores of two tests have the mean 60, the standard deviation 10 and the correlation $r = 0.5$ (invented numbers). (a) Predict the second score of a pupil with 80 in the first test. (b) Predict the second score of a pupil with 45 in the first test. (c) A pupil has 80 in the second test. Predict the first score.
:::
