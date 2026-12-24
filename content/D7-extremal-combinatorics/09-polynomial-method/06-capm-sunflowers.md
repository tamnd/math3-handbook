---
title: Sunflowers in the cube
---

## Exactly two of three sets

In @sec:sunf-cube we asked how many subsets of $[n]$ we can choose without a [[sunflower]] with three petals. The bound there was only a little smaller than $2^n$. With slice rank we get a bound with a smaller base.

Three different sets $X, Y, Z$ form a sunflower if $X \cap Y = X \cap Z = Y \cap Z$ (@def:kkc-sunflower). In other words, no point lies in exactly two of the three sets. Indeed, if a point lies in $X \cap Y$ but not in $Z$, then $X \cap Y \ne X \cap Z$. Conversely, if no point lies in exactly two of them, then each point in two of the sets lies in all three, and so all three intersections are equal to $X \cap Y \cap Z$. This condition is a condition on each point $i \in [n]$, and a polynomial can check it.

We write a set $X \subseteq [n]$ as the vector $x \in \{0, 1\}^n$ with $x_i = 1$ exactly for $i \in X$. The number $x_i + y_i + z_i$ counts the sets that contain $i$. So the polynomial
$$ T(x, y, z) = \prod_{i=1}^{n} \big( 2 - x_i - y_i - z_i \big) $$ {#eq:capm-sunflower-polynomial}
with real coefficients is 0 if and only if some point lies in exactly two of the three sets.

::: theorem thm:capm-naslund-sawin (Naslund and Sawin)
Let $n \ge 1$, and let $\mathcal{F}$ be a family of subsets of $[n]$ without a sunflower with three petals. Then
$$ \lvert \mathcal{F} \rvert \le 3(n+1) \sum_{0 \le k \le n/3} \binom nk \le 3(n+1) \Big( \frac{3}{2^{2/3}} \Big)^n . $$
Here $\frac{3}{2^{2/3}} = 1.88988\ldots$, so $\lvert \mathcal{F} \rvert \le (1.89 + o(1))^n$ for $n \to \infty$.
:::

The plan is to split $\mathcal{F}$ by the size of the members. Among sets of one size, $T$ is a diagonal function.

::: proof
*One size.* For $0 \le a \le n$ let $\mathcal{F}_a$ be the family of the members of $\mathcal{F}$ with $a$ points. We show for $X, Y, Z \in \mathcal{F}_a$ that $T(x, y, z) \ne 0$ if and only if $X = Y = Z$.

If $X = Y = Z$, then each factor in @eq:capm-sunflower-polynomial is 2 or $-1$. So the product is not 0. Now let $T(x, y, z) \ne 0$. Then no point lies in exactly two of the three sets. If they were all different, they would form a sunflower. So two of them are equal, say $X = Y$. A point of $X \setminus Z$ would lie in exactly two of the sets, in $X$ and $Y$. So $X \subseteq Z$, and $X = Z$ because both sets have $a$ points.

By @lem:capm-diagonal over the field $\mathbb{R}$, the function $T$ on $\mathcal{F}_a \times \mathcal{F}_a \times \mathcal{F}_a$ has slice rank $\lvert \mathcal{F}_a \rvert$. The polynomial $T$ has total degree $n$, and each variable occurs in one factor only, with exponent 1. By @lem:capm-low-degree with $d = 1$ and $D = n$ the slice rank is at most $3N$. Here $N$ counts the $\alpha \in \{0, 1\}^n$ with at most $\frac n3$ ones. So
$$ \lvert \mathcal{F}_a \rvert \le 3 \sum_{0 \le k \le n/3} \binom nk . $$ {#eq:capm-one-level}

*All sizes.* There are $n + 1$ sizes $a = 0, 1, \dots, n$. The sum of @eq:capm-one-level over $a$ is the first inequality.

*The base.* For $0 < u \le 1$ and $k \le \frac n3$ we have $u^k \ge u^{n/3}$. So
$$ u^{n/3} \sum_{0 \le k \le n/3} \binom nk \le \sum_{k=0}^{n} \binom nk u^k = (1 + u)^n . $$
We divide by $u^{n/3}$ and take $u = \frac 12$. The sum is at most $\big( 2^{1/3} \cdot \frac 32 \big)^n = \big( \frac{3}{2^{2/3}} \big)^n$. The factor $3(n+1)$ has the $n$-th root $1 + o(1)$, and this gives the last claim.
:::

The choice $u = \frac 12$ is the best one: the derivative of $\log(1 + u) - \frac 13 \log u$ is $\frac{1}{1 + u} - \frac{1}{3u}$, which is negative for $u < \frac 12$ and positive for $u > \frac 12$. The theorem is due to E. Naslund and W. Sawin [@naslundsawin2017]. It proves the conjecture of Erdős and Szemerédi from @sec:sunf-cube for three petals.

::: pitfall pit:capm-one-size (Why we split by size)
On all subsets of $[n]$ the function $T$ is not diagonal. Take $X = Y = \emptyset$ and $Z = \{1\}$. No point lies in exactly two of them, and $T(x, y, z) = 1 \cdot 2^{n-1} \ne 0$. But the three sets are not equal, and they are not a sunflower either, because only two of them are different. This happens for all $X = Y \subsetneq Z$. Two different sets of the same size cannot do this. So we use the lemma for each size separately and pay with the factor $n + 1$.
:::

::: example ex:capm-cube-numbers (From which $n$ on is the bound better than $2^n$?)
For $n = 10$ the bound is $3 \cdot 11 \cdot (1 + 10 + 45 + 120) = 5808$, more than $2^{10} = 1024$. For $n = 60$ it is still $1.23 \cdot 2^{60}$. The first $n$ for which it is smaller than $2^n$ is $n = 56$. It is also smaller for $n = 59$, $61$, $62$ and for all $n \ge 64$. The program checks for $n \le 110$ that $n = 63$ is the last exception. For $n \ge 102$ it follows from the closed form: $3(n+1) \big( \frac{3}{2^{5/3}} \big)^n < 1$ holds for $n = 102$, and the left side decreases from there on. For $n = 100$ the bound is $0.132 \cdot 2^{100}$, and for $n = 200$ it is less than $0.0006 \cdot 2^{200}$.

The bound of @cor:sunf-cube-log for $r = 3$ says nothing for $n \le 16128$. From below we have the families with about $1.442^n$ members of @ex:sunf-cube-lower. So there is a wide gap for three petals too.
:::

## More than three petals

Why not four petals? Four different sets are not a sunflower if some point lies in exactly two or exactly three of them. The polynomial must be 0 in both cases, so for each point $i$ it needs a factor of degree 2, for example $(2 - s_i)(3 - s_i)$ with $s_i = w_i + x_i + y_i + z_i$. The total degree is $2n$. One of the four parts of a monomial then has degree at most $\frac{2n}{4} = \frac n2$. But at least half of all $2^n$ monomials without squares have degree at most $\frac n2$. So the bound becomes at least $4 \cdot 2^{n-1}$, which says nothing. For $r \ge 5$ petals the factors need the degree $r - 2$, the share is $\frac{r-2}{r} n$, and this is even larger. Other ideas are needed there. @sec:sunf-cube names a preprint of 2026 that claims to have them.

::: check chk:capm-sunflowers
1. Compute $T(x, y, z)$ for $n = 3$ and the sets $\{1\}$, $\{2\}$, $\{3\}$, and then for $\{1, 2\}$, $\{1, 3\}$, $\{2, 3\}$. Which triple is a sunflower?
2. Let all members of $\mathcal{F}$ have the same size. Which factor can we drop in the bound?
3. Could we use the field $\mathbb{F}_2$ or $\mathbb{F}_3$ in place of $\mathbb{R}$ in the proof?
:::
