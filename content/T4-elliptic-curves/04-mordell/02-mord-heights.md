---
title: Heights on $\mathbb{Q}$ and on $E(\mathbb{Q})$
---

A height measures how many digits it takes to write a number down. For rational numbers the measure is the larger of the numerator and the denominator.

::: definition def:mord-height (Height of a rational number)
Write a rational number $x \neq 0$ as $p/q$ in lowest terms, with $q > 0$, and write $0 = 0/1$. Its height is
$$ H(x) = \max(|p|, q) , $$
and its logarithmic height is $h(x) = \log H(x)$.
:::

So $H(3) = 3$, $H(\tfrac{3}{5}) = 5$ and $H(-\tfrac{22}{7}) = 22$. The height does not see the size of $x$ as a real number. The numbers $\tfrac{1}{1000}$ and $1000$ both have height 1000, and $\tfrac{999}{1000}$, close to 1, has height 1000 too. Since $H(x) \geq 1$, the logarithmic height satisfies $h(x) \geq 0$.

::: proposition prop:mord-finite-height (Finitely many rationals of bounded height)
For every real $M \geq 1$, at most $(2M + 1)M$ rational numbers $x$ have $H(x) \leq M$. In particular, for every real $B$ the set $\{x \in \mathbb{Q} : h(x) \leq B\}$ is finite.
:::

::: proof
If $x = p/q$ in lowest terms has $H(x) \leq M$, then $p$ is one of the $2\lfloor M \rfloor + 1$ integers in $[-M, M]$, and $q$ one of the $\lfloor M \rfloor$ integers in $[1, M]$. Different $x$ give different pairs $(p, q)$. For the second claim take $M = e^B$.
:::

The bound is crude, and the true counts are smaller. Three rationals have height at most 1, namely $-1$, $0$ and $1$. Seven have height at most 2, and 127 have height at most 10 (@fig:mord-rationals).

::: figure fig:mord-rationals {fig=t4-mord-rationals width=0.95}
The 127 rationals of height at most 10 on the interval $[-10, 10]$, with the taller ticks at the smaller heights. They crowd near small fractions with small denominators and thin out toward $\pm 10$. Every bounded height gives a finite set.
:::

## The naive height of a point

A point of $E(\mathbb{Q})$ other than $O$ has a rational $x$-coordinate. The height of that coordinate is the first height on $E(\mathbb{Q})$.

::: definition def:mord-naive-height (Naive height)
Let $E$ be an elliptic curve over $\mathbb{Q}$ given by a Weierstrass equation. The **naive height** of a point $P \in E(\mathbb{Q})$ is
$$ h(P) = h(x(P)) = \log H(x(P)) \quad \text{for } P \neq O , \qquad h(O) = 0 . $$
:::

It depends on the equation, not only on the curve up to isomorphism. Section 4.4 shows that an admissible change of variables moves it by a bounded amount. Every point has $h(P) \geq 0$.

The first property of the plan in Section 4.1 follows from @prop:mord-finite-height. Each $x$ gives at most two points $(x, y)$, since $y$ solves a quadratic equation. So for every $B$ the set of points with $h(P) \leq B$ is finite, with at most $2(2e^B + 1)e^B + 1$ elements.

::: example ex:mord-37a-heights (The heights of the multiples on the curve of conductor 37)
On $y^2 + y = x^3 - x$ take $P = (0, 0)$. The multiples $nP$ for $n \leq 12$ have these $x$-coordinates and naive heights, the logarithms rounded to four places.

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $x(nP)$ | 0 | 1 | $-1$ | 2 | $\tfrac14$ | 6 | $-\tfrac59$ | $\tfrac{21}{25}$ | $-\tfrac{20}{49}$ | $\tfrac{161}{16}$ | $\tfrac{116}{529}$ | $\tfrac{1357}{841}$ |
| $H$ | 1 | 1 | 1 | 2 | 4 | 6 | 9 | 25 | 49 | 161 | 529 | 1357 |
| $h(nP)$ | 0 | 0 | 0 | 0.6931 | 1.3863 | 1.7918 | 2.1972 | 3.2189 | 3.8918 | 5.0814 | 6.2710 | 7.2130 |

So $h(5P) = \log 4$, the value the package below tests.
:::

The heights grow, but not like $n$. They grow like a multiple of $n^2$: $h(13P) = 8.2271$ and $h(20P) = 20.3433$, against $0.0511 \cdot 20^2 = 20.44$ (@fig:mord-height-growth). The doubling formula explains why. The $x$-coordinate of $2P$ is a quotient of two polynomials of degree 4 in $x(P)$, so doubling roughly raises the height to the fourth power, and $h$ grows by a factor near 4.

::: figure fig:mord-height-growth {fig=t4-mord-height-growth width=0.85}
The naive heights $h(nP)$ for $P = (0, 0)$ on $y^2 + y = x^3 - x$ and $1 \le n \le 20$, against the parabola $0.0511\,n^2$ of Section 4.7. The points scatter around the parabola by a bounded amount.
:::

## Computing naive heights

The package `examples/T4/height` computes heights with exact integers. It takes points and sums from the package `ellcurve` of Chapter 2 and does no curve arithmetic of its own.

::: algorithm alg:mord-naive (The naive height of a point)
Input: an elliptic curve $E$ over $\mathbb{Q}$ and a point $P \in E(\mathbb{Q})$.
1. if $P = O$: return 0
2. write $x(P) = p/q$ in lowest terms with $q > 0$
3. return $\log \max(|p|, q)$
:::

The logarithm of a large integer is taken from its leading 60 bits and its bit length, since a float cannot hold an integer of thousands of bits.

```go file=examples/T4/height/height.go region=naive
// Height is h(r) = log max(|p|, q) for r = p/q in lowest terms, q > 0.
func Height(r *big.Rat) float64 {
    p, q := new(big.Int).Abs(r.Num()), r.Denom() // big.Rat keeps p/q reduced
    if p.Cmp(q) > 0 {
        return LogAbs(p)
    }
    return LogAbs(q)
}

// Naive is the naive height h(P) = h(x(P)), with h(O) = 0.
func Naive(P ellcurve.Point[*big.Rat]) float64 {
    if P.Inf {
        return 0
    }
    return Height(P.X)
}
```

::: check chk:mord-heights
1. What are $H(\tfrac52)$ and $H(-\tfrac{10}{4})$?
2. Which rationals have height 1?
3. Which multiples $nP$ in @ex:mord-37a-heights have naive height 0, and why does this not contradict the first property of the plan?
:::
