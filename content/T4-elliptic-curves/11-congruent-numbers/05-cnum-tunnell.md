---
title: Tunnell's theorem
---

The rank is hard to compute, and 2-descent can fail, as it does for $n = 17$ in @sec:tdsc-selmer. In 1983 Tunnell found a test that uses only a count of integer solutions of two equations in three variables [@tunnell1983].

::: definition def:cnum-tunnell-counts (Tunnell's counts)
For an integer $m \geq 1$ let
$$ A(m) = \#\{ (x, y, z) \in \mathbb{Z}^3 : x^2 + 2y^2 + 8z^2 = m \} , \qquad B(m) = \#\{ (x, y, z) \in \mathbb{Z}^3 : x^2 + 2y^2 + 32z^2 = m \} , $$
$$ C(m) = \#\{ (x, y, z) \in \mathbb{Z}^3 : x^2 + 4y^2 + 8z^2 = m \} , \qquad D(m) = \#\{ (x, y, z) \in \mathbb{Z}^3 : x^2 + 4y^2 + 32z^2 = m \} . $$
:::

Each count is finite, since $|x|$, $|y|$ and $|z|$ are at most $\sqrt m$. Signs count: a solution with $k$ nonzero coordinates stands for $2^k$ triples.

::: theorem thm:cnum-tunnell (Tunnell, stated)
Let $n \geq 1$ be a squarefree integer.

1. If $n$ is odd and congruent, then $A(n) = 2B(n)$.
2. If $n$ is even and congruent, then $C(n/2) = 2D(n/2)$.
3. Suppose the weak form of the conjecture of Birch and Swinnerton-Dyer holds for $E_n$: the rank is the order of vanishing of the L-function at $s = 1$. Then the converses of 1 and 2 hold.
:::

This is **Tunnell's theorem**. Read the other way, parts 1 and 2 give an unconditional test: if $A(n) \neq 2B(n)$ for odd $n$, or $C(n/2) \neq 2D(n/2)$ for even $n$, then $n$ is not congruent.

We do not prove it. Here is the route [@koblitz1993, Chapter IV]. Tunnell built two modular forms of weight $3/2$ whose coefficients at $n$ and at $n/2$ are $A(n) - 2B(n)$ and $C(n/2) - 2D(n/2)$, up to a factor. A theorem of Waldspurger relates the square of that coefficient to the value $L(E_n, 1)$ of the L-function of Chapter 12. So the coefficient vanishes exactly when $L(E_n, 1) = 0$. If $L(E_n, 1) \neq 0$, the theorem of Coates and Wiles on curves with complex multiplication gives rank 0, so $n$ is not congruent by @thm:cnum-congruent-rank. If $L(E_n, 1) = 0$, the conjecture predicts a positive rank.

The counts come from theta series. Expanding the product of three series, the coefficient of $q^m$ in
$$ \sum_{x \in \mathbb{Z}} q^{x^2} \sum_{y \in \mathbb{Z}} q^{2y^2} \sum_{z \in \mathbb{Z}} q^{8z^2} = \sum_{m \geq 0} A(m)\, q^m $$
is $A(m)$. With $q = e^{-\pi t}$ for $t > 0$, the left side is $\theta(t)\,\theta(2t)\,\theta(8t)$, for the [[theta-function|theta function]] of N5 (@def:gz-theta). Each theta factor is a form of weight $1/2$, which is how weight $3/2$ enters.

## Counting by hand

For $n = 1$, the only solutions of $x^2 + 2y^2 + 8z^2 = 1$ are $(\pm 1, 0, 0)$, and the same holds for $x^2 + 2y^2 + 32z^2 = 1$. So $A(1) = B(1) = 2$, and $A(1) \neq 2B(1)$. This is Fermat's theorem again: 1 is not congruent.

For $n = 17$, list $x^2 + 2y^2 + 8z^2 = 17$ by $z$.

- $z = 0$: $x^2 + 2y^2 = 17$ needs $y = \pm 2$ and $x = \pm 3$, which gives 4 solutions.
- $z = \pm 1$: $x^2 + 2y^2 = 9$ gives $(\pm 3, 0)$ and $(\pm 1, \pm 2)$, so $2 \cdot (2 + 4) = 12$ solutions.

So $A(17) = 16$. For $B(17)$ only $z = 0$ fits, since $32 > 17$, and $B(17) = 4$. As $16 \neq 8$, the number 17 is not congruent. This is the promise of @sec:tdsc-selmer: $E_{17}$ has rank 0, though its Selmer group has 16 elements. @fig:cnum-ellipsoid shows the 16 solutions.

::: figure fig:cnum-ellipsoid {fig=t4-cnum-ellipsoid width=0.8}
The ellipsoid $x^2 + 2y^2 + 8z^2 = 17$, in a projection with its three principal ellipses, and its 16 integer points. The four points $(\pm 3, \pm 2, 0)$ lie on the ellipse $z = 0$. The four points $(\pm 3, 0, \pm 1)$ and the eight points $(\pm 1, \pm 2, \pm 1)$ lie above and below it.
:::

For $n = 5$, $x^2 + 2y^2 = 5$ has no solution and $8z^2 \leq 5$ forces $z = 0$. So $A(5) = B(5) = 0$, and the equality holds, as it must for the congruent number 5. This is a case of a general fact.

::: proposition prop:cnum-tunnell-zero (The classes 5, 6 and 7)
If $n$ is odd and $n \equiv 5$ or $7 \pmod 8$, then $A(n) = B(n) = 0$. If $n \equiv 6 \pmod 8$, then $C(n/2) = D(n/2) = 0$.
:::

::: proof
Let $n$ be odd. In a solution of $x^2 + 2y^2 + 8z^2 = n$ or $x^2 + 2y^2 + 32z^2 = n$, the number $x$ is odd, so $x^2 \equiv 1 \pmod 8$. Also $2y^2 \equiv 0$ or $2 \pmod 8$, since $y^2 \equiv 0, 1, 4 \pmod 8$. So $n \equiv 1$ or $3 \pmod 8$. If $n \equiv 6 \pmod 8$, then $n/2 \equiv 3 \pmod 4$, while $x^2 + 4y^2 + 8z^2$ and $x^2 + 4y^2 + 32z^2$ are $\equiv x^2 \equiv 0$ or $1 \pmod 4$.
:::

So the criterion holds for every squarefree $n \equiv 5, 6, 7 \pmod 8$, as the parity of @thm:cnum-parity predicts. The test has content only for $n \equiv 1, 2, 3 \pmod 8$.

::: example ex:cnum-ten (The number 10)
Take $n = 10$, so $n/2 = 5$. In $x^2 + 4y^2 + 8z^2 = 5$ the term $8z^2$ forces $z = 0$, and $x^2 + 4y^2 = 5$ forces $y = \pm 1$ and $x = \pm 1$. So $C(5) = 4$. The same four triples solve $x^2 + 4y^2 + 32z^2 = 5$, and no others do, so $D(5) = 4$. Then $C(5) = 4 \neq 8 = 2D(5)$, and part 2 of @thm:cnum-tunnell shows that 10 is not congruent. Chapter 5 reached the same answer by 2-descent: the Selmer rank of $E_{10}$ is 0. Here the count takes a few lines, and the descent tested 64 candidate pairs.
:::

## The table up to 50

::: proposition prop:cnum-tunnell-table (The squarefree numbers up to 50)
Among the 31 squarefree $n \leq 50$, the congruent numbers are the 19 numbers
$$ 5, 6, 7, 13, 14, 15, 21, 22, 23, 29, 30, 31, 34, 37, 38, 39, 41, 46, 47 , $$
and they are exactly those that satisfy the criterion of @thm:cnum-tunnell.
:::

The 17 numbers $n \equiv 5, 6, 7 \pmod 8$ have both counts 0 by @prop:cnum-tunnell-zero. The other 14 have these counts, $A(n)$ and $B(n)$ for odd $n$ and $C(n/2)$ and $D(n/2)$ for even $n$:

| $n$ | $n \bmod 8$ | counts | criterion | $n$ | $n \bmod 8$ | counts | criterion |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | 2, 2 | fails | 26 | 2 | 12, 4 | fails |
| 2 | 2 | 2, 2 | fails | 33 | 1 | 16, 12 | fails |
| 3 | 3 | 4, 4 | fails | 34 | 2 | 8, 4 | holds |
| 10 | 2 | 4, 4 | fails | 35 | 3 | 24, 8 | fails |
| 11 | 3 | 12, 4 | fails | 41 | 1 | 32, 16 | holds |
| 17 | 1 | 16, 4 | fails | 42 | 2 | 8, 0 | fails |
| 19 | 3 | 12, 4 | fails | 43 | 3 | 12, 12 | fails |

::: proof
The counts are computed by @alg:cnum-tunnell below. For the 12 numbers where the criterion fails, @thm:cnum-tunnell shows that $n$ is not congruent. For the 19 where it holds, @alg:cnum-search with $H = 200$ finds a point with $y \neq 0$, except for $n = 47$. There the point with $x = 16851025/261121$ of @sec:tdsc-selmer serves. By @thm:cnum-triangles-points each point gives a triangle.
:::

So this proof does not use the conjecture. It uses the cited @thm:cnum-tunnell only for the 12 failures, and 11 of those were settled by 2-descent in Chapter 5. Only $n = 17$ needs Tunnell's theorem. For $n = 34$, $C(17) = 8$ counts $(\pm 1, \pm 2, 0)$ and $(\pm 3, 0, \pm 1)$, while $D(17) = 4$. A triangle of area 34 comes from the point $(-2, 48)$ of $E_{34}$. @fig:cnum-tunnell shows the two counts up to 200.

::: pitfall pit:cnum-tunnell-holds (When the criterion holds)
An equality $A(n) = 2B(n)$ does not prove that $n$ is congruent. Without the conjecture, @thm:cnum-tunnell says nothing about such an $n$. For 34, 41 and 65 the equality holds, and we know they are congruent only because a search found a point. For $n \equiv 1, 2, 3 \pmod 8$ the root number is $+1$. So if Ш is finite, a congruent $n$ in these classes has even rank, at least 2, by @thm:cnum-parity. One point still settles the question, but nothing promises that a short search finds it.
:::

::: figure fig:cnum-tunnell {fig=t4-cnum-tunnell width=0.95}
Tunnell's counts for the 122 squarefree $n \leq 200$. For each $n$ the left bar is the first count, $A(n)$ or $C(n/2)$, and the right bar is twice the second count. The bars are equal for 73 numbers. They are the $n \equiv 5, 6, 7 \pmod 8$, where both bars are 0, and the nine numbers 34, 41, 65, 137, 138, 145, 154, 161 and 194, marked by dots.
:::

## The algorithm

::: algorithm alg:cnum-tunnell (Tunnell's counts)
Input: an integer $m \geq 1$ and the coefficients $\beta, \gamma \geq 1$ of $x^2 + \beta y^2 + \gamma z^2$.
1. $N \gets 0$
2. for $z = 0, 1, \dots$ while $\gamma z^2 \leq m$:
3. | for $y = 0, 1, \dots$ while $\gamma z^2 + \beta y^2 \leq m$:
4. | | $r \gets m - \gamma z^2 - \beta y^2$; if $r = x^2$ with $x \geq 0$: $N \gets N + 2^k$, where $k$ is the number of nonzero entries of $(x, y, z)$
5. return $N$
:::

The loops take about $m/\sqrt{\beta\gamma}$ steps, so all four counts for $n < 1000$ take a moment (@exr:cnum-compute).

```go file=examples/T4/congruent/tunnell.go region=tunnell
// Reps counts the triples (x, y, z) of integers with x^2 + b y^2 + c z^2 = m,
// for b, c >= 1. It runs over z and y and tests whether the rest is a square.
func Reps(m, b, c int64) int64 {
    var count int64
    for z := int64(0); c*z*z <= m; z++ {
        for y := int64(0); c*z*z+b*y*y <= m; y++ {
            r := m - c*z*z - b*y*y
            x := isqrt(r)
            if x*x != r {
                continue
            }
            k := int64(1) // the sign choices of the nonzero coordinates
            for _, v := range []int64{x, y, z} {
                if v != 0 {
                    k *= 2
                }
            }
            count += k
        }
    }
    return count
}

// Counts returns the two counts of Tunnell's theorem for n >= 1: the
// representations of n by x^2 + 2y^2 + 8z^2 and x^2 + 2y^2 + 32z^2 when n is
// odd, and of n/2 by x^2 + 4y^2 + 8z^2 and x^2 + 4y^2 + 32z^2 when n is even.
func Counts(n int64) (first, second int64) {
    if n%2 == 1 {
        return Reps(n, 2, 8), Reps(n, 2, 32)
    }
    return Reps(n/2, 4, 8), Reps(n/2, 4, 32)
}

// Criterion reports whether the first count is twice the second. For
// squarefree n, Tunnell's theorem says that n is not congruent when it fails.
func Criterion(n int64) bool {
    first, second := Counts(n)
    return first == 2*second
}

```

::: check chk:cnum-tunnell
1. Compute $A(3)$ and $B(3)$, and decide whether 3 is congruent.
2. Why is $A(n) = 0$ for $n = 13$ without any search?
3. For $n = 42$, find $C(21)$ and $D(21)$.
:::
