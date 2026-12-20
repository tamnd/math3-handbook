---
title: The p-adic distance
---

On the line, two integers are close when their difference is small. Number theory often uses another notion: two integers are close when their difference is divisible by a high power of a fixed prime $p$. In base 10 the numbers 1984 and 3984 agree in their last three digits, since $10^3$ divides their difference. With a prime in place of 10, this idea gives a metric on the rational numbers that is unlike any of the earlier ones.

## The p-adic valuation and absolute value

Fix a prime $p$ (@def:prime). By the fundamental theorem of arithmetic (@thm:fundamental-theorem-arithmetic), each nonzero integer $n$ is $n = p^k m$ with an integer $k \ge 0$ and an integer $m$ not divisible by $p$. We write $v_p(n) = k$, the exponent of $p$ in $n$. For a nonzero rational number $x = a/b$ with integers $a$ and $b$, we put
$$ v_p(x) = v_p(a) - v_p(b) . $$
This does not depend on the choice of $a$ and $b$. If $a/b = c/d$, then $ad = bc$, so $v_p(a) + v_p(d) = v_p(b) + v_p(c)$ by the uniqueness of the factorization, and this is $v_p(a) - v_p(b) = v_p(c) - v_p(d)$. The integer $v_p(x)$ is the [p-adic valuation]{.idx} of $x$: the exponent of $p$ in $x$, which is negative when $p$ divides the denominator.

::: definition def:ms-p-adic (p-adic absolute value)
The **p-adic absolute value** of a rational number $x$ is
$$ |x|_p = p^{-v_p(x)} \quad \text{for } x \ne 0 , \qquad |0|_p = 0 . $$
The **p-adic distance** of two rational numbers $x$ and $y$ is $|x - y|_p$.
:::

::: lean def:ms-p-adic
:::

So a rational number is $p$-adically small when its numerator is divisible by a high power of $p$. The powers $p, p^2, p^3, \dots$ have $|p^n|_p = p^{-n}$, which tends to 0, while the fraction $1/p^n$ has the large absolute value $p^n$.

::: example ex:ms-p-adic-values (Some p-adic absolute values)
1. $12 = 2^2 \cdot 3$, so $|12|_2 = \tfrac14$, $|12|_3 = \tfrac13$, and $|12|_p = 1$ for each prime $p \ge 5$.
2. $-\tfrac{63}{550} = -\tfrac{3^2 \cdot 7}{2 \cdot 5^2 \cdot 11}$, so its 3-adic absolute value is $\tfrac19$, its 5-adic absolute value is $25$, and its 2-adic absolute value is $2$.
3. The 2-adic distance of 1984 and 3984 is $|{-2000}|_2 = 2^{-4}$, since $2000 = 2^4 \cdot 5^3$. Their 5-adic distance is $5^{-3}$, and their 3-adic distance is 1.
:::

The $p$-adic absolute value shares the rules of the usual one, with a stronger triangle inequality.

::: proposition prop:ms-p-adic-rules (Rules of the p-adic absolute value)
For all rational numbers $x$ and $y$:

1. $|x|_p \ge 0$, and $|x|_p = 0$ only for $x = 0$;
2. $|xy|_p = |x|_p \, |y|_p$;
3. $|x + y|_p \le \max(|x|_p, |y|_p)$, with equality when $|x|_p \ne |y|_p$.
:::

::: proof
Rule 1 holds by the definition. For rule 2, let $x$ and $y$ be nonzero. Multiplying the fractions shows $v_p(xy) = v_p(x) + v_p(y)$, and then $p^{-v_p(xy)} = p^{-v_p(x)} p^{-v_p(y)}$.

For rule 3, the case where $x$, $y$ or $x + y$ is 0 is direct, so let all three be nonzero. Write $x = p^k a/b$ and $y = p^l c/d$ with integers $a$, $b$, $c$ and $d$ not divisible by $p$, and let $k \le l$. Then
$$ x + y = p^k \, \frac{ad + p^{l-k} bc}{bd} . $$
The numerator $ad + p^{l-k} bc$ is an integer and $p$ does not divide $bd$, so $v_p(x + y) \ge k = \min(v_p(x), v_p(y))$. This is the inequality. If $k < l$, then $p$ divides $p^{l-k} bc$ and not $ad$, so it does not divide the numerator, and $v_p(x + y) = k$. That is the case of equality.
:::

::: lean prop:ms-p-adic-rules
:::

By rule 3, with $x - y$ and $y - z$ in place of $x$ and $y$,
$$ |x - z|_p \le \max\big(|x - y|_p, |y - z|_p\big) \le |x - y|_p + |y - z|_p . $$
So the $p$-adic distance is a metric on $\mathbb{Q}$, and its triangle inequality holds in the stronger form with the maximum.

::: example ex:ms-2-adic-series (A series that converges to $-1$)
The partial sums of $1 + 2 + 4 + 8 + \cdots$ are $s_n = 1 + 2 + \dots + 2^{n-1} = 2^n - 1$. On the line they grow without bound. In the 2-adic distance,
$$ |s_n - (-1)|_2 = |2^n|_2 = 2^{-n} \to 0 . $$
So the partial sums come as close to $-1$ as we like in the 2-adic distance. The formula $1 + r + r^2 + \dots = 1/(1 - r)$ of the geometric series gives $-1$ for $r = 2$, and in this metric the formula holds. Which sequences converge depends on the metric, here in an extreme way.
:::

## Ultrametric spaces

::: definition def:ms-ultrametric (Ultrametric)
A metric $d$ on a set $X$ is an **ultrametric** when it satisfies the **ultrametric inequality**
$$ d(x, z) \le \max\big( d(x, y), d(y, z) \big) \qquad \text{for all } x, y, z \in X . $$
A metric space with an ultrametric is an **ultrametric space**.
:::

::: lean def:ms-ultrametric
:::

The ultrametric inequality implies the triangle inequality, since the maximum of two nonnegative numbers is at most their sum. The $p$-adic distance on $\mathbb{Q}$ is an ultrametric, and so is the discrete metric: if $x \ne z$, then $y$ differs from $x$ or from $z$, and the maximum on the right is 1. The usual distance on $\mathbb{R}$ is not, since $d(0, 2) = 2 > \max(d(0, 1), d(1, 2)) = 1$.

The geometry of an ultrametric space is strange to the eye trained on the plane. In it each triangle is isosceles, with the two equal sides at least as long as the third. Indeed, let $x$, $y$ and $z$ be three points, and say $d(x, y) \ne d(y, z)$, with $d(x, y) < d(y, z)$. The ultrametric inequality gives $d(x, z) \le d(y, z)$. It also gives $d(y, z) \le \max(d(y, x), d(x, z))$, and the maximum cannot be $d(x, y)$, which is less than $d(y, z)$. So $d(y, z) \le d(x, z)$, and $d(x, z) = d(y, z)$. Two of the three sides are always equal, and the third is not longer.

The balls of an ultrametric space are stranger still. For a point $a$ of a metric space and $r > 0$, @sec:ms-balls calls the set $B(a, r) = \{x \in X : d(a, x) < r\}$ the open ball, and the set $\overline{B}(a, r)$ of the points with $d(a, x) \le r$ the closed ball, of radius $r$ about $a$.

::: theorem thm:ms-ultrametric-balls (Balls in an ultrametric space)
Let $(X, d)$ be an ultrametric space.

1. Each point of a ball is a centre of it: if $b \in B(a, r)$, then $B(b, r) = B(a, r)$. The same holds for closed balls.
2. Two open balls are disjoint or one of them contains the other. The same holds for two closed balls.
:::

::: proof
For part 1, let $b \in B(a, r)$ and $x \in B(a, r)$. Then $d(b, x) \le \max(d(b, a), d(a, x)) < r$, so $x \in B(b, r)$. This shows $B(a, r) \subseteq B(b, r)$. Now $a \in B(b, r)$ by symmetry, so the same argument with $a$ and $b$ exchanged gives the other inclusion. For closed balls, replace $<$ by $\le$.

For part 2, let $B(a, r)$ and $B(b, s)$ have a common point $c$, and let $r \le s$. By part 1, $B(a, r) = B(c, r)$ and $B(b, s) = B(c, s)$. Since $r \le s$, $B(c, r) \subseteq B(c, s)$. So $B(a, r) \subseteq B(b, s)$. The proof for closed balls is the same.
:::

::: lean thm:ms-ultrametric-balls
:::

In the integers with the 2-adic distance, the closed ball of radius $2^{-k}$ about $a$ is the set of the integers $x$ with $2^k$ dividing $x - a$, the class $a + 2^k\mathbb{Z}$. Each such ball splits into two balls of half the radius, about $a$ and about $a + 2^k$. So the balls form a binary tree, as in @fig:ms-p-adic-tree, and two balls are nested when one lies below the other in the tree and disjoint otherwise.

::: figure fig:ms-p-adic-tree {fig=n3-ms-p-adic-tree width=0.95}
The closed 2-adic balls in $\mathbb{Z}$ as a binary tree. The root is $\mathbb{Z}$, the ball of radius 1 about each integer. A ball $a + 2^k\mathbb{Z}$ of radius $2^{-k}$ splits into the two balls $a + 2^{k+1}\mathbb{Z}$ and $a + 2^k + 2^{k+1}\mathbb{Z}$ of radius $2^{-k-1}$. Two balls are nested or disjoint, as @thm:ms-ultrametric-balls says.
:::

## Computing p-adic absolute values

To compute $|x|_p$ for $x = a/b$, divide $a$ by $p$ as long as the remainder is 0, then do the same for $b$.

::: algorithm alg:ms-p-adic-valuation (The p-adic valuation of a rational number)
1. given a prime $p$ and a rational number $x \ne 0$, written as $a/b$ in lowest terms with $b > 0$
2. set $k = 0$ and $m = |a|$; while $p$ divides $m$, set $m = m/p$ and $k = k + 1$
3. set $l = 0$ and $m = b$; while $p$ divides $m$, set $m = m/p$ and $l = l + 1$
4. return $v_p(x) = k - l$ and $|x|_p = p^{l - k}$
:::

In lowest terms $p$ divides at most one of $a$ and $b$, so one of the two loops stops at once. The Go package uses the integers and fractions of any size of the package `math/big`, so that the result is exact. The function `count` does steps 2 and 3:

```go file=examples/N3/padic/padic.go region=count
k := 0
q, r := new(big.Int), new(big.Int)
m := new(big.Int).Set(n)
for {
    q.QuoRem(m, p, r)
    if r.Sign() != 0 {
        return k
    }
    m.Set(q) // p divides m: divide it out
    k++
}
```

The tests compute the values of @ex:ms-p-adic-values and the distances of @ex:ms-2-adic-series for $n \le 40$. They also check the ultrametric inequality, with its case of equality, on thousands of random fractions.

::: check chk:ms-p-adic
1. Compute $|360|_2$, $|360|_3$, $|360|_5$ and $|360|_7$.
2. Compute the 3-adic distances $|\tfrac12 - 5|_3$ and $|\tfrac12 - \tfrac{1}{11}|_3$.
3. In the 3-adic distance on $\mathbb{Z}$, list the integers between $-10$ and $10$ in the closed ball of radius $\tfrac19$ about 4.
:::
