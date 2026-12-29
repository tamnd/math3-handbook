---
title: Exercises
---

The exercises go from routine to open. Exercises 1 to 5 use the formulas of @sec:srcm-dating with numbers. Exercises 6 to 8 prove facts about the weighted mean in other ways than the text does. Exercises 9 to 14 apply the methods to real data, and Exercise 15 asks you to test a legend yourself.

::: exercise exr:srcm-age-075 {level=1}
A sample keeps 75 percent of the modern activity, so $F = 0.75$. Find its conventional radiocarbon age to the nearest year, with $\tau = 8032.93$.
:::

::: exercise exr:srcm-mean-life {level=1}
Show that $\tau = 5568/\ln 2$ is 8033 to the nearest year. Then show that after $\tau$ years the fraction left is $1/e$, and that @eq:srcm-age gives the age 5568 for $F = 1/2$.
:::

::: exercise exr:srcm-two-dates {level=1}
Two dates of one object are $1000 \pm 20$ and $1100 \pm 40$. Find the weights, the weighted mean $\bar{t}$ and its standard deviation $1/\sqrt{W}$.
:::

::: exercise exr:srcm-two-dates-t {level=1}
For the two dates of @exr:srcm-two-dates, compute $T$ from @eq:srcm-T. Do the two dates pass the test at the 5 percent level, with one degree of freedom?
:::

::: exercise exr:srcm-two-formula {level=1}
Prove that for two dates
$$ T = \frac{(t_1 - t_2)^2}{\sigma_1^2 + \sigma_2^2} . $$
Check the formula with the numbers of @exr:srcm-two-dates-t.
:::

::: exercise exr:srcm-least-squares {level=2}
Let $S(\theta) = \sum w_i (t_i - \theta)^2$ for a real number $\theta$. Prove that
$$ S(\theta) = T + W (\bar{t} - \theta)^2 . $$
Conclude that $\bar{t}$ is the only number that makes $S$ least, and that the least value of $S$ is $T$.
:::

::: exercise exr:srcm-cauchy-schwarz {level=2}
Prove part 1 of @prop:srcm-weighted-mean in a second way. Apply @thm:cauchy-schwarz to the vectors $(c_1 \sigma_1, \dots, c_k \sigma_k)$ and $(1/\sigma_1, \dots, 1/\sigma_k)$ of $\mathbb{R}^k$, and show that $\sum c_i^2 \sigma_i^2 \ge 1/W$ when $\sum c_i = 1$. Find when equality holds.
:::

::: exercise exr:srcm-two-forms {level=2}
Part 3 of @prop:srcm-weighted-mean gives a second form of $T$.

1. Compute $T$ for the dates of @exr:srcm-two-dates in both forms.
2. Prove that $T$ does not change when you add the same number $c$ to every $t_i$.
3. A computer keeps about 16 significant decimal digits. In the second form, the two terms for the Bakhshali ages are near $1.1 \times 10^{4}$ and their difference is near 11. How many significant digits of $T$ can you expect, and why does part 2 help a program?
:::

::: exercise exr:srcm-age-error {level=2}
In @ex:srcm-age-087 the laboratory measures $F = 0.87$. Find the standard deviation of the age for $\sigma_F = 0.0025$. What $\sigma_F$ gives an error of 10 years?
:::

::: exercise exr:srcm-copies {level=2}
Here is a model of copying. Each time a scribe copies a table, each number stays right with probability $0.99$, and the copies are independent.

1. Find the probability that one number is still right after 10 copies.
2. A table has 60 numbers. How many of them do you expect to be wrong after 10 copies?
3. Two copies descend from the original through two separate chains of 10 copies. Find the probability that both change a given number.
4. Name two facts about real scribes that this model leaves out.
:::

::: exercise exr:srcm-row-nine {level=2}
Row 9 of Plimpton 322 has 9 01 in column II and 12 49 in column III. In Robson's Table 6 its number is $x = 2;05$ [@robson2001, p. 186].

1. Write 9 01, 8 01 and 12 49 in base ten.
2. Show that $12\,49^2 - 8\,01^2$ is the square of $10\,00$, and that $12\,49^2 - 9\,01^2$ is not a square.
3. Write $x$ as a fraction $p/q$ in lowest terms and compute the triple $(p^2 - q^2, \, 2pq, \, p^2 + q^2)$.
4. Which of the two readings of column II does the rule support?
:::

::: exercise exr:srcm-recompute {level=2}
Compute. Run `go test -v` in examples/F12/sources and read the seven lines of TestSevenErrors.

1. Compare the seven lines with the table of @sec:srcm-recompute.
2. Suppose that a copy had 1 06 in place of 1 05 in column II of row 5, where $x = 2;15$. Predict the line that `Recompute` prints, and test your prediction.
3. In row 15, with $x = 1;48$, compute the multiples of the triple in columns II and III. Explain why the program prints "II or III" for this row and cannot decide.
:::

::: exercise exr:srcm-likelihood {level=3}
Suppose that $t_1, \dots, t_k$ are independent and normal, with the common mean $\theta$ and the standard deviations $\sigma_i$. The density of $t_i$ is
$$ f_i(x) = \frac{1}{\sigma_i \sqrt{2\pi}} \exp\left( -\frac{(x - \theta)^2}{2 \sigma_i^2} \right) . $$
The *likelihood* $L(\theta)$ is the product $\prod f_i(t_i)$, seen as a function of $\theta$. With $S$ as in @exr:srcm-least-squares, prove that $-2 \ln L(\theta) = C + S(\theta)$ for a number $C$ that does not depend on $\theta$. Conclude that $L$ is greatest at $\theta = \bar{t}$, and that
$$ 2 \ln \frac{L(\bar{t})}{L(\theta)} = W (\bar{t} - \theta)^2 . $$
Then explain in one or two sentences what part of $-2 \ln L$ the statistic $T$ is.
:::

::: exercise exr:srcm-bakhshali-t {level=3}
Compute. The Bakhshali report gives $T = 11.416$ for the five folios, and the table of @sec:srcm-dating gives $T = 11.45$.

1. Recompute $\bar{t}$, $1/\sqrt{W}$ and $T$ from the five published ages with a program, to four decimal places.
2. Prove that $\partial T / \partial t_j = 2 w_j (t_j - \bar{t})$.
3. Each published age is rounded to a whole year. Use part 2 to estimate by how much this rounding can change $T$, and compare with $11.447 - 11.416$.
4. Does the difference change the verdict of the test?
:::

::: exercise exr:srcm-open-legend {level=4}
Open. Choose a story about a mathematician that you have heard more than once. Find the oldest source of the story that you can open, and the oldest source that any author names. Compute the gap in years from the event to each source. Write a paragraph in the form of @sec:srcm-legends: the story, the source, the gap, the words of hearsay, and your verdict.
:::

## Talk about it

1. A legend can teach something true about mathematics even when the event did not happen. Should a history book tell legends at all, and if so, how?
2. A radiocarbon date gives the age of the bark. A critical edition gives the text of a lost original, and a restatement gives its content in our symbols. Which of the three is closest to a fact, and which is closest to an interpretation?
3. Robson reads Plimpton 322 as a teacher's list of problems, and the title of the paper of Mansfield and Wildberger calls it trigonometry. What new evidence would settle the question, and could such evidence exist?
