---
title: "The mean inequality"
---

Two numbers have two natural averages. The average $\frac{a + b}{2}$, also called the arithmetic mean, is the number that gives the same sum when it replaces both: $\frac{a + b}{2} + \frac{a + b}{2} = a + b$. The [[geometric-mean|geometric mean]] $\sqrt{ab}$ gives the same product: $\sqrt{ab} \cdot \sqrt{ab} = ab$. For 4 and 9 the average is 6.5 and the geometric mean is 6. S15 proved in @prop:mm-mean that the average is never the smaller one. This section gives that fact its name, two pictures, and a version for more numbers.

## Two numbers

::: theorem thm:ieq-mean (The mean inequality for two numbers)
Let $a \ge 0$ and $b \ge 0$. Then
$$ \sqrt{ab} \le \frac{a + b}{2}, $$
and equality holds exactly when $a = b$.
:::

::: proof
The difference of the two sides is a square:
$$ \frac{a + b}{2} - \sqrt{ab} = \frac{a - 2\sqrt{a}\sqrt{b} + b}{2} = \frac{\left(\sqrt{a} - \sqrt{b}\right)^2}{2} \ge 0. $$
It is 0 exactly when $\sqrt{a} = \sqrt{b}$, that is, when $a = b$.
:::

We call this the **mean inequality**. Many books call it the AM-GM inequality, for arithmetic mean and geometric mean. Two other forms are often more convenient. Multiply by 2: $a + b \ge 2\sqrt{ab}$. Or square both sides and multiply by 4: $(a + b)^2 \ge 4ab$, which holds for all real $a$ and $b$, since $(a + b)^2 - 4ab = (a - b)^2$.

## Two pictures

The Greeks saw the mean inequality in a circle. Draw a segment $AB$ of length $a + b$, and mark the point $P$ on it with $AP = a$ and $PB = b$. Draw the semicircle on $AB$, and the perpendicular to $AB$ at $P$, which meets the semicircle at $C$. @fig:ieq-semicircle shows the picture.

::: figure fig:ieq-semicircle {fig=s24-ieq-semicircle width=0.8}
A semicircle on a diameter $AB$ of length $a + b$, here with $a = 4$ and $b = 1$. The perpendicular at $P$ has the height $PC = \sqrt{ab} = 2$, and the radius has the length $\frac{a + b}{2} = 2.5$. A half-chord is never longer than the radius.
:::

::: proposition prop:ieq-semicircle (The height in the semicircle)
In the semicircle of @fig:ieq-semicircle, the height $PC$ is $\sqrt{ab}$.
:::

::: proof
The angle $ACB$ is a right angle, since it stands on a diameter. In the right triangle $ACB$ the segment $CP$ is the altitude to the hypotenuse, so the triangles $APC$ and $CPB$ are similar. Both have a right angle at $P$, and the angle $PAC$ equals the angle $PCB$, since each is $90^\circ$ minus the angle $PCA$. So $\frac{AP}{PC} = \frac{PC}{PB}$, that is, $PC^2 = ab$.
:::

The radius of the semicircle is $\frac{a + b}{2}$. The height $PC$ is a half-chord, so it is at most the radius, and it equals the radius only when $P$ is the centre, that is, when $a = b$. This is the mean inequality, read off a circle.

A second picture uses areas. Lay four rectangles of sides $a$ and $b$ around a square, as in @fig:ieq-four-rectangles. They fit into a square of side $a + b$ and leave a hole of side $a - b$ (for $a \ge b$). So
$$ (a + b)^2 = 4ab + (a - b)^2 \ge 4ab, $$
with equality exactly when the hole vanishes, that is, when $a = b$.

::: figure fig:ieq-four-rectangles {fig=s24-ieq-four-rectangles width=0.45}
Four rectangles $a$ by $b$ around a square hole of side $a - b$, inside a square of side $a + b$. The areas give $(a + b)^2 = 4ab + (a - b)^2$.
:::

## Three and four numbers

The average and the geometric mean of $n$ numbers are
$$ \frac{a_1 + a_2 + \cdots + a_n}{n} \qquad \text{and} \qquad \sqrt[n]{a_1 a_2 \cdots a_n}. $$
The mean inequality holds for any number of terms. We prove it for four and then for three numbers. The trick for three, which is due to Cauchy, works for every $n$.

::: proposition prop:ieq-mean-four (Four numbers)
Let $a$, $b$, $c$ and $d$ be numbers that are not negative. Then
$$ \sqrt[4]{abcd} \le \frac{a + b + c + d}{4}, $$
with equality exactly when $a = b = c = d$.
:::

::: proof
Use @thm:ieq-mean three times: on $a$ and $b$, on $c$ and $d$, and then on the two averages.
$$ \frac{a + b + c + d}{4} = \frac{1}{2}\left(\frac{a + b}{2} + \frac{c + d}{2}\right) \ge \frac{1}{2}\left(\sqrt{ab} + \sqrt{cd}\right) \ge \sqrt{\sqrt{ab}\sqrt{cd}} = \sqrt[4]{abcd}. $$
Equality in the last step needs $\sqrt{ab} = \sqrt{cd}$, and equality in the first step needs $a = b$ and $c = d$. Together these give $a = b = c = d$.
:::

::: theorem thm:ieq-mean-three (The mean inequality for three numbers)
Let $a$, $b$ and $c$ be numbers that are not negative. Then
$$ \sqrt[3]{abc} \le \frac{a + b + c}{3}, $$
with equality exactly when $a = b = c$.
:::

::: proof
Let $m = \frac{a + b + c}{3}$. If $m = 0$, then $a = b = c = 0$, and both sides are 0. Let $m > 0$. Apply @prop:ieq-mean-four to the four numbers $a$, $b$, $c$ and $m$. Their average is
$$ \frac{a + b + c + m}{4} = \frac{3m + m}{4} = m, $$
so $\sqrt[4]{abcm} \le m$. Raise both sides to the fourth power: $abcm \le m^4$. Divide by $m > 0$: $abc \le m^3$, and take the cube root. Equality holds exactly when $a = b = c = m$, that is, when $a = b = c$.
:::

The same two steps prove the mean inequality for every number $n$ of terms. The first step proves it for $n = 2, 4, 8, 16, \ldots$ by halving. The second proves it for the numbers in between by adding copies of the average, as in the proof of @thm:ieq-mean-three. @exr:ieq-cauchy-five asks for the case $n = 5$.

::: example ex:ieq-cube (A box and a cube)
A box has the sides $a$, $b$ and $c$, and the sum of the three sides is 30 cm. By @thm:ieq-mean-three, the volume $abc$ is at most $\left(\frac{30}{3}\right)^3 = 1000$ cm$^3$, and only the cube of side 10 reaches it.
:::

## A chain of four means

Besides the average and the geometric mean, two more means of positive numbers $a$ and $b$ appear in practice. The harmonic mean $\frac{2ab}{a + b}$ is the right average for rates, as the next example shows. The quadratic mean $\sqrt{\frac{a^2 + b^2}{2}}$ is the average for squares.

::: proposition prop:ieq-four-means (Four means)
For positive numbers $a$ and $b$,
$$ \frac{2ab}{a + b} \le \sqrt{ab} \le \frac{a + b}{2} \le \sqrt{\frac{a^2 + b^2}{2}}, $$
with equality in each place exactly when $a = b$.
:::

::: proof
The middle inequality is @thm:ieq-mean. For the left one, multiply the middle one by $\frac{2\sqrt{ab}}{a + b} > 0$: $\frac{2ab}{a + b} \le \sqrt{ab}$. For the right one, both sides are positive, so by @prop:ieq-squares we compare squares:
$$ \frac{a^2 + b^2}{2} - \frac{(a + b)^2}{4} = \frac{2a^2 + 2b^2 - a^2 - 2ab - b^2}{4} = \frac{(a - b)^2}{4} \ge 0. $$
Each difference is 0 exactly when $a = b$.
:::

::: example ex:ieq-round-trip (The average speed of a round trip)
A car drives 120 km to a town at 60 km/h and comes back at 40 km/h. The trip out takes 2 hours, and the trip back 3 hours. So 240 km take 5 hours, and the average speed is 48 km/h, not 50. In general, for the speeds $u$ and $v$ over the distance $s$ each way, the average speed is
$$ \frac{2s}{\frac{s}{u} + \frac{s}{v}} = \frac{2uv}{u + v}, $$
the harmonic mean. By @prop:ieq-four-means it is less than $\frac{u + v}{2}$ unless $u = v$. The slow part of the trip takes longer, so it counts more.
:::

::: pitfall pit:ieq-mean-negative (Only for numbers that are not negative)
The mean inequality needs numbers that are not negative. For $a = b = -1$ the geometric mean $\sqrt{1} = 1$ is larger than the average $-1$. In the same way, $x + \frac{1}{x} \ge 2$ holds for $x > 0$, but fails at $x = -1$, where the sum is $-2$. Check the signs before you use the inequality.
:::

::: check chk:ieq-am-gm
1. Find the average and the geometric mean of 2 and 18, and of 3, 9 and 27.
2. Prove that $a^2 + b^2 \ge 2ab$ for all real $a$ and $b$.
3. A cyclist rides up a hill at 10 km/h and down the same road at 30 km/h. What is her average speed?
4. Three numbers that are not negative have the sum 12. What is the largest possible value of their product?
:::
