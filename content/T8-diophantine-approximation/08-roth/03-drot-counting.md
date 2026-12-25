---
title: Most monomials are in the middle
---

For the auxiliary polynomial, each Taylor coefficient of small weight that must vanish is one linear condition. So we need to know how many points $I$ of the box $B = \{I \in \mathbb{Z}^m : 0 \leq i_h \leq d_h \text{ for all } h\}$ have a small weight $i_1/d_1 + \dots + i_m/d_m$. The box has $N = (d_1 + 1)\cdots(d_m + 1)$ points. The weight runs from $0$ to $m$, and the map $I \mapsto (d_1 - i_1, \dots, d_m - i_m)$ turns the weight $w$ into $m - w$. So the mean weight is $\frac m2$.

## The lemma

::: lemma lem:drot-counting (Counting lemma) {lean="none: Mathlib has Hoeffding's inequality for sums of independent variables, but not this count"}
Let $d_1, \dots, d_m$ be positive integers, and let $\varepsilon \geq 0$. The number of points $I \in B$ with
$$ \frac{i_1}{d_1} + \dots + \frac{i_m}{d_m} \leq \frac m2 - \varepsilon m $$ {#eq:drot-small-weight}
is at most $e^{-2\varepsilon^2m}N$.
:::

::: proof
Let $t \geq 0$, and write $w(I)$ for the weight of $I$. Each point with @eq:drot-small-weight has $t(\frac m2 - \varepsilon m - w(I)) \geq 0$, so it contributes at least $1$ to the sum
$$ S = \sum_{I\in B}e^{t(m/2 - \varepsilon m - w(I))} = e^{-t\varepsilon m}\prod_{h=1}^m\,\sum_{i=0}^{d_h}e^{t(1/2 - i/d_h)} , $$ {#eq:drot-moment}
and every other point contributes a positive number. Hence the number of these points is at most $S$. The sum over the box factors into a product, because $B$ is a product of the sets $\{0, \dots, d_h\}$ and the exponential of a sum is a product.

Fix $h$ and let $d = d_h$. The numbers $y_i = \frac12 - \frac id$ for $i = 0, \dots, d$ lie in $[-\frac12, \frac12]$, and $y_{d-i} = -y_i$. So their sum of exponentials is
$$ \sum_{i=0}^de^{ty_i} = \sum_{i=0}^d\cosh(ty_i) \leq (d + 1)\cosh\frac t2 \leq (d + 1)\,e^{t^2/8} . $$
The first inequality holds because $\cosh$ is even and increases on $[0, \infty)$. The second compares the power series term by term: $\cosh u = \sum_k u^{2k}/(2k)!$ and $e^{u^2/2} = \sum_k u^{2k}/(2^kk!)$, and $(2k)! \geq 2^kk!$.

So $S \leq e^{-t\varepsilon m + mt^2/8}N$. The exponent $-t\varepsilon m + mt^2/8$ is least at $t = 4\varepsilon$, where it is $-2\varepsilon^2m$.
:::

The proof is the *exponential moment method*, and the bound for one coordinate is Hoeffding's lemma for a bounded variable that is symmetric about its mean [@hoeffding1963]. In the language of probability we draw a point $I$ of $B$ at random, with all $N$ points equally likely. The coordinates $i_1, \dots, i_m$ are then independent, because the uniform measure on a finite product set is the product of the uniform measures on the factors. This is the factorization in @eq:drot-moment, and the lemma is a case of the Hoeffding inequality.

The bound does not depend on the $d_h$. The proof of Section 8.7 needs this, since it fixes $m$ first and the degrees last.

## The count for degrees ten

::: example ex:drot-count-ten (Ten in each coordinate)
Let all $d_h = 10$ and $\varepsilon = \frac1{10}$. Then @eq:drot-small-weight says $i_1 + \dots + i_m \leq 4m$. For $m = 2$ these are $1 + 2 + \dots + 9 = 45$ points. A program counts the other cases.

| $m$ | points with $\sum i_h \leq 4m$ | $N = 11^m$ | share | $e^{-2\varepsilon^2m}$ |
| --- | --- | --- | --- | --- |
| $2$ | $45$ | $121$ | $0.3719$ | $0.9608$ |
| $4$ | $4341$ | $14641$ | $0.2965$ | $0.9231$ |
| $8$ | $43792749$ | $214358881$ | $0.2043$ | $0.8521$ |
:::

The bound is far from the count: for $m = 40$ and $\varepsilon = \frac1{10}$ the share is $0.024$, and the bound is $0.449$. @fig:drot-counting shows both.

::: figure fig:drot-counting {fig=t8-drot-counting width=0.9}
The share of the points of the box $\{0, \dots, 10\}^m$ with $i_1 + \dots + i_m \leq 4m$, for $m = 1, \dots, 40$, on a logarithmic scale. The solid curve is the bound $e^{-m/50}$ of @lem:drot-counting with $\varepsilon = \frac1{10}$, and the dashed curve is the bound $10/m$ from Chebyshev's inequality.
:::

The variable $i_h/d_h$ has the variance $\frac{d_h + 2}{12d_h}$, which is $\frac1{10}$ for $d_h = 10$, and Chebyshev's inequality bounds the share by $\frac{m/10}{(m/10)^2} = \frac{10}m$. This is better than Hoeffding's bound for $13 \leq m \leq 127$, but it falls only like $\frac1m$ (@exr:drot-chebyshev).

## Why one and two variables are not enough

Each point of small weight gives a condition with coefficients in $\mathbb{Q}(\alpha)$, which is $n$ conditions with rational coefficients. For at most $\frac N2$ conditions on the $N$ unknowns we need a share of at most $\frac1{2n}$. For $m = 1$ the share is about $\frac12 - \varepsilon$, and for $m = 2$ it is about $\frac{(1 - 2\varepsilon)^2}2$. For $n \geq 2$ and small $\varepsilon$ both are above $\frac1{2n}$. With two variables one must give up the index $(\frac12 - \varepsilon)m$ and take a smaller one, and this gives Dyson's exponent $\sqrt{2n}$ (@eq:dsie-dyson-count). With many variables the share goes to $0$ for every fixed $\varepsilon > 0$.

::: check chk:drot-counting
1. Count the points of $\{0, \dots, 4\}^2$ with $i_1 + i_2 \leq 3$, and compare with the bound of @lem:drot-counting for $d_h = 4$, $m = 2$ and the right $\varepsilon$.
2. Which $m$ makes $e^{-2\varepsilon^2m} \leq \frac16$ for $\varepsilon = \frac1{10}$?
3. Where does the proof use that $y_{d-i} = -y_i$?
:::
