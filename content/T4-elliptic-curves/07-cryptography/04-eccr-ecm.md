---
title: Lenstra's factoring method
---

[[pollard-p-minus-one|Pollard's $p - 1$ method]] finds a prime factor $p$ of $n$ when $p - 1$ is smooth. It computes $a^L$ modulo $n$ for $L = \operatorname{lcm}(1, 2, \dots, B)$, and $p$ divides $\gcd(a^L - 1, n)$ by @prop:prt-pollard-p-1. The method works in the group $(\mathbb{Z}/p\mathbb{Z})^\times$ without knowing $p$, and its order $p - 1$ is fixed. When $p - 1$ has a large prime factor, nothing helps.

Lenstra replaced $(\mathbb{Z}/p\mathbb{Z})^\times$ by $E(\mathbb{F}_p)$ [@lenstra1987]. By Hasse's bound (@thm:ecff-hasse), $\#E(\mathbb{F}_p)$ lies between $p + 1 - 2\sqrt{p}$ and $p + 1 + 2\sqrt{p}$, and it changes with the curve. If one curve fails, the next has another order, and another chance to be smooth.

## Arithmetic modulo $n$

We compute with the formulas of @prop:glaw-formulas modulo $n$, for the curve $y^2 = x^3 + ax + b$ with $\gcd(n, 6) = 1$. A point modulo $n$ is $O$ or a pair $(x, y)$ of residues with $y^2 \equiv x^3 + ax + b$. To add $P_1 = (x_1, y_1)$ and $P_2 = (x_2, y_2)$:

- if $x_1 \not\equiv x_2$, use the chord, with denominator $d = x_2 - x_1$;
- if $x_1 \equiv x_2$ and $y_1 + y_2 \equiv 0$, the sum is $O$;
- otherwise use the tangent at $P_1$, with denominator $d = y_1 + y_2$.

Each step needs the inverse of $d$ modulo $n$, and this exists exactly when $\gcd(d, n) = 1$. If $\gcd(d, n) > 1$, the computation stops, and we have found a divisor of $n$.

Let $p$ be a prime factor of $n$ with $p \nmid 4a^3 + 27b^2$. Then the curve modulo $p$ is an elliptic curve over $\mathbb{F}_p$. When every inverse exists, the computation reduces modulo $p$ to the group law of $E(\mathbb{F}_p)$. In the first case $p \nmid d$, so $x_1 \not\equiv x_2 \pmod p$. In the third case $(y_1 - y_2)(y_1 + y_2) \equiv x_1^3 - x_2^3 + a(x_1 - x_2) \equiv 0$ and $y_1 + y_2$ is a unit, so $y_1 \equiv y_2$ and $P_1 = P_2$. Also, an affine point modulo $n$ reduces to an affine point, never to $O$.

## The method

Lenstra's **elliptic curve method** runs on one curve after another. On each curve it computes $Q = B!P$ step by step: $Q \leftarrow kQ$ for $k = 2, 3, \dots, B$.

::: algorithm alg:eccr-ecm (Lenstra's elliptic curve method)
Input: an integer $n$ with $\gcd(n, 6) = 1$ that is not a prime power, a bound $B$, and a count $C$ of curves.

1. Repeat $C$ times:
2. Choose random residues $a$, $x_0$, $y_0$ modulo $n$, and put $b = y_0^2 - x_0^3 - ax_0$ and $P = (x_0, y_0)$.
3. Let $g = \gcd(4a^3 + 27b^2, n)$. If $1 < g < n$, return $g$. If $g = n$, go back to step 2.
4. Set $Q \leftarrow P$. For $k = 2, 3, \dots, B$, set $Q \leftarrow kQ$ by @alg:eccr-double-add with the arithmetic modulo $n$. If an inverse fails for a denominator $d$, let $g = \gcd(d, n)$; return $g$ if $g < n$, and go to the next curve if $g = n$. If $Q = O$, go to the next curve.
5. Return failure.
:::

The choice of $b$ puts $P$ on the curve without a square root modulo $n$. The next theorem gives a condition under which step 4 must stop on a curve.

::: theorem thm:eccr-ecm-works (Why the factor appears)
Let $n$, $a$, $b$ and $P$ be as in @alg:eccr-ecm, and let $p$ be a prime factor of $n$ with $p \nmid 4a^3 + 27b^2$. Suppose that the order of $P$ modulo $p$, in $E(\mathbb{F}_p)$, divides $B!$. Then step 4 stops with an inverse that fails for a denominator $d$ with $\gcd(d, n) > 1$, or it reaches $Q = O$ modulo $n$.
:::

The proof is @exr:eccr-ecm-proof. The idea: while every inverse exists, $Q$ reduces modulo $p$ to $k!P$ in $E(\mathbb{F}_p)$. At $k = B$ this is $O$, and an affine point modulo $n$ never reduces to $O$.

The gcd is a proper factor unless the same event happens modulo every prime of $n$ at the same step, which is rare. Then the next curve tries again.

## The example of 455 839

Take $n = 455839$, the curve $y^2 = x^3 + 5x - 5$ and $P = (1, 1)$. The first multiples, all computed modulo $n$, are
$$ 2!P = (14, 455786) , \quad 3!P = (179685, 427131) , \quad 4!P = (67658, 34840) , $$
$$ 5!P = (129563, 249834) , \quad 6!P = (422839, 402728) , \quad 7!P = (70028, 403526) . $$
Every inverse so far exists. For $8!P = 8 \cdot 7!P$, double-and-add doubles three times, since $8 = 1000_2$. The denominators are $2y$ at each point:

1. at $7!P$, $d = 351213$, with $\gcd(d, n) = 1$, giving $(141564, 410014)$;
2. at that point, $d = 364189$, with $\gcd(d, n) = 1$, giving $(42672, 157537)$;
3. at that point, $d = 315074$, and $\gcd(315074, 455839) = 599$.

So $n = 599 \cdot 761$ (@fig:eccr-ecm).

::: figure fig:eccr-ecm {fig=t4-eccr-ecm width=0.95}
Lenstra's method on $455839$ with $y^2 = x^3 + 5x - 5$ and $P = (1, 1)$. The boxes show $2!P$ to $7!P$ modulo $n$. The step to $8!P$ doubles three times; the third doubling needs the inverse of $315074 = 2 \cdot 157537$, and $\gcd(315074, 455839) = 599$.
:::

Why 599 and why at $k = 8$? A count of points gives $\#E(\mathbb{F}_{599}) = 640$, and $P$ has order $640 = 2^7 \cdot 5$ modulo 599. Since $7! = 2^4 \cdot 3^2 \cdot 5 \cdot 7$, the point $7!P$ has order $640/80 = 8$ modulo 599. Two doublings give a point of order 2, and indeed $157537 = 599 \cdot 263$, so $y \equiv 0 \pmod{599}$. The third doubling divides by $2y$.

Modulo 761 the count gives $\#E(\mathbb{F}_{761}) = 777 = 3 \cdot 7 \cdot 37$, and $P$ has order 777. Since $37 \nmid 8!$, nothing happens modulo 761, and the gcd is 599, not $n$. Both counts obey @thm:ecff-hasse: $|600 - 640| = 40 < 2\sqrt{599}$ and $|762 - 777| = 15 < 2\sqrt{761}$.

For this $n$, Pollard's method would also succeed, with $B = 19$, since $760 = 2^3 \cdot 5 \cdot 19$. The point of Lenstra's method is that a failure is not final: each new curve gives a new order.

The step of the method that finds the factor is the failed inversion. In Go, `ellcurve.Mod` reports it as an error that carries the gcd, and `ECMCurve` returns that gcd.

```go file=examples/T4/ecc/ecm.go region=ecm
// ECMCurve runs Lenstra's method on y^2 = x^3 + ax + b over Z/nZ, with b
// chosen so that P = (x0, y0) lies on the curve. It computes Q = k!P for
// k = 2, ..., bound and stops when a denominator d has gcd(d, n) > 1. It
// returns a proper factor of n and the k where it appeared, or nil when
// the bound is reached or the gcd is n itself.
func ECMCurve(n *big.Int, a, x0, y0 int64, bound int) (*big.Int, int) {
    m := ellcurve.ModBig(n)
    x, y := m.Int(x0), m.Int(y0)
    b := m.Sub(m.Mul(y, y), m.Add(m.Mul(m.Mul(x, x), x), m.Mul(m.Int(a), x)))
    E := ellcurve.Short(m, m.Int(a), b)
    Q := E.Point(x, y)
    for k := 2; k <= bound; k++ {
        var err error
        Q, _, _, err = DoubleAdd(E, big.NewInt(int64(k)), Q)
        var bad *ellcurve.NotInvertibleError
        if errors.As(err, &bad) {
            if bad.Factor.Cmp(n) == 0 {
                return nil, k // every prime of n at once: try another curve
            }
            return bad.Factor, k
        }
        if Q.Inf {
            return nil, k
        }
    }
    return nil, bound
}
```

## Running time

The method usually finds $p$ once some curve has an order $\#E(\mathbb{F}_p)$ that divides $B!$. @fig:eccr-ecm-orders shows how the orders spread for $p = 599$.

::: figure fig:eccr-ecm-orders {fig=t4-eccr-ecm-orders width=0.95}
The orders $\#E(\mathbb{F}_{599})$ of the 1000 curves $y^2 = x^3 + ax + b$ with $1 \leq a \leq 40$ and $1 \leq b \leq 25$, one bar for each order between 552 and 648. The bars of the 13-smooth orders, such as 640, are dark: 288 of the 1000 curves have one.
:::

To state the cost we use the function
$$ L_x[\alpha, c] = \exp\left( (c + o(1)) (\ln x)^{\alpha} (\ln \ln x)^{1 - \alpha} \right) , $$ {#eq:eccr-subexp}
for $0 \leq \alpha \leq 1$ and $c > 0$. For $\alpha = 0$ it is a power of $\ln x$, and for $\alpha = 1$ a power of $x$; values in between are called subexponential. The smooth numbers near $p$ have a density that can be estimated. With $B = L_p[1/2, 1/\sqrt{2}]$, one expects $L_p[1/2, 1/\sqrt{2}]$ curves, each costing about $B$ operations. The total is $L_p[1/2, \sqrt{2}]$ operations modulo $n$. Lenstra proved this under a hypothesis on smooth numbers in short intervals, which is still open [@lenstra1987].

The cost depends on $p$, the smallest prime factor, and on $n$ only through the cost of arithmetic modulo $n$. So the method is the first choice for factors that are small compared with $n$. Real implementations multiply by the prime powers up to $B$ in place of $2, 3, \dots, B$, and they add the second stage below.

## A second stage

Stage one, the method of @alg:eccr-ecm, stops on a curve when the order of $P$ modulo $p$ divides $B!$ (@thm:eccr-ecm-works). Often the order is smooth except for one prime $\ell$ a little above $B$. A second stage handles this case; Montgomery's paper gives the form used here [@montgomery1987]. Take a second bound $B_2 > B$ and the point $Q = B!P$ of stage one. If the order of $P$ modulo $p$ divides $B! \, \ell$ for a prime $\ell \leq B_2$, then $\ell Q$ is $O$ modulo $p$.

Stage two computes $\ell Q$ for the primes $B < \ell \leq B_2$ in increasing order. Consecutive primes differ by small even numbers, so it stores $dQ$ for the even $d$ up to the largest gap. Then each new prime $\ell'$ after $\ell$ costs one addition,
$$ \ell' Q = \ell Q + (\ell' - \ell) Q . $$ {#eq:eccr-stage-two}
When $\ell' Q$ is $O$ modulo $p$, the points $\ell Q$ and $-(\ell' - \ell)Q$ agree modulo $p$. Their $x$-coordinates agree too, so the denominator of this addition is divisible by $p$.

::: example ex:eccr-stage-two (A second stage on 1421681)
Let $n = 1421681$, the curve $y^2 = x^3 + 2x + 1$ and $P = (0, 1)$, with $B = 10$ and $B_2 = 100$. Stage one gives $Q = 10!P = (821179, 293847)$ and no factor. The gaps between the primes from 11 to 97 are at most 8, so stage two stores $2Q$, $4Q$, $6Q$ and $8Q$. It steps through $11Q$, $13Q$, $17Q$ and so on by @eq:eccr-stage-two. At $53Q = 47Q + 6Q$ the denominator is $x(6Q) - x(47Q) \equiv 720426$, and $\gcd(720426, n) = 1009$. So $n = 1009 \cdot 1409$.

Modulo 1009 the order of $P$ is $530 = 2 \cdot 5 \cdot 53$, so $Q$ has order 53 there. Modulo 1409 the order of $P$ is $482 = 2 \cdot 241$, out of reach of both stages.
:::

The saving is large. Stage two up to $B_2 = 100$ costs 29 group operations: 5 for $11Q$, 4 for the stored points and 20 additions. Raising $B$ from 10 to 100 in stage one would cost 673 more operations, for the steps $k = 11, \dots, 100$. Real implementations also avoid the inversions of stage two. In projective coordinates, a point that is $O$ modulo $p$ has a $Z$-coordinate divisible by $p$. So one multiplies the $Z$-coordinates of all the points $\ell Q$ modulo $n$ and takes one gcd at the end.

::: check chk:eccr-ecm
1. In the example, why does the computation of $7!P$ not find 599?
2. What would happen if the order of $P$ modulo 761 also divided $8!$, and both events came at the same doubling?
3. Show that $L_x[1, c] = x^{c + o(1)}$ and $L_x[0, c] = (\ln x)^{c + o(1)}$.
:::
