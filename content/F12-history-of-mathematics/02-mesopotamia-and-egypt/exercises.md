---
title: Exercises
---

Exercises 1 to 6 follow the scribes with their own numbers. Exercises 7 to 13 prove the facts that the sections state, and Exercises 14 to 16 need a longer argument or a program.

::: exercise exr:meso-reciprocals {level=1}
Find $1/8$, $1/9$, $1/16$ and $1/27$ in base sixty. Check the number of places of each with @eq:meso-places.
:::

::: exercise exr:meso-twenty-six {level=1}
List the 26 regular numbers from 1 to 60. Which of them have a reciprocal with three places?
:::

::: exercise exr:meso-scribe-steps {level=1}
Solve $x^2 + x = 1;6,40$ by the five steps of BM 13901 #1 (@sec:meso-cut-and-paste): break, make hold, join, take the side, tear out. Work in base sixty, and check the answer.
:::

::: exercise exr:meso-bm13901-two {level=1}
In BM 13901 #2 the area of a square less its side is $14,30$. Solve $x^2 - x = 14,30$ with the identity $(x - 1/2)^2 = x^2 - x + 1/4$, in the steps of the scribe, and check the answer 30.
:::

::: exercise exr:meso-rhind24-guess {level=1}
Solve Rhind 24 (@sec:meso-false-position) by false position with the guess 14, and then with the guess 1. Explain with @prop:meso-false-position why the answers agree.
:::

::: exercise exr:meso-moscow {level=1}
Follow the steps of the Moscow scribe for $a = 4$, $b = 2$ and $h = 6$, and then for $a = 6$, $b = 2$ and $h = 9$. Check both results with @eq:meso-frustum.
:::

::: exercise exr:meso-square-value {level=2}
Write $1;24,51,10$ as a fraction in lowest terms. Prove that its square is $1;59,59,59,38,1,40$, and that the square of $1;24,51,11$ is greater than 2.
:::

::: exercise exr:meso-577 {level=2}
Start @eq:meso-heron at $x_0 = 3/2$ and compute $x_1$ and $x_2$ as fractions. Show that $577/408$ cut after three sexagesimal places is $1;24,51,10$, and find its fourth place.
:::

::: exercise exr:meso-row-twelve {level=2}
Row 12 of Plimpton 322 comes from $x = 1;55,12$. Compute $(x + 1/x)/2$ and $(x - 1/x)/2$ in base sixty, multiply by $40,00$, and compare with the table of @sec:meso-plimpton-numbers. Then compute column I.
:::

::: exercise exr:meso-row-fifteen {level=2}
Row 15 comes from $x = 1;48 = 9/5$, where $p$ and $q$ are both odd. Compute $(p^2 - q^2, 2pq, p^2 + q^2)$ and reduce it. Then prove: if $p > q$ are odd with no common factor, then the greatest common divisor of the three numbers is 2.
:::

::: exercise exr:meso-under-45 {level=2}
Let $x > 1$ and $b/l = (x - 1/x)/2$. Prove that $b/l < 1$ if and only if $x < 1 + \sqrt 2$. Explain why no row of the kind in Plimpton 322 has the angle exactly $45^\circ$.
:::

::: exercise exr:meso-101 {level=2}
Prove that $2/n = 1/n + 1/(2n) + 1/(3n) + 1/(6n)$ for every $n \ge 1$. Compare the papyrus form of $2/101$ with the greedy form: which has the larger last denominator?
:::

::: exercise exr:meso-four-thirteenths {level=2}
Find the greedy forms of $4/13$ and $3/7$. Then prove that $4/13$ is not a sum of two different unit fractions.
:::

::: exercise exr:meso-frustum-cut {level=3}
A frustum has its square top of side $b$ centered above its square base of side $a$, at height $h$. Cut it into a box on the top, four prisms and four pyramids at the corners, and prove @eq:meso-frustum from the volumes of the pieces. Then use @prop:cyl-cavalieri to show that the formula still holds when the top is moved sideways in its plane.
:::

::: exercise exr:meso-121 {level=3}
Compute. Find the greedy form of $5/121$ with a program in exact integer arithmetic, and check that the five fractions add up to $5/121$. Then find an Egyptian fraction for $5/121$ with three terms.
:::

::: exercise exr:meso-38 {level=4}
Compute, open. List the pairs $p > q$ of regular numbers with no common factor, $q \le 60$ and $p/q \le 2;24$, in falling order of $p/q$. Check that there are 38, that the first 15 are the numbers $x$ of Plimpton 322, and that the list agrees with Table 8 of Mansfield and Wildberger [@mansfieldwildberger2017, pp. 405-406]. Then propose a rule that a scribe could have used to stop after 15 rows, and say what evidence would support it.
:::

## Talk about it

1. The scribes checked answers but did not prove rules. Is a check of every case that a scribe met a kind of proof?
2. The greedy rule always ends, but the papyrus does not always follow it. What could make a form better for a scribe than the greedy form?
3. Peet could not decide whether the 6 of the Moscow problem is a vertical or a slant height. How should a history book state a formula when the reading of one word is in doubt?
