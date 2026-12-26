---
title: The number pi
---

At school $\pi$ is the ratio of the circumference of a circle to its diameter. That needs the length of a curve, which we do not have. But $\pi$ also shows up in the sine and cosine: at school, $\cos(\pi/2) = 0$, and $\pi/2$ is the first positive zero of the cosine. We turn this around and use it as the definition. First we must show that the cosine has a first positive zero.

::: theorem thm:pi-well-defined (The first zero of cos)
The cosine has exactly one zero $z$ in the interval $[0, 2]$, and $\cos x > 0$ for $0 \le x < z$. Moreover $\sqrt 2 < z < 1.5925$.
:::

::: proof
By @eq:elem-sin-cos-bounds, $\cos 2 \le 1 - 2 + \tfrac{16}{24} = -\tfrac13 < 0$, while $\cos 0 = 1 > 0$. The cosine is continuous, so @thm:intermediate-value gives a zero in $(0, 2)$.

For $0 < x \le 2$, @eq:elem-sin-cos-bounds gives $\sin x \ge x - x^3/6 = x(1 - x^2/6) \ge x(1 - \tfrac46) > 0$. So $\cos' = -\sin < 0$ on $(0, 2]$, and by @prop:derivative-sign-monotone the cosine is strictly decreasing on $[0, 2]$. So it has only one zero $z$ there, and it is positive on $[0, z)$.

For the bounds, $\cos \sqrt 2 \ge 1 - \tfrac22 = 0$, and in fact $\cos \sqrt 2 > 0$, since in the alternating series the term $x^4/24$ is larger than the next one. The cosine is decreasing, so $z > \sqrt 2$. The quartic $1 - x^2/2 + x^4/24$ has its zero in $[0, 2]$ at $x^2 = 6 - 2\sqrt 3$, that is at $x = 1.59245$, and it is an upper bound for $\cos$. So $\cos 1.5925 < 0$, and $z < 1.5925$.
:::

::: lean thm:pi-well-defined
:::

::: definition def:pi (The number pi)
The number **pi** is $\pi = 2z$, where $z$ is the zero of the cosine in $[0, 2]$ from @thm:pi-well-defined. So $\cos(\pi/2) = 0$, and $2.828 < \pi < 3.185$.
:::

::: lean def:pi
:::

@fig:elem-first-zero-cos shows the proof: the two partial sums of the cosine series trap its zero. Two more terms of the series give, in the same way, $1.56990 < \pi/2 < 1.57083$, so $3.1398 < \pi < 3.1417$. The true value is $\pi = 3.14159265\dots$.

::: figure fig:elem-first-zero-cos {fig=n1-first-zero-cos width=0.8}
On $[0, 2]$ the cosine (colour) lies between the partial sums $1 - x^2/2$ (dashed) and $1 - x^2/2 + x^4/24$ (dotted) of its series. Their zeros $\sqrt 2 = 1.41421$ and $1.59245$ trap the zero $\pi/2 = 1.57080$ of the cosine.
:::

## Periodicity

From the zero of the cosine we get all the familiar values. By @prop:sin-sq-add-cos-sq, $\sin^2(\pi/2) = 1$, and $\sin(\pi/2) > 0$ by the proof above, so $\sin(\pi/2) = 1$. The addition formulas with $y = \pi/2$ give
$$ \sin\Bigl(x + \frac\pi2\Bigr) = \cos x , \qquad \cos\Bigl(x + \frac\pi2\Bigr) = -\sin x . $$ {#eq:elem-quarter-turn}
Apply this twice and four times:
$$ \sin(x + \pi) = -\sin x , \quad \cos(x + \pi) = -\cos x , \quad \sin(x + 2\pi) = \sin x , \quad \cos(x + 2\pi) = \cos x . $$ {#eq:elem-periodic}

::: proposition prop:elem-periodic (Periods and zeros)
1. $\sin$ and $\cos$ have the period $2\pi$, and no smaller positive period.
2. $\sin x = 0$ exactly when $x = k\pi$ for an integer $k$, and $\cos x = 0$ exactly when $x = \pi/2 + k\pi$.
3. $\sin \pi = 0$, $\cos \pi = -1$, $\sin(3\pi/2) = -1$ and $\cos(3\pi/2) = 0$.
:::

::: proof
Part 3 comes from @eq:elem-quarter-turn with $x = \pi/2$ and $x = \pi$. For part 2: the cosine is even and positive on $[0, \pi/2)$, so it is positive on $(-\pi/2, \pi/2)$. Since $\sin x = \cos(x - \pi/2)$ by @eq:elem-quarter-turn, the sine is positive on $(0, \pi)$. By $\sin(x + \pi) = -\sin x$, it is negative on $(\pi, 2\pi)$. So in $[0, 2\pi)$ the sine is zero only at 0 and $\pi$, and by periodicity its zeros are the $k\pi$. The zeros of $\cos x = \sin(x + \pi/2)$ follow. For part 1, the period $2\pi$ is in @eq:elem-periodic. If $p > 0$ is a period of $\sin$, then $\sin p = \sin 0 = 0$, so $p = k\pi$ with $k \ge 1$. For $p = \pi$, $\sin(x + \pi) = -\sin x$ differs from $\sin x$ at $x = \pi/2$; so $p \ge 2\pi$. The cosine is the same.
:::

::: lean prop:elem-periodic
:::

@fig:elem-sin-cos shows the two functions over two periods. The graph of $\cos$ is the graph of $\sin$ moved left by $\pi/2$, which is @eq:elem-quarter-turn.

::: figure fig:elem-sin-cos {fig=n1-sin-cos width=1}
$\sin x$ (colour) and $\cos x$ (dashed) on $[-2\pi, 2\pi]$, computed from their series. The zeros of the sine are the multiples of $\pi$, and those of the cosine are the odd multiples of $\pi/2$.
:::

## The circle

The point $(\cos t, \sin t)$ lies on the unit circle $x^2 + y^2 = 1$, by @prop:sin-sq-add-cos-sq. As $t$ runs from 0 to $2\pi$, the point runs once around the circle.

::: proposition prop:elem-circle (The unit circle)
For each point $(a, b)$ with $a^2 + b^2 = 1$ there is exactly one $t \in [0, 2\pi)$ with $(\cos t, \sin t) = (a, b)$.
:::

::: proof
On $[0, \pi]$ the cosine is continuous and strictly decreasing, since $\cos' = -\sin < 0$ on $(0, \pi)$, from $\cos 0 = 1$ to $\cos \pi = -1$. So there is exactly one $s \in [0, \pi]$ with $\cos s = a$, and $\sin s = \sqrt{1 - a^2} = |b|$, since $\sin s \ge 0$. If $b \ge 0$, take $t = s$. If $b < 0$, then $s \ne 0, \pi$; take $t = 2\pi - s \in (\pi, 2\pi)$, where $\cos t = \cos s = a$ and $\sin t = -\sin s = b$. For uniqueness: a $t \in [0, \pi]$ has $\sin t \ge 0$ and is fixed by $\cos t = a$; a $t \in (\pi, 2\pi)$ has $\sin t < 0$, and $2\pi - t \in (0, \pi)$ is fixed by $\cos(2\pi - t) = a$.
:::

::: lean prop:elem-circle
:::

@fig:elem-unit-circle shows the point for $t = 1$, at $(\cos 1, \sin 1) = (0.5403, 0.8415)$. In N2 we compute the length of the arc of the circle from $(1, 0)$ to $(\cos t, \sin t)$ and find that it is $t$. Then $t$ is the angle in radians, the circumference of the unit circle is $2\pi$, and the school definition of $\pi$ agrees with ours. Until then, the angle is the number $t$ of @prop:elem-circle.

::: figure fig:elem-unit-circle {fig=n1-unit-circle width=0.5}
The points $(\cos t, \sin t)$ for $t = k\pi/6$, $k = 0, \dots, 11$, on the unit circle, and the point for $t = 1$. Its horizontal leg has length $\cos 1$ and its vertical leg length $\sin 1$.
:::

## Computing sine

The method of @alg:exp-series works for the sine too, with the period in place of $\ln 2$. Write $x = k\pi/2 + r$ with an integer $k$ and $|r| \le \pi/4$. Then @eq:elem-quarter-turn, applied $k$ times, gives $\sin x$ as one of $\sin r$, $\cos r$, $-\sin r$, $-\cos r$, by the remainder of $k$ on division by 4.

::: algorithm alg:sin-series (sin by range reduction and the series)
1. input: a real $x$
2. set $k$ = the integer nearest to $x/(\pi/2)$, and $r = x - k\pi/2$, so $|r| \le \pi/4$
3. compute $\sin r$ and $\cos r$ from 12 terms of their series, added from the smallest to the largest
4. by the remainder of $k$ on division by 4, return $\sin r$, $\cos r$, $-\sin r$ or $-\cos r$
:::

::: lean alg:sin-series
:::

For $|r| \le \pi/4$ the first term left out is at most $(\pi/4)^{24}/24! = 4.9 \times 10^{-27}$. The Go function `Sin` stores $\pi/2$ as a sum of three `float64` numbers, for the reason given for $\ln 2$.

```go file=examples/N1/elementary/elementary.go region=sin
k := math.Round(x / (math.Pi / 2)) // x = k pi/2 + r with |r| <= pi/4
r := ((x - k*pio2A) - k*pio2B) - k*pio2C
s, c := sinCosSeries(r)
switch int(math.Mod(k, 4)+4) % 4 {
case 0:
    return s // sin(r)
case 1:
    return c // sin(r + pi/2) = cos r
case 2:
    return -s // sin(r + pi) = -sin r
default:
    return -c // sin(r + 3pi/2) = -cos r
}
```

The tests compare `Sin` with `math.Sin` at about 200000 points of $[-10^5, 10^5]$, and the largest error is 1 unit in the last place. Some values:

| $x$ | $k$ | $k \bmod 4$ | `Sin(x)` | units off `math.Sin` |
| ------ | ------ | -------- | ------------------------- | -------------- |
| 1 | 1 | 1 | $0.8414709848078965$ | 0 |
| 2 | 1 | 1 | $0.90929742682568171$ | 1 |
| 10 | 6 | 2 | $-0.54402111088936989$ | 0 |
| 100 | 64 | 0 | $-0.50636564110975879$ | 0 |
| 1000 | 637 | 1 | $0.82687954053200263$ | 0 |

::: check chk:elem-pi
1. Use @eq:elem-quarter-turn to find $\sin(5\pi/2)$ and $\cos(7\pi/2)$.
2. Why is $\sin x > 0$ for $0 < x \le 2$? Which inequality of the proof shows it?
3. For $x = 10$, find the $r$ of @alg:sin-series, and check $\sin 10 = -\sin r$.
:::
