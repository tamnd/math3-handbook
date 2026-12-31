---
title: Exercises
---

::: exercise exr:sdv-rms-list {level=1}
Find the root-mean-square of the numbers $-2$, 2, $-2$, 2 and of the numbers 0, 0, 0, 4. Which list has the larger root-mean-square, and which has the larger mean of the absolute values?
:::

::: exercise exr:sdv-small {level=1}
Find the mean and the SD of each list.

(a) 5, 5, 5, 5. (b) 4, 6, 8, 10, 12. (c) 0, 10.
:::

::: exercise exr:sdv-guess {level=1}
The pupils of a primary school are from 6 to 11 years old. Which number is the most likely SD of their ages: 0.2 years, 2 years or 20 years? Explain without a computation.
:::

::: exercise exr:sdv-bonus {level=1}
A test has the mean mark 58 and the SD 11. Give the new mean and SD in each case.

(a) Each mark gets 7 more marks. (b) Each mark is multiplied by 1.5. (c) Each mark $x$ becomes $100 - x$.
:::

::: exercise exr:sdv-cheb-read {level=1}
By the inequality of Chebyshev, at most what percent of any list lies 3 or more SDs from the mean? At least what percent lies within 1.5 SDs?
:::

::: exercise exr:sdv-buttons {level=1}
Find $\sigma$ and $s$ for the list 2, 4, 6. Which calculator button gives the larger number?
:::

::: exercise exr:sdv-table {level=2}
A survey of 20 families gives the number of children: 5 families have none, 8 have one, 5 have two and 2 have three. Find the mean and the SD of the number of children per family with the shortcut.
:::

::: exercise exr:sdv-add-mean {level=2}
A list of 9 values has the mean 30 and the SD 4. A tenth value, 30, is added. Find the new mean and the new SD.
:::

::: exercise exr:sdv-cheb-count {level=2}
A list of 200 values has the mean 50 and the SD 10.

(a) At most how many values lie outside the interval from 30 to 70, with the ends counted as outside?

(b) At most how many values lie 15 or more from the mean?
:::

::: exercise exr:sdv-q-min {level=2}
For the list 3, 5, 10, compute $\frac13 \sum (x_i - c)^2$ for $c = 0$, 5 and 6 directly. Then check the three answers with @prop:sdv-min.
:::

::: exercise exr:sdv-sample-est {level=2}
A sample of 5 apples has the masses 152, 160, 147, 171 and 155 g. Find the sample mean and $s$. Then find $\sigma$, and say which number estimates the SD of the mass of all the apples of the harvest.
:::

::: exercise exr:sdv-ozone-k {level=2}
The ozone readings have the mean 42.13 ppb and the SD 32.85 ppb. The highest reading is 168 ppb. How many SDs above the mean is it? What does the inequality of Chebyshev say about the number of readings at least this far from the mean, among the 116?
:::

::: exercise exr:sdv-two-groups {level=3}
Two classes of 10 students each have the mean marks 60 and 70, and both have the SD 5. Find the mean and the SD of all 20 marks.
:::

::: exercise exr:sdv-range {level=3}
Let a list have the smallest value $a$ and the largest value $b$. Prove that $\sigma \leq \frac{b - a}{2}$. Give a list for which equality holds.
:::

::: exercise exr:sdv-sharp {level=3}
Let $k \geq 1$ be a number for which $2k^2$ is a whole number. Find a list whose fraction of values at least $k$ SDs from the mean is exactly $\frac{1}{k^2}$.
:::

::: exercise exr:sdv-largest {level=3}
Prove that in each list some value lies at least one SD from the mean, that is, $|x_i - \bar{x}| \geq \sigma$ for some $i$.
:::

::: exercise exr:sdv-bienayme {level=4 source=bienayme1853}
Bienaymé stated the inequality with a distance $t$ in place of $k\sigma$.

(a) Prove that at most the fraction $\frac{\sigma^2}{t^2}$ of a list lies at the distance $t > 0$ or more from the mean.

(b) The 299 geyser waits have the variance 192.3. What does (a) give for the waits that differ from the mean 72.3 by 30 minutes or more? The waits run from 43 to 108 minutes; how many such waits are there in fact?

(c) Explain why the bound in (a) is weak for these data.
:::

## Talk about it

1. Explain to a friend why the SD squares the deviations, and why it then takes a square root. Use the list 1, 2, 4, 7, 11 and @fig:sdv-squares.
2. Find the two SD buttons on your calculator or in a spreadsheet. Test them on the list 1, 2, 3, and explain to the class which one gives 0.816 and why.
3. A small project with real data. Take the daily highest temperatures of one month, in degrees Celsius, for two cities from a national weather service. Compute the mean and the SD for each city. Say which city has the steadier weather, and check what percent of the days lie within one and within two SDs of the mean.
