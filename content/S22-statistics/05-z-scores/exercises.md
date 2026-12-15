---
title: Exercises
---

::: exercise exr:zsc-compute {level=1}
A list has the mean 40 and the standard deviation 5.

(a) Find the z-scores of 50, 32.5 and 40. (b) Which values have the z-scores $-1.2$ and 2.4?
:::

::: exercise exr:zsc-five {level=1}
Find the mean, the standard deviation and the z-scores of the list 4, 6, 8, 10, 12. Check that the z-scores add up to 0.
:::

::: exercise exr:zsc-iq-style {level=1}
The scores of a large test follow a normal curve with the mean 100 and the standard deviation 15 (invented numbers). What percent of the scores are (a) below 85, (b) above 130, (c) between 85 and 115?
:::

::: exercise exr:zsc-rank {level=1}
In a class of 25, exactly 18 pupils have fewer points than Minh. What is Minh's percentile rank? Does Minh have 72% of the points?
:::

::: exercise exr:zsc-backwards {level=1}
Use the table of @sec:nor-areas backwards. Find $z$ with (a) $\Phi(z) = 0.80$, (b) $\Phi(z) = 0.95$, (c) $\Phi(z) = 0.10$.
:::

::: exercise exr:zsc-inches {level=2}
The heights of a group have the mean 165 cm and the standard deviation 8 cm. One inch is 2.54 cm. (a) Find the mean and the standard deviation in inches. (b) Find the z-score of 181 cm in both units.
:::

::: exercise exr:zsc-saved {level=2}
Pupils need on average 20 minutes for a task, with the standard deviation 4 minutes. The time limit is 30 minutes, and each pupil's time saved is $y = 30 - x$. (a) Find the mean and the standard deviation of the times saved. (b) A pupil needs 26 minutes. Find the z-score of the time needed and of the time saved.
:::

::: exercise exr:zsc-sprint {level=2}
In a school sports day, Hoa runs 100 metres in 12.1 seconds, where the mean is 12.9 s and the standard deviation 0.4 s. Hoa also jumps 5.9 m in the long jump, where the mean is 5.2 m and the standard deviation 0.35 m. In which event did Hoa do better, compared with the others? All numbers are invented.
:::

::: exercise exr:zsc-eggs {level=2}
The masses of eggs follow a normal curve with the mean 60 g and the standard deviation 5 g. (a) Eggs of 63 g or more are sold as large. What percent is that? (b) Find the 99th percentile of the masses.
:::

::: exercise exr:zsc-cutoff {level=2}
A firm gives a test with the mean 500 and the standard deviation 100, and the scores follow a normal curve. It invites the best 5% to an interview. Which score does a candidate need?
:::

::: exercise exr:zsc-squares {level=2}
Let $z_1, \dots, z_n$ be the z-scores of a list. Prove that $z_1^2 + z_2^2 + \dots + z_n^2 = n$.
:::

::: exercise exr:zsc-list-percentiles {level=2}
The homework times of S13 are 20, 22, 25, 27, 28, 30, 31, 33, 35, 37, 40, 44 minutes. (a) Find all the 75th percentiles of the list. Is the upper quartile 36 one of them? (b) Find the percentile rank of 33.
:::

::: exercise exr:zsc-rank-check {level=2}
Use the maths scores of @fig:zsc-opening: 41, 50, 50, 51, 53, 54, 54, 55, 56, 58, 60, 61, 61, 62, 66, 67, 70, 70, 75, 86, with the mean 60 and the standard deviation 10. (a) Find the percentile ranks of 75 and of 50 in the list. (b) Estimate them with the normal curve. (c) Which estimate is worse, and why can a list of 20 values disagree with the curve?
:::

::: exercise exr:zsc-quartile-test {level=2}
A list of 200 values has the mean 50 and the standard deviation 12. Its quartiles are 42 and 58 and its median is 50. Is the list close to normal by the test of the quartiles?
:::

::: exercise exr:zsc-iqr {level=2}
A list is close to normal and its interquartile range is 27. Estimate its standard deviation.
:::

::: exercise exr:zsc-plot-points {level=2}
A list has 10 values. Find $z_1$, $z_5$ and $z_{10}$ for its normal percentile plot.
:::

::: exercise exr:zsc-samuelson {level=3}
Let $z_1, \dots, z_n$ be the z-scores of a list with $n \ge 2$ values. Prove that $|z_i| \le \sqrt{n - 1}$ for each $i$. So in a list of 5 values, no value is more than 2 standard deviations from the mean.
:::

::: exercise exr:zsc-far-out {level=3}
Tukey also used outer fences, three interquartile ranges beyond the quartiles. For a normal curve, where do the outer fences lie, and what area lies outside them?
:::

::: exercise exr:zsc-uniform-plot {level=3}
The list $1, 2, 3, \dots, 20$ has the same number of values in each interval of equal length. Sketch its normal percentile plot. Where does it bend away from a line, and why?
:::

::: exercise exr:zsc-probable-error {level=4 source=miller2026q}
McAlister called the quartiles of a normal curve the "higher" and the "lower quartile", and noted that they match the probable errors of the astronomers. He also named the octiles, which cut the area into eight equal parts. (a) Show that a value of a normal list lies within one probable error $0.6745\sigma$ of the mean with the chance $\frac12$. (b) Find the octiles of a normal curve as $\mu + k\sigma$. (c) Find the IQR and the distance between the outer octiles in standard deviations, and their ratio.
:::

## Talk about it

1. Explain to a friend the difference between "Lan got 80% of the points" and "Lan is at the 80th percentile". Make up a test where both are true for different pupils.
2. Why does a z-score have no unit? Why is this useful when we compare a sprint and a long jump?
3. A newspaper writes that half of the pupils of a city are below the average. When is this true? Use the words mean, median and z-score in your answer.
4. Project. Find a real list of at least 30 values, for example the heights of your class or a data set from the free OpenIntro book [@diez2019]. Find the mean, the standard deviation, the median and the quartiles. Use the test of the quartiles and a normal percentile plot to decide whether the list is close to normal.
