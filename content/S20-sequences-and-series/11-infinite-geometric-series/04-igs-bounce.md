---
title: "Bouncing balls and repeated doses"
---

In Chapter 4 a ball fell from 2 m, and after each bounce it rose to $\frac34$ of the height it fell from. In the model it bounces for ever. Does it travel an endless distance? Does it bounce for an endless time?

## The distance of the ball

::: example ex:igs-ball (14 metres)
The ball falls 2 m. Then it rises 1.5 m and falls 1.5 m, rises 1.125 m and falls 1.125 m, and so on. Each height after the first fall is counted twice. The heights $1.5, 1.125, \dots$ form a geometric series with $a = 1.5$ and $r = \frac34$, so the total distance is (@fig:igs-bounce)
$$ 2 + 2\left(1.5 + 1.125 + \dots\right) = 2 + 2 \cdot \frac{1.5}{1 - \frac34} = 2 + 2 \cdot 6 = 14 \text{ m}. $$
:::

::: figure fig:igs-bounce {fig=s20-igs-bounce width=0.95}
The height of the ball against time, for the first eight bounces. Each arch is $\frac34$ as high as the one before and about $0.87$ times as long. The ball travels 14 m in all, and the bounces end after about $8.9$ s.
:::

The first fall is not counted twice, so do not put $a = 2$ in the formula for the whole path. A safe way is to write the first few distances, $2 + 1.5 + 1.5 + 1.125 + 1.125 + \dots$, and to find the geometric series in them.

## The time of the bounces

From physics, a ball that falls $h$ metres from rest needs $\sqrt{2h/g}$ seconds, with $g \approx 9.8$ m/s², if we neglect the air. It needs the same time to rise $h$ metres after a bounce. The heights shrink by the factor $\frac34$, so the times shrink by the factor $q = \sqrt{3/4} \approx 0.866$.

::: example ex:igs-ball-time (The bounces end)
The first fall takes $t_0 = \sqrt{4/9.8} \approx 0.639$ s. Each bounce after it takes twice the time of one fall, and the bounces take $2t_0q$, $2t_0q^2$, and so on. The total time is
$$ t_0 + 2t_0\left(q + q^2 + \dots\right) = t_0\left(1 + \frac{2q}{1 - q}\right) \approx 0.639 \cdot 13.93 \approx 8.9 \text{ s}. $$
:::

So in the model the ball bounces an endless number of times in less than 9 s, and then it lies still. The ratio $q \approx 0.866$ is close to 1, so the series of times adds up slowly, but it has a sum because $q < 1$. A real ball stops earlier, because for tiny bounces the model fails.

## Repeated doses

A medicine leaves the body slowly. Suppose that a patient takes 80 mg each morning, and that in one day the body removes half of the medicine that is in it. After the first dose there is 80 mg. After the second dose there is $40 + 80 = 120$ mg, after the third $60 + 80 = 140$ mg, and so on (@fig:igs-dose).

::: figure fig:igs-dose {fig=s20-igs-dose width=0.95}
The mass of the medicine in the body over ten days, with 80 mg each morning and half of it removed in one day. Each jump is a dose. The tops $80, 120, 140, \dots$ approach the dashed line at 160 mg, and the lows before each dose approach 80 mg.
:::

Right after the dose of day $n$, the body holds the new dose, half of the dose before, a quarter of the dose before that, and so on back to the first dose. So it holds $80\left(1 + \frac12 + \dots + \frac{1}{2^{n-1}}\right)$ mg. These are partial sums of a geometric series with the sum $\frac{80}{1 - \frac12} = 160$.

::: proposition prop:igs-dose (The level of repeated doses)
A dose $D$ is taken at equal steps of time, and in one step the body keeps the fraction $f$ of the medicine, with $0 < f < 1$. Then right after the $n$-th dose the body holds $D \cdot \frac{1 - f^n}{1 - f}$. These amounts grow and stay below $\frac{D}{1 - f}$, and they get as close to it as we wish. Right before each dose the body holds $f$ times the amount after the dose before.
:::

::: proof
Right after dose $n$, dose $n$ is all there. Dose $n - 1$ has been kept for one step, so $fD$ is left of it, and dose $n - k$ has been kept for $k$ steps, so $f^kD$ is left. The sum is $D\left(1 + f + \dots + f^{n-1}\right) = D \cdot \frac{1 - f^n}{1 - f}$ by @thm:gsm-sum. Since $0 < f^n < 1$ and $f^n$ gets smaller with $n$, the amounts grow and stay below $\frac{D}{1 - f}$. The gap $\frac{Df^n}{1 - f}$ gets smaller than every positive number by @thm:gsq-size.
:::

Chapter 7 found the same level in another way. The amount after each dose follows the rule $a_{n+1} = fa_n + D$, and its fixed value is $p = \frac{D}{1 - f}$ (@prop:rcs-linear). The recursive rule looks at one day at a time. The series looks at each dose and follows it through the days.

::: example ex:igs-loading (A first dose that is larger)
A doctor wants the level 300 mg right after each dose, and the body keeps $f = 0.4$ of the medicine for one dose step. The dose must be $D = 300(1 - 0.4) = 180$ mg. With 180 mg from the start, the level reaches 300 mg only slowly: 180, 252, 280.8, .... A first dose of 300 mg gives the level at once: after one step $0.4 \cdot 300 = 120$ mg is left, and $120 + 180 = 300$ mg again.
:::

::: check chk:igs-bounce
1. A ball falls from 3 m and rises to 60 % of each fall. Find the total distance.
2. In the model of the dose, 50 mg is taken every 8 hours and 70 % of it is left after 8 hours. Which level do the amounts after each dose approach? Which level do the amounts before each dose approach?
:::
