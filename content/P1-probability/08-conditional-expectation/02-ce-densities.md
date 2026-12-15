---
title: Conditional densities
---

Two buses come to a stop. The first comes at the time $X$, and the second comes at the time $Y > X$. Suppose that $X$ and the gap $Y - X$ are independent exponential times with the rate 1 (@def:exponential-law). Then the product of their densities, $e^{-x} e^{-(y - x)}$, gives the pair $(X, Y)$ the joint density
$$ f_{X,Y}(x, y) = e^{-y} \quad \text{for } 0 < x < y , $$
and 0 elsewhere. You see the first bus at the time $X = 1$. What is now the law of $Y$?

@def:conditional-pmf does not apply. The event $\{X = 1\}$ has the probability 0, so $\mathbb{P}(Y \le y \mid X = 1)$ is a quotient $\frac00$. But a clock never measures an exact time. Suppose you know only that $X$ lies in a short interval $[x, x + h]$. That event has a positive probability, and for $y > x + h$ the definition of Chapter 2 gives
$$ \mathbb{P}(Y \le y \mid x \le X \le x + h) = \frac{\int_x^{x+h} \int_s^y e^{-t} \, dt \, ds}{\int_x^{x+h} \int_s^\infty e^{-t} \, dt \, ds} = \frac{e^{-x}(1 - e^{-h}) - h e^{-y}}{e^{-x}(1 - e^{-h})} = 1 - \frac{h}{1 - e^{-h}} \, e^{-(y - x)} . $$
As $h \to 0$, the factor $\frac{h}{1 - e^{-h}}$ tends to 1, and the probability tends to $1 - e^{-(y - x)}$. This limit is the distribution function of $x$ plus an exponential time with the rate 1, as the model promised. Its density is $e^{-(y - x)}$ for $y > x$.

Compare this with the joint density on the line $X = x$. The slice $y \mapsto f_{X,Y}(x, y) = e^{-y}$ has the right shape, but its area is $\int_x^\infty e^{-y} \, dy = e^{-x}$, not 1. This area is the marginal density $f_X(x)$ (@def:marginal). Divide the slice by its area, and you get $e^{-y}/e^{-x} = e^{-(y - x)}$, the limit above. @fig:ce-slice shows the cut and the rescaling.

::: figure fig:ce-slice {fig=p1-conditional-slice width=1}
A conditional density as a rescaled slice. (a) The joint density $e^{-y}$ on the region $0 < x < y$, darker where it is larger, and the cut at $x = 1$. (b) The slice $e^{-y}$ for $y > 1$ (grey) has the area $f_X(1) = e^{-1}$. Divided by this area, it becomes the conditional density $e^{-(y-1)}$ (colour), with the area 1.
:::

## The definition

::: definition def:conditional-density (Conditional density)
Let $(X, Y)$ have the joint density $f_{X,Y}$ (@def:joint-density), and let $x$ be a point with $0 < f_X(x) < \infty$. The **conditional density** of $Y$ given $X = x$ is the function
$$ f_{Y \mid X}(y \mid x) = \frac{f_{X,Y}(x, y)}{f_X(x)} . $$
For a set $B$ of the line we write $\mathbb{P}(Y \in B \mid X = x) = \int_B f_{Y \mid X}(y \mid x) \, dy$.
:::

The last line is a definition, not a theorem: the left side has no meaning from Chapter 2. The computation with the short intervals is the reason for the definition, and the same computation works whenever $f_{X,Y}$ is continuous near the line $X = x$ (@exr:ce-slice-limit). Section 6 shows that we cannot drop the words "given $X = x$" and speak of conditioning on the event $\{X = x\}$ by itself, in the sense of Chapter 2.

::: proposition prop:ce-conditional-density (A conditional density is a density)
Let $0 < f_X(x) < \infty$, where $f_X(x) = \int f_{X,Y}(x, y) \, dy$. Then $f_{Y \mid X}(\cdot \mid x) \ge 0$ and $\int_{-\infty}^{\infty} f_{Y \mid X}(y \mid x) \, dy = 1$.
:::

::: proof
The quotient of a nonnegative number by a positive one is nonnegative, and $\int f_{Y \mid X}(y \mid x) \, dy = \frac{1}{f_X(x)} \int f_{X,Y}(x, y) \, dy = \frac{f_X(x)}{f_X(x)} = 1$.
:::

The formulas of Section 1 hold with integrals in place of sums. The multiplication rule is $f_{X,Y}(x, y) = f_X(x) \, f_{Y \mid X}(y \mid x)$. Integrate it over $x$ to get the law of total probability for densities,
$$ f_Y(y) = \int_{-\infty}^{\infty} f_{Y \mid X}(y \mid x) \, f_X(x) \, dx , $$
and divide to get Bayes's rule, $f_{X \mid Y}(x \mid y) = f_{Y \mid X}(y \mid x) \, f_X(x) / f_Y(y)$ for $f_Y(y) > 0$. Once more, a model often gives $f_X$ and $f_{Y \mid X}$ first, and the multiplication rule builds the joint density.

::: example ex:ce-density-examples (Conditional densities)
1. The two buses: $f_X(x) = e^{-x}$ for $x > 0$ and $f_{Y \mid X}(y \mid x) = e^{-(y - x)}$ for $y > x$. In the other direction, $f_Y(y) = \int_0^y e^{-y} \, dx = y e^{-y}$ for $y > 0$, so $f_{X \mid Y}(x \mid y) = \frac{e^{-y}}{y e^{-y}} = \frac1y$ for $0 < x < y$. Given the second bus at the time $y$, the first one came at a uniform time in $(0, y)$.
2. A point uniform in the unit disc has the density $\frac1\pi$ on the disc. Let $X$ be its first coordinate. Then $f_X(x) = \frac2\pi \sqrt{1 - x^2}$ on $(-1, 1)$, and given $X = x$ the second coordinate is uniform on the chord $\big(-\sqrt{1 - x^2}, \sqrt{1 - x^2}\big)$.
3. If $X$ and $Y$ are independent with densities, then $f_{X,Y}(x, y) = f_X(x) f_Y(y)$ (@thm:independence-product-density) and $f_{Y \mid X}(y \mid x) = f_Y(y)$.
:::

Here is a non-example. Let $X$ be uniform on $(0, 1)$ and $Y = X$. All the mass of the pair lies on the diagonal of the square, a set of area 0, so the pair has no joint density, and @def:conditional-density does not apply. Yet the answer is plain: given $X = x$, the variable $Y$ is the number $x$. Section 6 gives a definition that covers this case.

## Mixed pairs and Bayes's rule

The variable we condition on can be continuous while the other one is discrete, and the same rules hold with a sum on one side and an integral on the other. Here is a classic case. A coin has an unknown head probability $P$, and we model our ignorance by a uniform $P$ on $(0, 1)$. Given $P = p$, we toss the coin $n$ times, and the number of heads $K$ is binomial with $n$ trials and the probability $p$. Suppose all $n$ tosses show heads. By total probability,
$$ \mathbb{P}(K = n) = \int_0^1 p^n \, dp = \frac{1}{n + 1} , $$
and by Bayes's rule the conditional density of $P$ given $K = n$ is $p^n \cdot 1 / \frac{1}{n+1} = (n + 1) p^n$ on $(0, 1)$. The next toss is a head with the conditional probability
$$ \int_0^1 p \, (n + 1) p^n \, dp = \frac{n + 1}{n + 2} . $$
After ten heads in a row, a coin about which we knew nothing gives a head with the probability $\frac{11}{12}$.

## The conditional expectation given a value

::: definition def:ce-value-density (Conditional expectation given a value, with a density)
Let $(X, Y)$ have a joint density, and let $0 < f_X(x) < \infty$. If $\int |y| \, f_{Y \mid X}(y \mid x) \, dy < \infty$, the conditional expectation of $Y$ given $X = x$ is
$$ \mathbb{E}[Y \mid X = x] = \int_{-\infty}^{\infty} y \, f_{Y \mid X}(y \mid x) \, dy . $$
:::

As in Section 1, the result is a function $g(x) = \mathbb{E}[Y \mid X = x]$ of $x$, the regression function of $Y$ on $X$. For the two buses, $\mathbb{E}[Y \mid X = x] = \int_x^\infty y e^{-(y - x)} \, dy = x + 1$: the second bus comes on average one unit after the first, whenever the first one comes. And $\mathbb{E}[X \mid Y = y] = \frac{y}{2}$, the midpoint of $(0, y)$. These are the same two functions as for the four tosses of Section 1, by a coincidence of the two models.

::: example ex:ce-disc-regression (The height above the axis in a disc)
Take the point $(X, Z)$ uniform in the unit disc, and let $Y = |Z|$ be its distance to the horizontal axis. Given $X = x$, the variable $Z$ is uniform on the chord, so $Y$ is uniform on $\big[0, \sqrt{1 - x^2}\big]$. Hence
$$ \mathbb{E}[Y \mid X = x] = \frac{\sqrt{1 - x^2}}{2} \quad \text{for } -1 < x < 1 . $$
The regression function is a half ellipse with the height $\frac12$, as @fig:ce-regression shows.
:::

How would you see the regression function in data? A cloud of points $(x_i, y_i)$ has no two points with the same $x$, so you cannot average the $y_i$ at one $x$. But you can average the $y_i$ over the points whose $x_i$ fall in a short interval, a bin. With many points and short bins, the bin means trace the curve. The Go package `examples/P1/condmean` does this for the disc. It cuts $[-1, 1]$ into $k$ bins, and for each sample it adds $y$ to the sum of the bin of $x$:

```go file=examples/P1/condmean/condmean.go region=binning
sum := make([]float64, k)
cnt := make([]int, k)
for i := 0; i < n; i++ {
    x, y := Sample(rng)
    j := int((x + 1) / 2 * float64(k)) // the bin of x
    if j == k {
        j = k - 1 // x = 1 goes to the last bin
    }
    sum[j] += y
    cnt[j]++
}
```

The exact mean of $Y$ over a bin $[a, b)$ is $\mathbb{E}[Y \mid a \le X < b] = \int_a^b (1 - x^2) \, dx \big/ \big(2 \int_a^b \sqrt{1 - x^2} \, dx\big)$, by @exr:ce-binning-sim. With $10^5$ points, 10 bins and a fixed seed, the program prints the following for the right half of the disc; the left half is alike.

| bin | points | bin mean | exact bin mean | $g$ at the centre |
| --- | --- | --- | --- | --- |
| $[0, 0.2)$ | 12536 | 0.4957 | 0.4967 | 0.4975 |
| $[0.2, 0.4)$ | 12189 | 0.4780 | 0.4762 | 0.4770 |
| $[0.4, 0.6)$ | 11060 | 0.4320 | 0.4324 | 0.4330 |
| $[0.6, 0.8)$ | 8959 | 0.3577 | 0.3571 | 0.3571 |
| $[0.8, 1)$ | 5185 | 0.2277 | 0.2283 | 0.2179 |

The bin means agree with the exact bin means to about $0.002$, the size of the random error of a mean of 10000 points. In the last bin, the exact bin mean differs from $g$ at the centre by $0.01$, because $g$ bends fast near $x = 1$. So the bins must be short where $g$ changes fast, and long enough to hold many points.

::: figure fig:ce-regression {fig=p1-regression-curve width=1}
The regression function through a cloud of points. 600 points $(X, Y)$, where $(X, \pm Y)$ is uniform in the unit disc. The curve $\mathbb{E}[Y \mid X = x] = \frac12 \sqrt{1 - x^2}$ (colour) and the means of $Y$ over 10 bins of $X$ (squares). Given $X = x$, the points spread evenly from 0 up to the circle.
:::

::: pitfall pit:ce-density-not-probability (A conditional density is not a probability)
$f_{Y \mid X}(y \mid x)$ is a density in $y$, not the probability of $\{Y = y\}$, which is 0. It can be larger than 1: given $X = 0.99$ in the disc, the uniform law on $\big[0, \sqrt{1 - 0.99^2}\big] \approx [0, 0.14]$ has the density about 7. Also mind the support. In the bus example, $f_{Y \mid X}(y \mid x)$ is 0 for $y < x$, and $f_X(x)$ is the integral over $y > x$ only, not over all $y > 0$.
:::

::: check chk:ce-densities
1. Let $f_{X,Y}(x, y) = 2$ for $0 < y < x < 1$. Find $f_X$, $f_{Y \mid X}(\cdot \mid x)$ and $\mathbb{E}[Y \mid X = x]$.
2. Let $X$ be uniform on $(0, 1)$, and given $X = x$ let $Y$ be uniform on $(0, x)$. Write down $f_{X,Y}$, and find $f_Y$.
3. In the coin with the uniform head probability, find $\mathbb{P}(K = k)$ for $n = 1$ and $k = 0, 1$.
:::
