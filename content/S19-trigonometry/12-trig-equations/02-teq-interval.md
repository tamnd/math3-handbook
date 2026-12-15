---
title: Solutions in an interval
---

Most problems ask for the solutions in an interval, such as $[0, 2\pi)$ or the hours of one day. The method has three steps:

1. sketch the graph and the line, and count the points where they meet;
2. find the general solution;
3. try the values $k = 0, \pm1, \pm2, \ldots$ and keep the solutions in the interval.

The number of solutions from step 3 must agree with the count from step 1.

## Equations with $kx$ or $x + c$

If the unknown appears as $2x$ or $x - \frac{\pi}{4}$, we first solve for this expression and then for $x$.

::: example ex:teq-double (The equation $\sin 2x = \frac{\sqrt3}{2}$)
Find the solutions in $[0, 2\pi)$.

The function $\sin 2x$ has the period $\pi$, so it makes two waves on $[0, 2\pi)$. Each wave meets the line $y = \frac{\sqrt3}{2}$ twice, as in @fig:teq-interval. We expect four solutions.

By @thm:teq-sine with $u = 2x$, $2x = \frac{\pi}{3} + 2k\pi$ or $2x = \frac{2\pi}{3} + 2k\pi$. So
$$ x = \frac{\pi}{6} + k\pi \qquad \text{or} \qquad x = \frac{\pi}{3} + k\pi . $$
The values $k = 0$ and $k = 1$ give $\frac{\pi}{6}$, $\frac{\pi}{3}$, $\frac{7\pi}{6}$ and $\frac{4\pi}{3}$. Other values of $k$ give numbers outside $[0, 2\pi)$.
:::

::: figure fig:teq-interval {fig=s19-teq-interval width=0.85}
The graph of $y = \sin 2x$ on $[0, 2\pi]$ and the line $y = \frac{\sqrt3}{2}$. They meet at four points.
:::

::: pitfall pit:teq-divide-late (Divide the period too)
In @ex:teq-double, the term $2k\pi$ becomes $k\pi$ after division by 2. If you write $x = \frac{\pi}{6} + 2k\pi$, you find only two of the four solutions in $[0, 2\pi)$.
:::

## The tide

Now we answer the question of the opening.

::: example ex:teq-tide (When can the boat enter?)
Let $u = \frac{2\pi(t - 3)}{12.4}$. The equation is $\cos u = -\frac{0.7}{1.9}$, and a calculator gives $\beta = \arccos\left(-\frac{0.7}{1.9}\right) \approx 1.9481$. By @thm:teq-cosine, $u = \pm\beta + 2k\pi$. Multiply by $\frac{12.4}{2\pi}$ and add 3:
$$ t \approx 3 \pm 3.8446 + 12.4k . $$
In $[0, 24]$ this gives $t \approx 6.84$, $11.56$, $19.24$ and $23.96$, which agrees with the four points of @fig:teq-tide. The depth is less than 2 m from about 6:51 to 11:33 and from about 19:15 to 23:57. The boat can enter at all other times of the day.
:::

## Equal values

Often both sides of an equation are values of the sine, as in $\sin 3x = \sin x$. Then we do not need the arcsine.

::: proposition prop:teq-equal (Equal sines and equal cosines)
For all real numbers $u$ and $v$:

(a) $\sin u = \sin v$ exactly when $u = v + 2k\pi$ or $u = \pi - v + 2k\pi$ for a whole number $k$;

(b) $\cos u = \cos v$ exactly when $u = \pm v + 2k\pi$ for a whole number $k$.
:::

::: proof
(a) Let $a = \sin v$ and $\alpha = \arcsin a$. By @thm:teq-sine, $v$ is in one of the two lists of @eq:teq-sine. If $v = \alpha + 2m\pi$, the lists for $v$ are the lists for $\alpha$. If $v = \pi - \alpha + 2m\pi$, then $\alpha = \pi - v + 2m\pi$, and the two lists change places. In both cases @thm:teq-sine gives (a). The proof of (b) is the same, with @thm:teq-cosine.
:::

::: example ex:teq-equal (The equation $\sin 3x = \sin x$)
By @prop:teq-equal, $3x = x + 2k\pi$ or $3x = \pi - x + 2k\pi$. The first gives $x = k\pi$, and the second gives $4x = \pi + 2k\pi$, so $x = \frac{\pi}{4} + \frac{k\pi}{2}$. In $[0, 2\pi)$ there are six solutions: $0$, $\pi$, $\frac{\pi}{4}$, $\frac{3\pi}{4}$, $\frac{5\pi}{4}$ and $\frac{7\pi}{4}$.
:::

An equation such as $\sin x = \cos 2x$ also fits, since $\cos 2x = \sin\left(\frac{\pi}{2} - 2x\right)$. Section 3 solves it in another way.

## Angles of a triangle

In a triangle, every angle lies in $(0, \pi)$. In this interval, $\sin A = a$ with $0 < a < 1$ has two solutions, $\alpha$ and $\pi - \alpha$. For example, $\sin A = 0.6$ gives $A \approx 36.87^\circ$ or $A \approx 143.13^\circ$. This is why two sides and an angle opposite to one of them can give two triangles (@prop:law-ssa). The equation $\cos A = a$ has only one solution in $(0, \pi)$, namely $\arccos a$.

::: check chk:teq-interval
1. Find the solutions of $\cos 2x = \frac12$ in $[0, 2\pi)$. How many do you expect from a sketch?
2. Find the solutions of $\tan\left(x - \frac{\pi}{4}\right) = 1$ in $[0, 2\pi)$.
3. Solve $\cos 3x = \cos x$.
:::
