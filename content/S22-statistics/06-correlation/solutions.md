---
title: Solutions
---

## Check yourself

::: answer chk:crr-association
(a) Positive: heavier parcels cost more to send. (b) None: the shoe size has nothing to do with the name. (c) Negative: a higher speed gives a shorter time. The form is a curve, since the time is the distance divided by the speed.
:::

::: answer chk:crr-coefficient
The means are $\bar{x} = 4$ and $\bar{y} = 2.5$. The deviations are $-3, -1, 1, 3$ and $1.5, -0.5, 0.5, -1.5$. Their products are $-4.5, 0.5, 0.5, -4.5$, with the sum $-8$ and the mean $-2$. Also $\sigma_x = \sqrt{20 / 4} = \sqrt{5}$ and $\sigma_y = \sqrt{5 / 4} = \frac{\sqrt{5}}{2}$, so $\sigma_x \sigma_y = 2.5$. By @prop:crr-formula, $r = \frac{-2}{2.5} = -0.8$.
:::

::: answer chk:crr-properties
(a) Both changes multiply by a positive number, so $r = 0.6$ by @prop:crr-units. (b) The change $y' = 100 - y$ has the factor $-1$, so $r = -0.6$. (c) By @prop:crr-swap, $r = 0.6$.
:::

::: answer chk:crr-limits
(a) No. People grow fast as children and stop growing at about 18 years, so the cloud follows a curve, not a line. (b) Not as it stands. The closed day is an influential point far below the cloud. It belongs to a different situation, so we remove it and say so in the report. (c) No. The means of countries give an ecological correlation, and it does not tell what happens to one person. It also does not prove a cause.
:::

::: answer chk:crr-cause
(a) Towns with many fires buy more fire engines. (b) The size of the town: large towns have more fires and more fire engines. (c) No. The survey is an observational study, and both explanations fit the data without fire engines causing fires.
:::

## Exercises

::: solution exr:crr-direction
(a) Positive. A line is fair for young trees, but old trees grow slowly, so the cloud bends. (b) Negative, if everything else stays the same. (c) None. (d) The distance rises in childhood and falls in old age, so the cloud follows a curve with a top, and a line is a bad form.
:::

::: solution exr:crr-four
The means are $\bar{x} = \bar{y} = 2.5$, and both standard deviations are $\sqrt{5 / 4} = \sqrt{1.25}$. The deviations of $x$ are $-1.5, -0.5, 0.5, 1.5$, and those of $y$ are $-0.5, -1.5, 1.5, 0.5$. Each product of deviations is 0.75, so each product of z-scores is $\frac{0.75}{1.25} = 0.6$. The mean is $r = 0.6$.
:::

::: solution exr:crr-five
The means are $\bar{x} = \bar{y} = 6$. The deviations are $-4, -2, 0, 2, 4$ and $3, 1, 2, -2, -4$. The products add up to $-12 - 2 + 0 - 4 - 16 = -34$, with the mean $-6.8$. The squares give $\sigma_x^2 = \frac{40}{5} = 8$ and $\sigma_y^2 = \frac{34}{5} = 6.8$. So $r = \frac{-6.8}{\sqrt{8 \cdot 6.8}} = \frac{-6.8}{7.376} = -0.922$.

With the second formula: $\sum x_i y_i = 18 + 28 + 48 + 32 + 20 = 146$, so $\frac{1}{5} \sum x_i y_i - \bar{x}\bar{y} = 29.2 - 36 = -6.8$, and $r = -0.922$ again.
:::

::: solution exr:crr-match
(a) 0. (b) 0.99. (c) $-0.9$. (d) 0.3.
:::

::: solution exr:crr-units
(a) 0.8, since both factors are positive (@prop:crr-units). (b) $-0.8$, since the factor of the arm span is $-1$. (c) 0.8, by @prop:crr-swap.
:::

::: solution exr:crr-true
(a) False: the points of @ex:crr-parabola have $r = 0$, but $y$ is fixed by $x$. (b) False: by @prop:crr-units, $r$ does not change. (c) True: the strength is the closeness of $|r|$ to 1, and $0.8 > 0.6$. (d) False: by @thm:crr-line, the points lie on a rising line, such as $y = 2x + 5$, not on $y = x$.
:::

::: solution exr:crr-two-points
Two points with $x_1 \ne x_2$ lie on the line through them, with the slope $\frac{y_2 - y_1}{x_2 - x_1} \ne 0$. Also $\sigma_x > 0$ and $\sigma_y > 0$, since the values of each list differ. By @thm:crr-line, $r = 1$ when the slope is positive, that is when the larger $x$ goes with the larger $y$, and $r = -1$ otherwise.
:::

::: solution exr:crr-differences
The z-scores are $\frac{1}{\sqrt{2}}(-2, -1, 0, 1, 2)$ and $\frac{1}{\sqrt{2}}(-2, -1, 1, 0, 2)$. The differences are $0, 0, \frac{1}{\sqrt{2}}, -\frac{1}{\sqrt{2}}, 0$. Their squares add up to $\frac{1}{2} + \frac{1}{2} = 1$, with the mean $\frac{1}{5} = 0.2$. Also $2(1 - r) = 2(1 - 0.9) = 0.2$.
:::

::: solution exr:crr-spoil
Now $\bar{x} = 3$ and $\bar{y} = \frac{10}{5} = 2$. The deviations are $-2, -1, 0, 1, 2$ and $-1, 0, 1, 2, -2$. The products are $2, 0, 0, 2, -4$, with the sum 0. So $r = 0$. One point far from the line can change $r$ from 1 to 0.
:::

::: solution exr:crr-deviations
By @prop:sig-add and @prop:sig-factor,
$$ \sum_{i=1}^{n} (x_i - \bar{x})(y_i - \bar{y}) = \sum_{i=1}^{n} (x_i - \bar{x}) \, y_i - \bar{y} \sum_{i=1}^{n} (x_i - \bar{x}) . $$
The deviations add up to 0, as in the proof of @prop:zsc-mean-sd. So the last sum is 0. By @prop:crr-formula, $r = \frac{\frac{1}{n} \sum (x_i - \bar{x}) \, y_i}{\sigma_x \sigma_y}$.
:::

::: solution exr:crr-symmetric
Put the points in pairs $(\bar{x} + d, y)$ and $(\bar{x} - d, y)$. The products of the deviations of one pair are $d(y - \bar{y})$ and $-d(y - \bar{y})$, with the sum 0. A point on the line $x = \bar{x}$ has the product 0. So the sum of all the products is 0, and $r = 0$ by @prop:crr-formula. The parabola of @ex:crr-parabola has this property.
:::

::: solution exr:crr-classes
The deviations are $-2, 0, 2$ and $-6, -1, 7$, with the products adding up to $12 + 0 + 14 = 26$ and the mean $\frac{26}{3}$. Also $\sigma_x^2 = \frac{8}{3}$ and $\sigma_y^2 = \frac{86}{3}$. So $r = \frac{26 / 3}{\sqrt{8 \cdot 86} / 3} = \frac{26}{26.23} = 0.991$. This is an ecological correlation. It does not give the correlation for the pupils, which is likely much weaker, as in @ex:crr-schools.
:::

::: solution exr:crr-range
For the six days, $\bar{x} = 31.67$, $\sigma_x = 1.97$, $\bar{y} = 162$, $\sigma_y = 17.18$ and $r = 0.905$. The range of the temperatures is smaller, so the cloud is shorter along the line. The scatter about the line stays about the same, so the cloud looks rounder, and $r$ is smaller.
:::

::: solution exr:crr-confound
(a) The size of the town: large towns have more churches and more crimes. (b) The age: older children have larger hands and spell better. (c) The rain: on rainy days people buy umbrellas, and the roads are wet and dangerous.
:::

::: hint exr:crr-mean-point
The new pair has the deviations 0 and 0, so the sum of the products of the deviations does not change, and neither do the means. The sums of squares do not change either, so $\sigma_x^2$ becomes $\frac{n}{n + 1} \sigma_x^2$, and the same for $\sigma_y^2$. Put this into @prop:crr-formula. For the study data, the new $r$ is $\frac{45 / 6}{(5/6) \cdot 10} = 0.9$.
:::

::: hint exr:crr-sum-list
The mean of the $s_i$ is $\bar{x} + \bar{y}$, and $s_i - \bar{s} = (x_i - \bar{x}) + (y_i - \bar{y})$. Show that the mean of the products $(x_i - \bar{x})(s_i - \bar{s})$ is $\sigma^2 (1 + r)$ and that $\sigma_s^2 = 2\sigma^2 (1 + r)$. Then use @prop:crr-formula.
:::

::: hint exr:crr-cauchy
With the mean 0, the standard deviations are $\sigma_a = \sqrt{\frac{1}{n} \sum a_i^2}$ and $\sigma_b = \sqrt{\frac{1}{n} \sum b_i^2}$. Show that $r = \frac{\sum a_i b_i}{\sqrt{\sum a_i^2 \sum b_i^2}}$ and square the inequality $|r| \le 1$.
:::

::: hint exr:crr-zero-cases
Take $x = -2, -1, 0, 1, 2$ and $y = x^3 - cx$. With $\bar{x} = 0$ the condition for $r = 0$ is $\sum x_i y_i = 0$. Find $c$. One answer is $c = 3.4$, with the points $(-2, -1.2)$, $(-1, 2.4)$, $(0, 0)$, $(1, -2.4)$, $(2, 1.2)$.
:::

::: hint exr:crr-robinson
Inside one state or one division, many things besides color affect whether a person can read. In the mean of a large group, these other things average out, and the means keep mainly the difference between the regions. Think of what else differed between the regions in 1930, such as the schools. The means of larger groups keep less of the spread of the persons, so they lie closer to a line.
:::

::: hint exr:crr-quartet
Use the same five $x$-values in both lists. Then the means and the standard deviation of $x$ agree. By @prop:crr-formula, it remains to match $\sum y_i$, $\sum y_i^2$ and $\sum x_i y_i$: three equations for five unknowns. Fix two values of the second list where you want them, and solve for the others.
:::
