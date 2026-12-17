---
title: Fixed and periodic points
---

The simplest orbits are those that come back to where they started. A fixed point stays put, and a periodic point returns after finitely many steps. This section counts the periodic points of the doubling map and of the tent map from their graphs, by hand and by a program.

## Periodic points

::: definition def:orb-periodic-point (Periodic point)
Let $f \colon X \to X$ and $n \ge 1$. A point $x$ is a **periodic point** of period $n$ if $f^n(x) = x$. The least such $n$ is the **prime period** of $x$. A fixed point is a periodic point of period $1$. A point $x$ is an **eventually periodic point** if $f^m(x)$ is periodic for some $m \ge 0$.
:::

We write $\operatorname{Fix}(f)$ for the set of fixed points and $\operatorname{Per}_n(f) = \operatorname{Fix}(f^n)$ for the set of periodic points of period $n$. A point of period $n$ also has the periods $2n, 3n, \ldots$, so "period" by itself does not fix a number, and "prime period" does. The orbit of a periodic point of prime period $n$ is a set of $n$ points, which we call an $n$-cycle or a periodic orbit of the map. Each point of the cycle is periodic with the same prime period.

::: lemma lem:orb-prime-period
Let $x$ have the prime period $k$. Then $f^n(x) = x$ if and only if $k$ divides $n$, and the points $x, f(x), \ldots, f^{k - 1}(x)$ are distinct.
:::

::: proof
If $n = qk$, then $f^n(x) = (f^k)^q(x) = x$ by @eq:orb-iterates. Conversely, let $f^n(x) = x$ and write $n = qk + r$ with $0 \le r < k$. Then $x = f^n(x) = f^r(f^{qk}(x)) = f^r(x)$, so $r = 0$ by the choice of $k$. If $f^i(x) = f^j(x)$ with $0 \le i < j < k$, then applying $f^{k - j}$ gives $f^{k - (j - i)}(x) = x$ with $0 < k - (j - i) < k$, which is impossible.
:::

So the number of points of prime period $n$ follows from the numbers $|\operatorname{Per}_d(f)|$ for the divisors $d$ of $n$. If $P_n$ is the number of points of prime period $n$, the lemma gives
$$ |\operatorname{Per}_n(f)| = \sum_{d \mid n} P_d , $$ {#eq:orb-divisor-sum}
and we can solve for $P_n$ one $n$ at a time: $P_n$ is $|\operatorname{Per}_n(f)|$ minus the $P_d$ with $d \mid n$, $d < n$. The Möbius inversion formula of number theory writes the solution as one sum, $P_n = \sum_{d \mid n} \mu(n/d) |\operatorname{Per}_d(f)|$.

## The doubling map

The graph of $D^n$ shows its periodic points at a glance. By @eq:orb-iterates, $D^n(x) = 2^n x \bmod 1$. On each interval $[j/2^n, (j + 1)/2^n)$ with $0 \le j < 2^n$ its graph is a segment of slope $2^n$ that rises from $0$ to $1$. Each segment meets the diagonal $y = x$ at most once, and all but the last one meet it once (@fig:orb-doubling).

::: proposition prop:orb-doubling-periodic (Periodic points of the doubling map)
The doubling map $D$ on $[0, 1)$ has exactly $2^n - 1$ periodic points of period $n$, the points
$$ \frac{k}{2^n - 1} , \qquad k = 0, 1, \ldots, 2^n - 2 . $$
The periodic points of $D$ are the rational numbers in $[0, 1)$ with an odd denominator, and they are dense in $[0, 1)$. The eventually periodic points are the rational numbers.
:::

::: proof
$D^n(x) = x$ means $2^n x - x = k$ for an integer $k$, so $x = k/(2^n - 1)$, and $0 \le x < 1$ gives $0 \le k \le 2^n - 2$. Each such $k$ gives a periodic point, and different $k$ give different points.

Every $k/(2^n - 1)$ has an odd denominator. Conversely, let $x = p/q$ with $q$ odd. Then $2$ is invertible modulo $q$, and by Euler's theorem $2^n \equiv 1 \pmod q$ for $n = \varphi(q)$. So $q$ divides $2^n - 1$, and $x$ has the form $k/(2^n - 1)$. The points $k/(2^n - 1)$ for a fixed $n$ are spaced $1/(2^n - 1)$ apart, so the periodic points are dense.

The orbit of a rational point stays in the finite set of fractions with its denominator, so it is eventually periodic. An eventually periodic point $x$ has $D^m(x) = 2^m x - j$ rational for some $m$ and $j$, so $x$ is rational.
:::

By @eq:orb-divisor-sum the doubling map has $P_1 = 1$, $P_2 = 3 - 1 = 2$, $P_3 = 7 - 1 = 6$, $P_4 = 15 - 1 - 2 = 12$, $P_5 = 30$ and $P_6 = 63 - 1 - 2 - 6 = 54$ points of prime period $n$. Divided by $n$ these are the numbers of cycles: $1, 1, 2, 3, 6, 9$. The two $3$-cycles are $\{ \frac17, \frac27, \frac47 \}$ and $\{ \frac37, \frac67, \frac57 \}$. In binary the periodic points of period $n$ are the numbers whose digits repeat a block of $n$, as $\frac17 = 0.\overline{001}$, and @eq:orb-doubling-binary shifts the block. Chapter 8 builds on this picture.

::: figure fig:orb-doubling {fig=n10-orb-doubling panels=3 width=1.0}
The graphs of the doubling map $D$, of $D^2$ and of $D^3$ on $[0, 1)$, with the diagonal (dashed). The graph of $D^n$ has $2^n$ branches of slope $2^n$, and it meets the diagonal at the $2^n - 1$ points $k / (2^n - 1)$: once, $3$ times and $7$ times.
:::

## Counting with laps

The tent map is continuous, and its graph is made of two segments. The graph of $T^n$ is made of $2^n$ segments, each of which rises from $0$ to $1$ or falls from $1$ to $0$ over an interval of length $2^{-n}$. Each of them meets the diagonal exactly once, so $T$ has $2^n$ periodic points of period $n$. This is one more than $D$, since for $T$ the last segment meets the diagonal too. For $n = 1$ these are $0$ and $\frac23$, and for $n = 2$ they are $0, \frac25, \frac23, \frac45$.

The same count works for every continuous piecewise linear map $f$ of an interval. A *lap* of $f$ is a maximal interval on which $f$ is linear. On a lap the function $f(x) - x$ is linear, so it has one zero, or none, or it vanishes on the whole lap. The zeros are found from the signs of $f(x) - x$ at the ends of the laps, in exact rational arithmetic. The iterates $f^n$ are again piecewise linear. The corners of $f^n$ lie among the corners of $f^{n-1}$ and the points that $f^{n-1}$ sends to a corner of $f$.

::: algorithm alg:orb-periodic-count (Periodic points of a piecewise linear map)
1. input: a continuous piecewise linear map $f$ of an interval, given by the corners $(X_i, Y_i)$, $0 \le i \le m$, of its graph with rational coordinates, and a number $N$
2. for $n = 1, \ldots, N$:
3. $\quad$ if $n > 1$, compose: $g \leftarrow f \circ g$, with corners at the corners of $g$ and at the points where $g$ crosses a value $X_i$; otherwise $g \leftarrow f$
4. $\quad$ let $(u_i, v_i)$ be the corners of the graph of $g$, and $d_i \leftarrow v_i - u_i$
5. $\quad$ for each corner: if $d_i = 0$ and $d_{i+1} = 0$, stop with an error, since a whole lap is fixed; if $d_i = 0$, count $u_i$; if $d_i d_{i+1} < 0$, count the zero $u_i + d_i (u_{i+1} - u_i)/(d_i - d_{i+1})$
6. $\quad$ report the count $c_n = |\operatorname{Per}_n(f)|$
7. return $c_1, \ldots, c_N$, and the numbers $P_n$ of points of prime period $n$ from @eq:orb-divisor-sum
:::

The method `FixedPoints` of the type `PL` in the package `iterate` carries out step 5 with the rationals of the Go package `math/big`.

```go file=examples/N10/iterate/iterate.go region=fixed
n := len(m.X)
d := make([]*big.Rat, n)
for i := range m.X {
    d[i] = new(big.Rat).Sub(m.Y[i], m.X[i])
}
var out []*big.Rat
for i := 0; i < n; i++ {
    if d[i].Sign() == 0 {
        if i+1 < n && d[i+1].Sign() == 0 {
            return nil, ErrInfinite
        }
        out = append(out, m.X[i])
    }
    if i+1 < n && d[i].Sign()*d[i+1].Sign() < 0 {
        // x = X[i] + d_i (X[i+1] - X[i]) / (d_i - d_{i+1})
        t := new(big.Rat).Sub(m.X[i+1], m.X[i])
        t.Mul(t, d[i])
        t.Quo(t, new(big.Rat).Sub(d[i], d[i+1]))
        out = append(out, t.Add(t, m.X[i]))
    }
}
return out, nil
```

For the tent map the tests confirm that $T^n$ has $2^n$ laps and $2^n$ periodic points of period $n$ for $n \le 10$, with $2, 2, 6, 12, 30, 54$ points of prime period $1$ to $6$. These are the numbers of the doubling map, except for $n = 1$, where the extra fixed point $\frac23$ of $T$ appears. They also count the lower tent $x \mapsto \frac32 \min(x, 1 - x)$, which has the slopes $\pm\frac32$ and the height $\frac34$. Its square has $4$ laps and $4$ fixed points, $0, \frac{6}{13}, \frac35, \frac{9}{13}$. These are the fixed points $0$ and $\frac35$ and the $2$-cycle $\{ \frac{6}{13}, \frac{9}{13} \}$.

::: check chk:orb-periodic
1. List the six points of prime period $3$ of $D$ and group them into cycles.
2. How many cycles of prime period $7$ does $D$ have?
3. Show that $\frac25$ and $\frac45$ form a $2$-cycle of the tent map.
:::
