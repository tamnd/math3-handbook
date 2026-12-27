---
title: Four squares
---

The number 7 is not a sum of three squares: the squares below 7 are 0, 1 and 4, and no three of them add up to 7. But $7 = 2^2 + 1^2 + 1^2 + 1^2$. Bachet conjectured in 1621 that every positive integer is a sum of four squares, and Fermat claimed a proof that he never published [@weil1984]. Lagrange gave the first proof in 1770 [@lagrange1770].

## Euler's identity

As for two squares, the first step is an identity. Euler found it in 1748, in his work on the problem [@weil1984].

::: proposition prop:sqs-euler-identity (Euler's four-square identity)
For all numbers $a, b, c, d, w, x, y, z$,
$$
\begin{aligned} (a^2 + b^2 + c^2 + d^2)(w^2 + x^2 + y^2 + z^2) = {} & (aw + bx + cy + dz)^2 + (ax - bw + cz - dy)^2 \\ & + (ay - bz - cw + dx)^2 + (az + by - cx - dw)^2 . \end{aligned}
$$
:::

::: proof
Expand the right side. The squares give the 16 products $a^2 w^2, a^2 x^2, \dots, d^2 z^2$ of the left side. Each of the 24 cross terms, such as $2 aw \cdot bx$ in the first square, appears once more with the opposite sign, here as $-2 ax \cdot bw$ in the second. So the cross terms cancel.
:::

::: lean prop:sqs-euler-identity
:::

So a product of sums of four squares is one. Since $1 = 1^2 + 0^2 + 0^2 + 0^2$ and $2 = 1^2 + 1^2 + 0^2 + 0^2$, it is enough to treat the odd primes.

## Lagrange's theorem

::: theorem thm:sqs-four-squares (Lagrange's four-square theorem)
Every nonnegative integer is a sum of four squares of integers.
:::

::: proof
Let $p$ be an odd prime. We first find a multiple of $p$ that is a sum of four squares. The $(p + 1)/2$ numbers $x^2$ with $0 \leq x \leq (p - 1)/2$ are distinct modulo $p$, since $x^2 \equiv x'^2$ gives $p \mid (x - x')(x + x')$, and $0 < x + x' < p$ unless $x = x' = 0$. So are the $(p + 1)/2$ numbers $-1 - y^2$. Together they are $p + 1$ numbers, more than the $p$ residues, so by the pigeonhole principle some $x^2 \equiv -1 - y^2$. Then
$$
m p = x^2 + y^2 + 1^2 + 0^2 \quad \text{with} \quad 0 < m p \leq 2 \bigl( \tfrac{p}{2} \bigr)^2 + 1 < p^2 ,
$$
so $0 < m < p$.

Now let $m$ be the least positive integer such that $mp$ is a sum of four squares, so $m < p$. We show that $m = 1$. Suppose $m > 1$, and let $mp = a^2 + b^2 + c^2 + d^2$.

If $m$ is even, then an even number of $a, b, c, d$ are odd, so we can order them with $a \equiv b$ and $c \equiv d \pmod 2$. Then
$$
\frac{m}{2} \, p = \Bigl( \frac{a + b}{2} \Bigr)^2 + \Bigl( \frac{a - b}{2} \Bigr)^2 + \Bigl( \frac{c + d}{2} \Bigr)^2 + \Bigl( \frac{c - d}{2} \Bigr)^2 ,
$$
a sum of four squares of integers, which contradicts the choice of $m$.

If $m$ is odd, then $m \geq 3$. Choose $w \equiv a$, $x \equiv b$, $y \equiv c$, $z \equiv d \pmod m$ with $|w|, |x|, |y|, |z| < m/2$. Then $w^2 + x^2 + y^2 + z^2 \equiv mp \equiv 0 \pmod m$, so it equals $m r$ with $0 \leq r < m$. If $r = 0$, then $w = x = y = z = 0$, so $m$ divides $a, b, c, d$, and $m^2 \mid mp$. Then $m \mid p$, which is impossible for $1 < m < p$. So $0 < r < m$. By Euler's identity, $(mp)(mr) = m^2 r p$ is a sum of the four squares on its right side. Each of the four terms there is divisible by $m$: the first is $\equiv a^2 + b^2 + c^2 + d^2 \equiv 0$, and the second is $\equiv ab - ba + cd - dc = 0$, and so on. Dividing each term by $m$ writes $rp$ as a sum of four squares, with $0 < r < m$. This contradicts the choice of $m$.

So $m = 1$, and $p$ is a sum of four squares. Every $n \geq 2$ is a product of primes, so it is a sum of four squares by Euler's identity, and $0$ and $1$ are clear.
:::

::: lean thm:sqs-four-squares
:::

This is the **four-square theorem**. The proof is a descent: from a representation of $mp$ it builds one of $rp$ with $r < m$. Chapter 9 uses descent to show that some equations have no solutions.

For small $n$, a search finds four squares quickly. The function `FourSquares` of the package `squares` tries $a \geq b \geq c \geq d$ from the top, with $d$ from an integer square root. Its test checks all $n \leq 10^4$.

```go file=examples/T1/squares/squares.go region=four
    for a := isqrt(n); ; a-- {
        for b := min(a, isqrt(n-a*a)); ; b-- {
            m := n - a*a - b*b // left for c^2 + d^2, with c >= d
            for c := min(b, isqrt(m)); 2*c*c >= m; c-- {
                d := isqrt(m - c*c)
                if d*d == m-c*c {
                    return [4]uint64{a, b, c, d}
                }
                if c == 0 {
                    break
                }
            }
            if b == 0 {
                break
            }
        }
    }
```

The number of representations has a formula too. Let $r_4(n)$ count the quadruples $(a, b, c, d) \in \mathbb{Z}^4$ with $a^2 + b^2 + c^2 + d^2 = n$. Jacobi proved in 1829 that
$$
r_4(n) = 8 \sum_{d \mid n, \ 4 \nmid d} d
$$
for $n \geq 1$ [@hardy2008]. For example $r_4(1) = 8$, from $\pm 1$ in one of four places, and $r_4(2) = 8 (1 + 2) = 24$. The sum is at least $8$, so the formula gives a second proof of Lagrange's theorem.

::: check chk:sqs-four
1. Write 15, 23 and 30 as sums of four squares.
2. For $p = 11$, find $x$ and $y$ with $x^2 + y^2 + 1 \equiv 0 \pmod{11}$, as in the first step of the proof.
3. Compute $r_4(3)$ from Jacobi's formula, and check it by listing.
:::
