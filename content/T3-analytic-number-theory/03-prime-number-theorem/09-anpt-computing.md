---
title: Computing π(x)
---

To find $\pi(10^{10})$ you could sieve all numbers up to $10^{10}$. But we want only the number of primes, not the list of them. Legendre found a formula that counts without a list. With one idea from the theory of programs it needs only about $x^{3/4}$ steps.

## The formula of Legendre

Let $p_1 = 2$, $p_2 = 3$ and so on. Let $\phi(v, a)$ be the number of integers from 1 to $v$ that no prime $p_1, \dots, p_a$ divides. Start with the numbers that the first $a - 1$ primes leave. Take away the multiples of $p_a$ among them. These are $p_a m$, where $m \le \frac{v}{p_a}$ is again a number that the first $a - 1$ primes do not divide. So
$$ \phi(v, a) = \phi(v, a - 1) - \phi\Big( \Big\lfloor \frac{v}{p_a} \Big\rfloor, a - 1 \Big) , \qquad \phi(v, 0) = v . $$ {#eq:anpt-legendre}
If $a = \pi(\sqrt x)$, then the numbers that remain up to $x$ are 1 and the primes above $\sqrt x$. So $\pi(x) = \phi(x, a) + a - 1$. @fig:anpt-legendre shows the computation for $x = 100$: the sum with signs is $\phi(100, 4) = 22$, and $\pi(100) = 22 + 4 - 1 = 25$.

::: figure fig:anpt-legendre {fig=t3-anpt-legendre width=1}
Legendre's recursion for $\phi(100, 4)$. A solid branch keeps the number. A dashed branch divides it by the prime of the level, without the remainder, and changes the sign. The numbers at the bottom, with their signs, have the sum 22.
:::

```go file=examples/T3/pnt/count.go region=phi
// Phi returns how many of the numbers 1..v have no divisor in the list
// primes. This is the recursion of Legendre: remove the last prime p of the
// list, and then take away the multiples of p.
func Phi(v int, primes []int) int {
    if len(primes) == 0 || v == 0 {
        return v
    }
    last := len(primes) - 1
    return Phi(v, primes[:last]) - Phi(v/primes[last], primes[:last])
}
```

The tree has up to $2^a$ leaves, and for $x = 10^6$ we have $a = 168$. But look at the numbers in it. Each one is $\big\lfloor \frac xk \big\rfloor$ for some $k$, since $\big\lfloor \frac{\lfloor x/k \rfloor}{p} \big\rfloor = \big\lfloor \frac{x}{kp} \big\rfloor$. There are at most $2 \sqrt x$ different numbers of this form: $\sqrt x$ of them have $k \le \sqrt x$, and the others are smaller than $\sqrt x$. So we go through the tree level by level and keep one table entry for each of these numbers.

Let $S(v)$ be the number of $n$ with $2 \le n \le v$ that are prime or that the primes used so far do not divide. At the start $S(v) = v - 1$. A prime $p$ removes the numbers $pm$ where $m \ge p$ has no smaller prime factor. There are $S(\lfloor \frac vp \rfloor) - S(p - 1)$ of them, and none if $v < p^2$.

::: algorithm alg:anpt-prime-count (The number of primes up to x)
**Input:** an integer $x \ge 1$.

1. let $V$ be the set of all $\lfloor \frac xk \rfloor$ for $1 \le k \le x$, and set $S(v) = v - 1$ for $v \in V$
2. for $p = 2, 3, \dots$ while $p^2 \le x$
   | if $S(p) = S(p - 1)$, then $p$ is not a prime, and go to the next $p$
   | for all $v \in V$ with $v \ge p^2$, from the largest to the smallest
   | set $S(v) = S(v) - \big( S(\lfloor \frac vp \rfloor) - S(p - 1) \big)$

**Output:** $S(x) = \pi(x)$.
:::

The order from large to small matters: the entry $S(\lfloor \frac vp \rfloor)$ on the right must be the old one.

```go file=examples/T3/pnt/count.go region=count
// PrimeCount returns the number of primes up to x >= 1, and the number of
// subtractions that it needed. It uses about 2 sqrt(x) numbers of memory.
func PrimeCount(x int) (count, steps int) {
    r := isqrt(x)
    small := make([]int, r+1) // small[v] is the count for v
    large := make([]int, r+1) // large[k] is the count for x/k
    for i := 1; i <= r; i++ {
        small[i], large[i] = i-1, x/i-1
    }
    for p := 2; p <= r; p++ {
        if small[p] == small[p-1] {
            continue // p is not a prime
        }
        before := small[p-1] // the number of primes below p
        for k := 1; k <= r && x/k >= p*p; k++ {
            if k*p <= r {
                large[k] -= large[k*p] - before
            } else {
                large[k] -= small[x/(k*p)] - before
            }
            steps++
        }
        for v := r; v >= p*p; v-- {
            small[v] -= small[v/p] - before
            steps++
        }
    }
    return large[1], steps
}
```

::: proposition prop:anpt-count-cost (The cost of the count)
For $x \ge 16$ the algorithm does $O\big( \frac{x^{3/4}}{\log x} \big)$ subtractions in step 2, and it keeps $O(\sqrt x)$ numbers.
:::

::: proof
The set $V$ has at most $2 \sqrt x$ elements. For a prime $p \le x^{1/4}$ we count all of them. By @thm:cheb-bounds these primes give at most $2 \sqrt x \cdot \pi(x^{1/4}) = O\big( \frac{x^{3/4}}{\log x} \big)$ steps. For $p > x^{1/4}$ a value $v = \lfloor \frac xk \rfloor \ge p^2$ has $k \le \frac{x}{p^2}$, so there are at most $\frac{x}{p^2}$ steps. With $y = x^{1/4}$ partial summation gives
$$ \sum_{p > y} \frac{1}{p^2} \le \int_y^\infty \frac{2\, \pi(t)}{t^3}\, dt \le \int_y^\infty \frac{8\, dt}{t^2 \log t} \le \frac{8}{y \log y} . $$
So these primes give at most $\frac{8x}{x^{1/4} \log x^{1/4}} = O\big( \frac{x^{3/4}}{\log x} \big)$ steps.
:::

## The logarithmic integral by a series

With $t = e^v$ the integral $\operatorname{li}(x)$ becomes $\int_{\log 2}^{\log x} \frac{e^v}{v}\, dv$. The series of $e^v$ converges uniformly on bounded intervals, so we can integrate it term by term:
$$ \operatorname{li}(x) = \log \log x - \log \log 2 + \sum_{k = 1}^\infty \frac{\log^k x - \log^k 2}{k \cdot k!} . $$ {#eq:anpt-li-series}
In contrast to @eq:anpt-li-expansion this series converges for every $x \ge 2$, and all its terms are $\ge 0$, so no digits cancel.

::: algorithm alg:anpt-li (The logarithmic integral)
**Input:** a real number $x \ge 2$ and a number $K$ of terms, for example $K = 3 \log x + 50$.

1. set $u = \log x$, $a = \log 2$, $r = 1$, $q = 1$ and $s = \log \frac ua$
2. for $k = 1, \dots, K$
   | multiply $r$ by $\frac uk$ and $q$ by $\frac ak$, so that $r = \frac{u^k}{k!}$ and $q = \frac{a^k}{k!}$
   | add $\frac{r - q}{k}$ to $s$

**Output:** $s$, a value for $\operatorname{li}(x)$.
:::

The terms after $k = K$ are small, because $\frac uk \le \frac13$ there. For $x = 10^6$ the program gives $78\,626.504$.

## The race

| $x$ | $\pi(x)$ | $\operatorname{li}(x) - \pi(x)$ | steps | $x^{3/4}$ |
| --- | --- | --- | --- | --- |
| $10^6$ | 78 498 | 128.5 | 24 652 | 31 623 |
| $10^8$ | 5 761 455 | 753.3 | 614 552 | 1 000 000 |
| $10^9$ | 50 847 534 | 1 699.9 | 3 092 168 | 5 623 413 |
| $10^{10}$ | 455 052 511 | 3 102.5 | 15 697 618 | 31 622 777 |
| $10^{12}$ | 37 607 912 018 | 38 261.8 | 413 540 485 | 1 000 000 000 |

For $x = 10^{12}$ the number $\operatorname{li}(x)$ has the first six digits of $\pi(x)$ right. The difference is always positive in the table. With our $\operatorname{li}$, the program finds $\pi(x) < \operatorname{li}(x)$ for all $x$ with $8 \le x \le 10^6$. For the proof of this finite statement it is enough to look at the primes, since $\operatorname{li}$ increases between them.

Is $\pi(x) < \operatorname{li}(x)$ for all $x \ge 8$? Every count in the table says so. But in 1914 Littlewood proved that the difference $\pi(x) - \operatorname{li}(x)$ changes its sign infinitely often [@littlewood1914]. So a table that looks clear up to $10^{12}$ gives the wrong picture. Chapter 7 explains the bias in the table and proves the theorem of Littlewood.

::: check chk:anpt-computing
1. Compute $\pi(30)$ by @eq:anpt-legendre.
2. In the algorithm for $x = 100$, which numbers are in $V$? Which entries change for $p = 7$?
3. Why does the test $S(p) = S(p - 1)$ find out whether $p$ is a prime?
:::
