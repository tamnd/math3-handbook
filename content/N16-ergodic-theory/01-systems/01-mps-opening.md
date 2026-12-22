---
title: An orbit that a computer gets wrong
---

The [[doubling-map|doubling map]] is $Tx = 2x \bmod 1$ on $[0, 1)$: it doubles $x$ and drops the integer part.

::: example ex:mps-tenth (Two orbits of 0.1)
Fractions give the exact orbit of $\frac{1}{10}$. It is $\frac{1}{10}, \frac15, \frac25, \frac45, \frac35$, and $T \frac35 = \frac15$. From the second point on it has the period $4$.

A computer stores $0.1$ as the nearest number with a mantissa of $53$ bits. This number is
$$ \frac{a}{2^{55}} , \qquad a = 3602879701896397 , $$
and $a$ is odd. The steps of the program make no error at all: a doubling changes the exponent, and the subtraction of $1$ is exact. So the program computes the exact orbit of $a / 2^{55}$. After $n$ steps the point is $(2^n a \bmod 2^{55}) / 2^{55}$, and this is $0$ exactly if $n \ge 55$.
:::

Each floating point number in $[0, 1)$ is of the form $a / 2^k$. So every orbit of this program ends at $0$, and a picture of it shows only the start.

Neither orbit shows what most points do. A point whose orbit reaches $0$ is of the form $a / 2^k$. A point whose orbit becomes periodic is rational, since $2^{n+p} x - 2^n x$ is an integer for some $n$ and $p \ge 1$. These points form a countable set, which has the measure $0$. Chapter 3 proves that the orbit of almost every point visits each interval with a frequency equal to its length.

## What stays the same

Take many points spread evenly on $[0, 1)$ and apply $T$ to all of them. Which points arrive in $[a, b)$? They come from two intervals of half the length (@fig:mps-preimage):
$$ T^{-1}[a, b) = \left[\tfrac{a}{2}, \tfrac{b}{2}\right) \cup \left[\tfrac{a + 1}{2}, \tfrac{b + 1}{2}\right) , \qquad m(T^{-1}[a, b)) = 2 \cdot \tfrac{b - a}{2} = b - a . $$ {#eq:mps-preimage}
So the share of the points in $[a, b)$ is the same before and after the step, and after every later step. Single points move without a visible rule, but the distribution of a cloud of points stays the same.

::: figure fig:mps-preimage {fig=n16-mps-preimage width=0.8}
The doubling map and the interval $J = [0.3, 0.7)$ on the vertical axis. Its preimage is the union of $[0.15, 0.35)$ and $[0.65, 0.85)$. Each part has half the length of $J$.
:::

::: pitfall pit:mps-images (Preimages, not images)
Test the preimage and not the image. The image of $[0, \frac12)$ under $T$ is $[0, 1)$, so $T$ does not keep the length of images. Preimages are the right sets for two reasons. They count the points that arrive, and they respect complements and unions. If $T$ is one-to-one and its inverse is measurable, the two tests agree.
:::

::: check chk:mps-opening
1. Find the orbits of $\frac17$ and of $\frac{1}{12}$ under the doubling map.
2. Let $x = a / 2^k$ with $a$ odd and $0 < a < 2^k$. After how many steps is the orbit at $0$?
3. Let $J = [\frac14, \frac12)$. Find $T^{-1}J$ and $TJ$, and their lengths.
:::
