---
title: "Normal curves with any mean and standard deviation"
---

The bell of the coin tosses in @fig:nor-opening has its top at 50, and it is much wider and lower than the standard normal curve. In this section we get such a bell from the standard curve with two moves of S17: a stretch and a shift.

## Moving the standard curve

::: definition def:nor-normal (Normal curve)
Let $\mu$ be a number and $\sigma > 0$. The **normal curve** with the mean $\mu$ and the standard deviation $\sigma$ is the graph of
$$ f(x) = \frac{1}{\sigma} \, \varphi\left(\frac{x - \mu}{\sigma}\right) = \frac{1}{\sigma\sqrt{2\pi}} \, e^{-(x - \mu)^2/(2\sigma^2)} . $$
For $\mu = 0$ and $\sigma = 1$ it is the standard normal curve. A distribution of data, or of a random quantity, is normal when its density curve is a normal curve.
:::

The names "mean" and "standard deviation" of the curve come from data. When the histogram of a long list follows this curve, the list has a mean close to $\mu$ and a standard deviation close to $\sigma$. With calculus one defines the mean and the standard deviation of a density curve, and they are exactly $\mu$ and $\sigma$ (@rem:nor-mean).

::: theorem thm:nor-any (Every normal curve comes from the standard one)
Let $f$ be the normal curve with the mean $\mu$ and the standard deviation $\sigma$. Then:

1. a point $(z, q)$ lies on the standard normal curve exactly when the point $\left(\mu + \sigma z, \frac{q}{\sigma}\right)$ lies on the graph of $f$;
2. $f$ is symmetric about the line $x = \mu$, it is highest at $x = \mu$ with the height $\frac{1}{\sigma\sqrt{2\pi}}$, and it falls on both sides of $\mu$;
3. for every $x$, the area under the graph of $f$ to the left of $x$ is $\Phi\left(\frac{x - \mu}{\sigma}\right)$. In particular, the total area is 1.
:::

::: proof
1. Apply @thm:tr-combined to the function $\varphi$, with $a = \frac{1}{\sigma}$, $b = \frac{1}{\sigma}$, $h = \mu$ and $k = 0$. The function $g(x) = a\varphi\big(b(x - h)\big) + k$ is then $f$. The theorem says that $(z, q)$ lies on the graph of $\varphi$ exactly when $\left(\frac{z}{b} + h, aq + k\right) = \left(\sigma z + \mu, \frac{q}{\sigma}\right)$ lies on the graph of $f$.

2. For every $t$, $f(\mu + t) = \frac{1}{\sigma}\varphi\left(\frac{t}{\sigma}\right)$ and $f(\mu - t) = \frac{1}{\sigma}\varphi\left(-\frac{t}{\sigma}\right)$. These are equal by @thm:nor-shape, part 2. The highest point $(0, \varphi(0))$ of the standard curve goes to $\left(\mu, \frac{\varphi(0)}{\sigma}\right)$ by part 1. The map $z \mapsto \mu + \sigma z$ keeps the order of numbers, because $\sigma > 0$, so the curve falls on both sides of $\mu$ as $\varphi$ falls on both sides of 0.

3. Put $z = \frac{x - \mu}{\sigma}$, so that $x = \mu + \sigma z$. By part 1, the move $(u, y) \mapsto \left(\mu + \sigma u, \frac{y}{\sigma}\right)$ sends the region under the standard curve to the left of $z$ onto the region under $f$ to the left of $x$. This move multiplies every width by $\sigma$ and every height by $\frac{1}{\sigma}$, and then shifts. So it sends a rectangle with the sides $w$ and $v$, parallel to the axes, to a rectangle with the sides $\sigma w$ and $\frac{v}{\sigma}$, which has the same area $wv$. The region under a curve can be filled with thin rectangles, as the bars of a histogram, with an error in the area as small as we like. Each rectangle keeps its area, so the region keeps its area too. Thus the area to the left of $x$ is $\Phi(z)$. As $x$ grows, $z$ grows, and $\Phi(z)$ comes as close to 1 as we like, so the total area is 1.
:::

@fig:nor-moves shows the effect of the two numbers. A change of $\mu$ moves the curve to the left or the right and does not change its shape. A larger $\sigma$ makes the curve wider by the factor $\sigma$ and lower by the same factor, so that the area stays 1.

::: figure fig:nor-moves {fig=s22-nor-moves width=0.95}
Three normal curves. The dashed curve is the standard normal curve. The curve with $\mu = 3$ and $\sigma = 1$ is the same curve moved 3 to the right. The curve with $\mu = 0$ and $\sigma = 2$ is twice as wide and half as high.
:::

## Areas from the standard curve

Part 3 of @thm:nor-any is the tool for every question about a normal distribution. To find a proportion, turn each $x$ into $z = \frac{x - \mu}{\sigma}$, the number of standard deviations from $x$ to the mean. Then use $\Phi$ and the rules of @prop:nor-rules.

::: example ex:nor-rice (Bags of rice)
A machine fills bags of rice. The masses of the bags follow a normal curve with the mean 1000 g and the standard deviation 8 g. These numbers are invented.

(a) What proportion of the bags has less than 990 g? Here $z = \frac{990 - 1000}{8} = -1.25$, and $\Phi(-1.25) = 1 - \Phi(1.25) = 1 - 0.8944 = 0.1056$. About 10.6% of the bags are below 990 g.

(b) What proportion lies between 990 g and 1010 g? The two values have $z = -1.25$ and $z = 1.25$, so the proportion is $2\Phi(1.25) - 1 = 0.7887$, about 79%.

(c) What proportion has more than 1016 g? Here $z = \frac{16}{8} = 2$, and $1 - \Phi(2) = 0.0228$, about 2.3%.
:::

## The 68-95-99.7 rule

::: corollary cor:nor-rule (Within one, two and three standard deviations)
For a normal distribution with the mean $\mu$ and the standard deviation $\sigma$, and for $k > 0$, the proportion between $\mu - k\sigma$ and $\mu + k\sigma$ is $2\Phi(k) - 1$. For $k = 1, 2, 3$ it is $0.6827$, $0.9545$ and $0.9973$.
:::

::: proof
The two ends have $z = \frac{(\mu \pm k\sigma) - \mu}{\sigma} = \pm k$. By @thm:nor-any, part 3, and @prop:nor-rules, part 4, the proportion between them is $\Phi(k) - \Phi(-k) = 2\Phi(k) - 1$. The three values come from $\Phi(1)$, $\Phi(2)$ and $\Phi(3)$ with more digits, as in @ex:nor-middle.
:::

In round numbers, this is the **68-95-99.7 rule**: about 68% of a normal distribution lies within one standard deviation of the mean, about 95% within two, and about 99.7% within three (@fig:nor-rule). It holds for every normal curve, whatever its mean and its standard deviation.

::: figure fig:nor-rule {fig=s22-nor-rule width=0.95}
The 68-95-99.7 rule. The darkest band, within one standard deviation of the mean, holds 68% of the area. Within two standard deviations lies 95%, and within three lies 99.7%.
:::

::: example ex:nor-rule-rice (The rule for the rice)
For the bags of @ex:nor-rice, about 68% have masses from 992 g to 1008 g, and about 95% from 984 g to 1016 g. The other 5% lie outside, half on each side by the symmetry, so about 2.5% of the bags have more than 1016 g. Part (c) of @ex:nor-rice gave 2.3%, because 95% is a rounded value of 0.9545.
:::

::: pitfall pit:nor-ninety-five (Two or 1.96)
The rule says "about 95% within 2 standard deviations". The exact proportion within 2 is 0.9545. The number of standard deviations that gives exactly 95% is 1.96, since $2\Phi(1.96) - 1 = 0.95$. For a quick estimate use 2. For the confidence intervals of Chapter 9 use 1.96.
:::

::: check chk:nor-any
1. Heights in a large group follow a normal curve with the mean 170 cm and the standard deviation 7 cm. What proportion is taller than 184 cm? Use the 68-95-99.7 rule.
2. For the same group, find the proportion from 163 cm to 180.5 cm with the table.
3. The normal curve with $\sigma = 0.5$ has the top at the height $\frac{2}{\sqrt{2\pi}} \approx 0.80$. Explain why this is not a mistake, though it is larger than the top of the standard curve.
:::
