---
title: Counting after a push
---

How often do two curves cross? This section computes the number and proves it, for all curves nearby too.

## Curves and boxes

Let $P$ and $Q$ be smooth closed curves in the plane with parameters in $[0, 1]$. Their components are finite sums of the terms $a \cos 2\pi kt$ and $b \sin 2\pi kt$. Let
$$ F(s, t) = P(s) - Q(t) , \qquad DF(s, t) = \bigl( P'(s) \;\; {-Q'(t)} \bigr) . $$ {#eq:trnv-crossing-map}
The crossings are the zeros of $F$. At a zero, $P$ and $Q$ are transverse exactly if the $2 \times 2$ matrix $DF$ is invertible. @fig:trnv-count shows two curves with their crossings.

::: figure fig:trnv-count {fig=g9-trnv-count width=0.95}
Two closed curves and their crossings. (a) The curves in the plane, with a dot at each crossing. (b) The square of the parameters $(s, t)$. The first component of $F$ vanishes on the purple lines, and the second one on the green lines. The boxes are those of the certificate, one around each zero of $F$.
:::

For intervals $s$ and $t$ a program can compute two intervals that contain the components of $F$ on the box $B = s \times t$, and four for the entries of $DF$. Each operation rounds its lower end down and its upper end up. So the enclosures are true in spite of the rounding errors.

::: algorithm alg:trnv-crossings (The crossings of two closed curves)
Input: $F$ as in @eq:trnv-crossing-map, a smallest width $w$, and a bound $\mu \geq 0$ for a push. All enclosures are made wider by $\mu$ at both ends.

1. Divide $[0, 1]^2$ into boxes and put them on a list. Repeat steps 2 to 4 until the list is empty.
2. Take a box $B$ from the list. If an enclosure of $F(B)$ shows that a component of $F$ has no zero on $B$, drop $B$.
3. Else use @alg:trnv-certificate on a slightly larger box $B'$. If it finds exactly one zero in $B'$, record it, unless the same zero is recorded already. If it finds no zero in $B'$, drop $B$.
4. If step 3 decides nothing, divide $B$ into four boxes and put them on the list. If $B$ is smaller than $w$, stop and report "undecided".

Output: the list of the crossings, or "undecided".
:::

::: algorithm alg:trnv-certificate (Exactly one transverse zero in a box)
Input: a box $B$ with the centre $c$, and the enclosures of $F(c)$ and of $DF(B)$.

1. Take the matrix of the middle points of the enclosure of $DF(B)$, and compute an approximate inverse $Y$ of it in floating point numbers. Every invertible $Y$ is allowed.
2. Compute a box that contains
$$ K(B) = c - Y F(c) + \bigl( I - Y \, DF(B) \bigr) (B - c) . $$ {#eq:trnv-krawczyk}

Output: "exactly one zero, and it is transverse" if $K(B)$ lies in the interior of $B$. "No zero" if $K(B)$ and $B$ have no common point. Otherwise "no decision".
:::

*Why this is a proof.* Let $T(z) = z - Y F(z)$. By the mean value theorem in each component, $T(B) \subseteq K(B)$. A zero of $F$ in $B$ is a fixed point of $T$, so it lies in $K(B)$. This gives the answer "no zero". Now let $K(B)$ lie in the interior of $B$, and let $r = (r_1, r_2)$ be the half widths of $B$. The half widths of $K(B)$ are less than $r$. So for each matrix $A$ in the enclosure of $DF(B)$ the entries satisfy $\sum_j |(I - YA)_{ij}| \, r_j < r_i$. Hence $I - YA$ has a norm less than $1$ for the norm $\max_i |v_i|/r_i$. So $YA$ is invertible, and $A$ is invertible too. The map $T$ sends $B$ to itself and is a contraction, so it has exactly one fixed point in $B$. Since $Y$ is invertible, this is the one zero of $F$ in $B$, and $DF$ is invertible there.

This function computes the box $K(B)$.

```go file=examples/G9/transversality/curves.go region=krawczyk
// krawczyk encloses c - Y F(c) + (I - Y DF(b)) (b - c), where c is the centre
// of b and Y is an approximate inverse of the middle points of DF(b).
func (p Pair) krawczyk(b Box) (k Box, ok bool) {
    c := Box{Point(b[0].Mid()), Point(b[1].Mid())}
    f, _ := p.at(c)
    _, d := p.at(b)
    y, ok := inverse(d)
    if !ok {
        return b, false
    }
    for i := range k {
        k[i] = c[i]
        for j := range b {
            // e is the entry (i, j) of I - Y DF(b).
            e := Point(0)
            if i == j {
                e = Point(1)
            }
            for l := range f {
                e = e.Sub(Point(y[i][l]).Mul(d[l][j]))
            }
            k[i] = k[i].Sub(Point(y[i][j]).Mul(f[j]))
            k[i] = k[i].Add(e.Mul(b[j].Sub(c[j])))
        }
    }
    return k, true
}
```

Two recorded zeros are different if their boxes $K$ have no common point. They are equal if one box $K$ lies in the box $B'$ of the other. If neither holds, the answer is "undecided". Here $s$ and $s + 1$ count as the same parameter, and so do $t$ and $t + 1$.

## What the count proves

If the algorithm ends with a list, then the curves are transverse and the list is complete. With $\mu > 0$ this holds for every pair of curves whose map differs from $F$ by at most $\mu$, in each component and in each first partial derivative. All these pairs have the same number of crossings. The enclosures contain the values for every pair within $\mu$, so the same run with the same boxes is a proof for each of them. The text after @cor:trnv-constant-count shows that some bound of this kind exists, and here $\mu$ is a known number. If the curves touch, the answer is always "undecided".

::: example ex:trnv-ellipse (A count by hand and by program)
Let $P$ be the unit circle and let $Q$ be the ellipse $(x/1.5)^2 + (y/0.7)^2 = 1$. *By hand:* the equations are linear in $x^2$ and $y^2$ and give $x^2 = 459/704$ and $y^2 = 245/704$. So there are four crossings $(\pm 0.8075, \pm 0.5899)$. *By program:* the test finds four certified boxes, and each contains one of these points. With $\mu = 2^{-7}$ it still certifies four crossings.
:::

The tests of the package `examples/G9/transversality` also take 200 pairs of random curves with terms up to $k = 3$. For each pair the certified number is even, as Chapter 3 will prove for all transverse closed curves in the plane. A random push below $\mu$ keeps the number. These runs prove the count for the pairs that they treat, if the program and the arithmetic of the computer are correct.

::: check chk:trnv-computing
1. Two circles of radius $1$ touch from outside. What does the program answer, and what does it answer after a push of one circle by $0.01$ along the line of the centres?
2. Why does step 3 of @alg:trnv-crossings use a box $B'$ that is larger than $B$?
3. The algorithm ends with 6 crossings for $\mu = 10^{-3}$. What do you know about a pair of curves whose values and derivatives differ by at most $10^{-4}$ from those of $P$ and $Q$?
:::
