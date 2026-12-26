---
title: Quadratic irrationals
---

The expansions of $\varphi$ and $\sqrt 2$ repeat. This section shows that the repeating expansions belong exactly to the roots of quadratic equations.

::: definition def:cfr-quadratic-irrational (Quadratic irrational)
A **quadratic irrational** is an irrational real number $x$ with $A x^2 + B x + C = 0$ for some integers $A$, $B$, $C$, not all 0. Equivalently, $x = (P + \sqrt d)/Q$ with integers $P$ and $Q \neq 0$ and an integer $d > 0$ that is not a square. Its conjugate is $x' = (P - \sqrt d)/Q$.
:::

::: lean def:cfr-quadratic-irrational
:::

The two forms agree by the quadratic formula. The sums, products and quotients of numbers $r + s\sqrt d$ with rational $r$ and $s$ have the same form, and conjugation respects them. So $(ax + b)/(cx + e)$ is a quadratic irrational for each quadratic irrational $x$ and integers with $ae - bc \neq 0$.

An expansion is a **periodic continued fraction** if there are $m \geq 0$ and $k \geq 1$ with $a_{n+k} = a_n$ for all $n \geq m$. We write $[a_0; \dots, a_{m-1}, \overline{a_m, \dots, a_{m+k-1}}]$, and the least such $k$ is the length of the period. The expansion is purely periodic if $m = 0$. For example $\sqrt 2 = [1; \overline{2}]$ and $\varphi = [\overline{1}]$.

::: proposition prop:cfr-euler-periodic (Periodic expansions are quadratic)
If the expansion of $x$ is periodic, then $x$ is a quadratic irrational.
:::

::: proof
The expansion is infinite, so $x$ is irrational. Let $y = x_m = [\overline{a_m, \dots, a_{m+k-1}}]$. Then $y = [a_m; \dots, a_{m+k-1}, y]$. By @thm:cfr-recurrence, $y = (y P + P')/(y Q + Q')$ with integers $P, P', Q, Q'$ and $Q > 0$. So $Q y^2 + (Q' - P) y - P' = 0$, and $y$ is a quadratic irrational. By @thm:cfr-recurrence again, $x = (y p_{m-1} + p_{m-2})/(y q_{m-1} + q_{m-2})$, and the determinant of these coefficients is $\pm 1$. So $x$ is a quadratic irrational too.
:::

## Lagrange's theorem

The converse is harder. Its proof runs the expansion with integers only. Multiplying the top and bottom of $(P + \sqrt D)/Q$ by $|Q|$ gives the form $x = (P_0 + \sqrt d)/Q_0$ with $Q_0 \mid d - P_0^2$, where $d = D Q^2$.

::: proposition prop:cfr-sqrt-algorithm (The expansion with integers)
Let $x = (P_0 + \sqrt d)/Q_0$ with integers, $d > 0$ not a square, $Q_0 \neq 0$ and $Q_0 \mid d - P_0^2$. Define
$$
a_k = \left\lfloor \frac{P_k + \sqrt d}{Q_k} \right\rfloor, \qquad P_{k+1} = a_k Q_k - P_k, \qquad Q_{k+1} = \frac{d - P_{k+1}^2}{Q_k} .
$$
Then $P_k$ and $Q_k$ are integers with $Q_k \neq 0$ and $Q_k \mid d - P_k^2$, and $x_k = (P_k + \sqrt d)/Q_k$ are the complete quotients of $x$. If $Q_k > 0$, then $a_k = \lfloor (P_k + \lfloor \sqrt d \rfloor)/Q_k \rfloor$.
:::

::: proof
Let the claim hold for $k$. Then $P_{k+1} \equiv -P_k \pmod{Q_k}$, so $d - P_{k+1}^2 \equiv d - P_k^2 \equiv 0 \pmod{Q_k}$, and $Q_{k+1}$ is an integer. It is not 0, since $d$ is not a square. It divides $d - P_{k+1}^2 = Q_k Q_{k+1}$. Next,
$$
\frac{1}{x_k - a_k} = \frac{Q_k}{\sqrt d - P_{k+1}} = \frac{Q_k (\sqrt d + P_{k+1})}{d - P_{k+1}^2} = \frac{P_{k+1} + \sqrt d}{Q_{k+1}} .
$$
For the last claim, let $r = \lfloor \sqrt d \rfloor$, so $r < \sqrt d < r + 1$. An integer $j$ with $(P_k + r)/Q_k < j \leq (P_k + \sqrt d)/Q_k$ would give an integer $j Q_k$ strictly between $P_k + r$ and $P_k + r + 1$.
:::

::: theorem thm:cfr-lagrange-periodic (Lagrange's theorem)
The expansion of every quadratic irrational is periodic.
:::

::: proof
Write $x = (P_0 + \sqrt d)/Q_0$ as in @prop:cfr-sqrt-algorithm. Conjugating $x = [a_0; \dots, a_{k-1}, x_k]$ gives $x' = (x_k' p_{k-1} + p_{k-2})/(x_k' q_{k-1} + q_{k-2})$. Solving for $x_k'$,
$$
x_k' = -\frac{q_{k-2}}{q_{k-1}} \cdot \frac{x' - p_{k-2}/q_{k-2}}{x' - p_{k-1}/q_{k-1}} .
$$
As $k \to \infty$, both convergents tend to $x \neq x'$, so the last fraction tends to 1. So $x_k' < 0$ for all large $k$. For those $k$ we have $x_k > 1 > 0 > x_k'$. Then $x_k - x_k' = 2\sqrt d/Q_k > 0$ gives $Q_k > 0$. Also $x_k x_k' = (P_k^2 - d)/Q_k^2 < 0$ gives $|P_k| < \sqrt d$. And $Q_k \leq Q_k Q_{k+1} = d - P_{k+1}^2 \leq d$. So the pairs $(P_k, Q_k)$ for large $k$ take finitely many values, and some pair repeats: $(P_j, Q_j) = (P_{j+l}, Q_{j+l})$ with $l \geq 1$. Then $x_j = x_{j+l}$, and since each complete quotient fixes all later ones, $a_{n+l} = a_n$ for all $n \geq j$.
:::

Euler showed in 1737 that periodic expansions solve quadratic equations [@euler1744], and Lagrange proved the converse in 1770 [@lagrange1770a].

## Purely periodic expansions

Which quadratic irrationals have purely periodic expansions? Call $x$ reduced if $x > 1$ and $-1 < x' < 0$. Galois answered the question in his first paper, of 1829 [@galois1829].

::: proposition prop:cfr-galois (Galois's theorem)
A quadratic irrational $x$ has a purely periodic expansion if and only if it is reduced. Then, if $x = [\overline{a_0; a_1, \dots, a_{k-1}}]$, the number $-1/x'$ has the reversed period $[\overline{a_{k-1}; \dots, a_1, a_0}]$.
:::

The proof is @exr:cfr-galois. @fig:cfr-reduced shows the reduced numbers as a strip in the plane of $(x, x')$.

::: figure fig:cfr-reduced {fig=t1-cfr-reduced width=0.95}
Quadratic irrationals $x$ at the points $(x, x')$. The purely periodic ones, such as $\varphi$, $1 + \sqrt 2$ and $2 + \sqrt 7$, lie in the shaded strip $x > 1$, $-1 < x' < 0$. The numbers $\sqrt 2$, $\sqrt 7$, $2 + \sqrt 3$ and $\sqrt{13}/2$ lie outside, and their expansions are periodic only from $a_1$ on.
:::

## The square root of $d$

Let $d > 0$ not be a square and let $a_0 = \lfloor \sqrt d \rfloor$. The number $a_0 + \sqrt d$ is reduced, since its conjugate $a_0 - \sqrt d$ lies in $(-1, 0)$. By Galois's theorem it is purely periodic, and its first partial quotient is $2a_0$. Subtracting $a_0$ gives
$$
\sqrt d = [a_0; \overline{a_1, a_2, \dots, a_{k-1}, 2a_0}] .
$$
Here $-1/(a_0 - \sqrt d) = 1/(\sqrt d - a_0) = x_1 = [\overline{a_1; \dots, a_{k-1}, 2a_0}]$, and by Galois's theorem it equals $[\overline{a_{k-1}; \dots, a_1, 2a_0}]$. Comparing the two expansions, $(a_1, \dots, a_{k-1})$ reads the same backward. The recurrence of @prop:cfr-sqrt-algorithm starts with $P_0 = 0$ and $Q_0 = 1$, and the period ends at the first $k \geq 1$ with $Q_k = 1$, where $a_k = 2a_0$. The Go function `Sqrt` uses only integers:

```go file=examples/T1/contfrac/contfrac.go region=sqrt
// Sqrt returns a_0 and one period of the expansion of the square root of d,
// for d > 0 not a square, by the recurrence m' = d_k a_k - m,
// d' = (d - m'^2)/d_k, a' = floor((a_0 + m')/d'), in integers only. The
// period ends at the first partial quotient 2 a_0.
func Sqrt(d int64) (int64, []int64) {
    a0 := int64(math.Sqrt(float64(d)))
    for a0*a0 > d {
        a0--
    }
    for (a0+1)*(a0+1) <= d {
        a0++
    }
    if a0*a0 == d {
        return a0, nil
    }
    var period []int64
    m, dk, a := int64(0), int64(1), a0
    for a != 2*a0 {
        m = dk*a - m
        dk = (d - m*m) / dk
        a = (a0 + m) / dk
        period = append(period, a)
    }
    return a0, period
}
```

It gives $\sqrt 3 = [1; \overline{1, 2}]$, $\sqrt 7 = [2; \overline{1, 1, 1, 4}]$, $\sqrt{13} = [3; \overline{1, 1, 1, 1, 6}]$, $\sqrt{19} = [4; \overline{2, 1, 3, 1, 2, 8}]$ and $\sqrt{61} = [7; \overline{1, 4, 3, 1, 2, 2, 1, 3, 4, 1, 14}]$. @fig:cfr-sqrt-periods shows the lengths of the periods. The tests check for $d \leq 1000$ that each period is a palindrome before $2a_0$, and that the convergent $p_{k-1}/q_{k-1}$ at the end of the first period satisfies $p_{k-1}^2 - d q_{k-1}^2 = (-1)^k$. Chapter 8 proves this and solves Pell's equation with it.

::: figure fig:cfr-sqrt-periods {fig=t1-cfr-sqrt-periods width=0.95}
The length $k$ of the period of $\sqrt d$ for the non-squares $d \leq 200$. Odd lengths are orange, even lengths blue. The longest period is 22, at $d = 166$; the period for $d = 61$ has length 11.
:::

::: check chk:cfr-periodic
1. Find the value of $[\overline{2; 1}]$ as $(P + \sqrt d)/Q$.
2. Run the recurrence of @prop:cfr-sqrt-algorithm for $\sqrt{14}$.
3. Is $(1 + \sqrt{13})/2$ reduced? What does Galois's theorem say about its expansion?
:::
