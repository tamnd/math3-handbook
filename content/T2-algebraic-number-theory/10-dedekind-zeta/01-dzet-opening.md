---
title: Leibniz and a class number
---

The series of Leibniz is
$$ 1 - \frac13 + \frac15 - \frac17 + \frac19 - \cdots = \frac{\pi}{4} . $$ {#eq:dzet-leibniz}
In this section we count the ideals of $\mathbb{Z}[i]$ in two ways. One count sees a disc, the other sees the primes, and together they prove @eq:dzet-leibniz.

## The first count: a disc

Let $I(X)$ be the number of nonzero ideals of $\mathbb{Z}[i]$ with norm at most $X$. Every ideal is principal, and $(\alpha)$ has the four generators $\alpha, i\alpha, -\alpha, -i\alpha$. The norm of $(x + yi)$ is $x^2 + y^2$. So $4I(X)$ is the number of points of $\mathbb{Z}^2$ other than $0$ in the disc of radius $\sqrt X$. This disc has the area $\pi X$, so we expect that $I(X)$ is about $\frac{\pi}{4}X$. For $X = 100$ the count is $79$, and $\frac{\pi}{4} \cdot 100 = 78.5\ldots$. The error is at most a constant times $\sqrt X$, since only the unit squares on the circle disturb the count. @thm:dzet-lattice-count makes this exact.

## The second count: the primes

Let $a_m$ be the number of ideals of norm $m$ in $\mathbb{Z}[i]$. Unique factorization into prime ideals gives $a_{mm'} = a_ma_{m'}$ for coprime $m$ and $m'$. A prime $p \equiv 1 \pmod 4$ has two prime ideals of norm $p$, so $a_{p^k} = k + 1$. A prime $p \equiv 3 \pmod 4$ has one prime ideal of norm $p^2$, so $a_{p^k}$ is $1$ for even $k$ and $0$ for odd $k$. For $p = 2$ we have $a_{2^k} = 1$. Let $\chi_{-4}$ be $1$, $0$, $-1$, $0$ on the classes $1$, $2$, $3$, $4$ modulo $4$. Then the three cases are one formula:
$$ a_m = \sum_{b \mid m} \chi_{-4}(b) . $$ {#eq:dzet-gauss-coefficients}
Both sides are multiplicative, and for $m = p^k$ the sum is $1 + \chi_{-4}(p) + \dots + \chi_{-4}(p)^k$.

Now we add over all $m \leq X$. The number $b$ divides $\lfloor X/b \rfloor$ of the $m \leq X$, so $I(X) = \sum_{b \leq X} \chi_{-4}(b)\lfloor X/b \rfloor$. We split the sum at $\sqrt X$.

- For $b \leq \sqrt X$ we replace $\lfloor X/b \rfloor$ by $X/b$. This changes the sum by at most $\sqrt X$.
- For $b > \sqrt X$ we count the pairs $(b, e)$ with $be \leq X$ and fix $e$ first. Here $e < \sqrt X$. The sum of $\chi_{-4}(b)$ over an interval has absolute value at most $1$. So this part has absolute value at most $\sqrt X$.

Hence $I(X) = X\sum_{b \leq \sqrt X} \chi_{-4}(b)/b + E$ with $\lvert E \rvert \leq 2\sqrt X$. We divide by $X$ and let $X$ grow. The first count gives the limit $\pi/4$, and the second count gives $1 - \frac13 + \frac15 - \cdots$. This proves @eq:dzet-leibniz.

## What the formula contains

The number $\pi/4$ is the area of a disc divided by the number of units. In another imaginary quadratic field $K$ of discriminant $d$ three more facts enter. The lattice $\mathcal{O}_K$ has a cell of area $\sqrt{\lvert d \rvert}/2$ and not $1$. There are $w$ roots of unity and not $4$. And there are $h$ ideal classes, each with its own lattice. This suggests
$$ \sum_{m=1}^{\infty} \frac{\chi_d(m)}{m} = \frac{2\pi h}{w\sqrt{\lvert d \rvert}} . $$ {#eq:dzet-imaginary}
For $d = -4$ we have $h = 1$ and $w = 4$, and the right side is $\pi/4$. The function $\chi_d$ is the character of Chapter 8 (@def:qfld-character), and it needs only the splitting of the primes. But the right side contains the class number.

::: example ex:dzet-two-series (Two more series)
For $d = -3$ we have $h = 1$ and $w = 6$, so the formula says
$$ 1 - \frac12 + \frac14 - \frac15 + \frac17 - \frac18 + \cdots = \frac{\pi}{3\sqrt3} = 0.604\ldots . $$
For $d = -23$ the sum of the first $1000$ terms $\chi_{-23}(m)/m$ is $1.96\ldots$. The right side is $h \cdot \pi/\sqrt{23} = 0.655\ldots \cdot h$. The integer $h$ that fits is $3$. So a sum over the primes and their splitting finds the class number of @ex:fcls-minus-23.
:::

In this chapter we prove a formula of this kind for every number field, in four steps.

1. The sums of the coefficients of a Dirichlet series determine its pole (@sec:dzet-series).
2. A large body contains about its volume divided by the covolume of lattice points (@sec:dzet-counting).
3. The ideals of one class are the points of a lattice in a cone (@sec:dzet-ideals).
4. Together this gives the pole of the zeta function of the field (@sec:dzet-formula).

::: check chk:dzet-opening
1. Find $I(10)$ for $\mathbb{Z}[i]$ from the points of $\mathbb{Z}^2$, and again from @eq:dzet-gauss-coefficients.
2. Which value does @eq:dzet-imaginary predict for $d = -8$, with $h = 1$ and $w = 2$? Write the first six terms of the series that are not $0$.
3. Why is the sum of $\chi_{-4}(d)$ over any interval of integers equal to $-1$, $0$ or $1$?
:::
