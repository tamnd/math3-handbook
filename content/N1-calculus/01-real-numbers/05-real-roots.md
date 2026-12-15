---
title: Square roots and n-th roots
---

At school $\sqrt{2}$ is the number whose square is 2, and a calculator shows $1.4142135\dots$. Neither tells you that such a number exists. In $\mathbb{Q}$ it does not. We now prove that in $\mathbb{R}$ it does, and that each positive number has exactly one positive $n$-th root. The proof takes the set of @sec:rationals-not-enough, now as a set of real numbers, and shows that its supremum is the root.

## The proof by supremum

We need one algebraic fact. For numbers $0 \le a < b$ and an integer $n \ge 1$,
$$ b^n - a^n = (b - a)\bigl(b^{n-1} + b^{n-2}a + \dots + a^{n-1}\bigr) , $$
and each of the $n$ terms in the second factor is at most $b^{n-1}$. So
$$ 0 < b^n - a^n \le n\, b^{n-1} (b - a) . $$ {#eq:reals-power-difference}
In words: on $[0, b]$ the power $t^n$ grows by at most $n b^{n-1}$ times the growth of $t$. The left inequality says that $t \mapsto t^n$ is strictly increasing on the numbers $t \ge 0$.

::: theorem thm:reals-nth-root (Existence of n-th roots)
Let $x > 0$ be a real number and $n \ge 1$ an integer. There is exactly one real $y > 0$ with $y^n = x$.
:::

::: proof
Uniqueness follows from @eq:reals-power-difference: if $0 < y_1 < y_2$, then $y_1^n < y_2^n$, so at most one positive $y$ has $y^n = x$.

For existence, let $A = \{ t > 0 : t^n < x \}$. The set $A$ is nonempty: the number $t = x / (1 + x)$ satisfies $0 < t < 1$ and $t < x$, so $t^n \le t < x$. The set $A$ is bounded above by $1 + x$: if $t \ge 1 + x$, then $t > 1$, so $t^n \ge t > x$ and $t \notin A$. By completeness, $A$ has a supremum $y$, and $y \ge x/(1+x) > 0$. We show that $y^n < x$ and $y^n > x$ are both false.

Suppose $y^n < x$. Choose $h$ with $0 < h < 1$ and
$$ h < \frac{x - y^n}{n (y + 1)^{n-1}} . $$
By @eq:reals-power-difference with $a = y$ and $b = y + h$,
$$ (y + h)^n - y^n \le n (y + h)^{n-1} h \le n (y + 1)^{n-1} h < x - y^n . $$
So $(y + h)^n < x$ and $y + h \in A$. This contradicts that $y$ is an upper bound of $A$.

Suppose $y^n > x$. Let
$$ k = \frac{y^n - x}{n y^{n-1}} . $$
Then $0 < k < y$, since $y^n - x < y^n \le n y^n$. For each $t \ge y - k$ with $t < y$, @eq:reals-power-difference with $a = t$ and $b = y$ gives
$$ y^n - t^n \le n y^{n-1} (y - t) \le n y^{n-1} k = y^n - x , $$
so $t^n \ge x$ and $t \notin A$. Each $t \ge y$ has $t^n \ge y^n > x$ as well. So no element of $A$ is $\ge y - k$, and $y - k$ is an upper bound of $A$ smaller than $y$. This contradicts that $y$ is the least upper bound.

So $y^n = x$.
:::

::: lean thm:reals-nth-root
:::

We write the root as $\sqrt[n]{x}$ or $x^{1/n}$, and $\sqrt{x}$ for $n = 2$. We also set $\sqrt[n]{0} = 0$. With $x = 2$ and $n = 2$ the theorem gives a real number $\sqrt{2}$, and F1, Chapter 3 shows that it is not rational. So $\mathbb{R}$ is strictly larger than $\mathbb{Q}$, and the numbers of $\mathbb{R} \setminus \mathbb{Q}$ are the irrational numbers.

The proof copies the argument of @prop:reals-rationals-gap at one point. There, the numbers near the gap were used to show that no rational is the least upper bound. Here, the same estimates show that the supremum, which now exists, cannot be on either side of the root. So it is the root. @fig:reals-root-bisection (a) draws the set $A$ of the proof.

::: figure fig:reals-root-bisection {fig=n1-root-bisection width=1}
Two ways to the square root of 2. (a) The set $A = \{t > 0 : t^2 < 2\}$ is the part of the axis where the parabola $y = t^2$ stays below the line $y = 2$; its supremum is $\sqrt{2}$. (b) Bisection on $[1, 2]$: each step halves the interval and keeps the half that holds $\sqrt{2}$. The first seven intervals are drawn, from the top down.
:::

## Bisection

The proof gives no digits. Bisection gives as many as you want, in exact rational arithmetic. Start with an interval $[a, b]$ with $a^2 < 2 \le b^2$, say $[1, 2]$. Look at the midpoint $m$. If $m^2 < 2$, then the root lies in $[m, b]$; if not, it lies in $[a, m]$. Keep the half that holds the root and repeat.

::: algorithm alg:reals-bisection-sqrt (Bisection for a square root)
1. given $x > 0$ and $a < b$ with $a^2 < x \le b^2$
2. repeat $n$ times
3. | set $m = (a + b)/2$
4. | if $m^2 < x$ then set $a = m$, else set $b = m$
5. return $[a, b]$
:::

The steps keep the rule $a^2 < x \le b^2$, so the root $\sqrt{x}$ stays in $[a, b]$, by the uniqueness part of @thm:reals-nth-root. After $k$ steps the interval has length $(b - a)/2^k$. For $\sqrt{2}$ from $[1, 2]$ the first steps are:

| $k$ | $a_k$ | $b_k$ | $b_k - a_k$ |
| --- | --- | --- | --- |
| 0 | $1$ | $2$ | $1$ |
| 1 | $1$ | $3/2 = 1.5$ | $1/2$ |
| 2 | $5/4 = 1.25$ | $3/2$ | $1/4$ |
| 3 | $11/8 = 1.375$ | $3/2$ | $1/8$ |
| 4 | $11/8$ | $23/16 = 1.4375$ | $1/16$ |
| 5 | $45/32 = 1.40625$ | $23/16$ | $1/32$ |
| 6 | $45/32$ | $91/64 = 1.421875$ | $1/64$ |
| 7 | $181/128 = 1.4140625$ | $91/64$ | $1/128$ |

After seven steps we know that $1.4140 < \sqrt{2} < 1.4219$. Each step gives one more binary digit, so a decimal digit costs about $\log_2 10 \approx 3.3$ steps. Since $2^{-107} < 10^{-32}$, 107 steps give $\sqrt{2}$ to 30 decimal places with room to spare. The Go function `SqrtBisect` of the examples runs @alg:reals-bisection-sqrt with the exact rationals of `math/big`, so no rounding error enters. Its test checks the table above, and checks that the 110th interval gives $\sqrt{2} = 1.414213562373095048801688724210$ to 30 places.

```go file=examples/N1/bisection/sqrt.go region=bisect
lo, hi := new(big.Rat).Set(a), new(big.Rat).Set(b)
out := [][2]*big.Rat{{lo, hi}}
for k := 0; k < n; k++ {
    m := new(big.Rat).Add(lo, hi)
    m.Quo(m, two) // the midpoint
    sq := new(big.Rat).Mul(m, m)
    if sq.Cmp(x) < 0 {
        lo = m // m*m < x: the root lies to the right of m
    } else {
        hi = m // m*m >= x: the root is m or lies to its left
    }
    out = append(out, [2]*big.Rat{lo, hi})
}
return out
```

The fractions grow: the 110th endpoint has a denominator of about 34 digits. Exact arithmetic pays for its honesty with size. Chapter 6 runs bisection in floating point for any continuous function, and Chapter 13 compares it with faster methods.

Bisection also proves the theorem a second time, once we know that nested intervals whose lengths shrink to 0 meet in one point. That is the subject of the next section.

::: check chk:real-roots
1. Why does the set $A$ in the proof contain the number $x/(1+x)$?
2. Run two steps of @alg:reals-bisection-sqrt for $x = 3$ from $[1, 2]$.
3. How many steps of bisection from $[1, 2]$ give $\sqrt{2}$ to within $10^{-6}$?
:::
