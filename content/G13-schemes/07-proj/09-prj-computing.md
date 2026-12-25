---
title: Equal subschemes by machine
---

## Primitive coordinates

A rational point has many vectors, and a program should choose one. Then two points are equal exactly when their vectors are equal.

::: algorithm alg:prj-clear (Primitive integer coordinates)
*Input:* rational numbers $a_0, \dots, a_n$, not all $0$. *Output:* the primitive integer vector of $(a_0 : \dots : a_n)$ with a positive first nonzero entry.

1. Let $d$ be the least common multiple of the denominators, and let $z_i = da_i$.
2. Let $g$ be the greatest common divisor of the $z_i$, with the sign of the first nonzero $z_i$.
3. Put out $(z_0/g, \dots, z_n/g)$.
:::

*Why it is correct.* The $z_i/g$ are integers without a common factor, and they give the same point. Two primitive vectors of one point differ by a factor $r \in \mathbb{Q}^\times$. For each prime $p$ both vectors have an entry prime to $p$, so $v_p(r) = 0$. Hence $r = \pm 1$, and the sign rule leaves one vector.

```go file=examples/G13/proj/proj.go region=clear
// Clear returns the primitive integer vector of the point (a[0] : ... : a[n]) over Q whose first nonzero entry is
// positive. Not all a[i] are 0.
func Clear(a []*big.Rat) []*big.Int {
    d := big.NewInt(1)
    for _, x := range a {
        g := new(big.Int).GCD(nil, nil, d, x.Denom())
        d.Mul(d, new(big.Int).Quo(x.Denom(), g)) // the least common multiple
    }
    z, g := make([]*big.Int, len(a)), new(big.Int)
    for i, x := range a {
        z[i] = new(big.Int).Mul(x.Num(), new(big.Int).Quo(d, x.Denom()))
        if g.Sign() == 0 {
            g.Set(z[i]) // the first nonzero entry gives the sign
        } else if s := g.Sign(); z[i].Sign() != 0 {
            g.GCD(nil, nil, new(big.Int).Abs(g), new(big.Int).Abs(z[i]))
            g.Mul(g, big.NewInt(int64(s)))
        }
    }
    for i := range z {
        z[i].Quo(z[i], g)
    }
    return z
}
```

For $(2/3 : 5/7)$ the program gives $(14 : 15)$, and for $(-3/5 : 9/10)$ it gives $(2 : -3)$.

## Saturation by quotients

Let $k$ be a field and let $I$ be a homogeneous ideal of $k[x_0, \dots, x_n]$, given by finitely many forms. By @thm:prj-saturation two such ideals define the same closed subscheme of $\mathbb{P}^n_k$ exactly when their saturations are equal. By @eq:prj-saturation-charts the saturation is an intersection,
$$ I^{\mathrm{sat}} = \bigcap_{i = 0}^n (I : x_i^\infty) , \qquad (I : x_i^\infty) = \{ F : x_i^NF \in I \text{ for some } N \} . $$ {#eq:prj-quotients}
Both steps, the quotient and the intersection, are eliminations of one new variable $t$ (@thm:grob-elimination).

::: algorithm alg:prj-saturate (Saturation and equal subschemes)
*Input:* forms that generate $I$. *Output:* the reduced Gröbner basis of $I^{\mathrm{sat}}$ for the lexicographic order.

1. For $i = 0, \dots, n$ eliminate $t$ from the ideal $(I, 1 - tx_i)$. This gives $Q_i = (I : x_i^\infty)$.
2. Let $J = Q_0$. For $i = 1, \dots, n$ eliminate $t$ from $tJ + (1 - t)Q_i$, and let $J$ be the result.
3. Put out the reduced Gröbner basis of $J$.

To test whether $I$ and $I'$ define the same closed subscheme of $\mathbb{P}^n_k$, compare the two outputs.
:::

*Why it is correct.* Let $F \in k[x_0, \dots, x_n]$ be in $(I, 1 - tx_i)$. Put $t = 1/x_i$ in an expression for $F$ and clear the denominators. This gives $x_i^NF \in I$. Conversely, if $x_i^NF \in I$, then
$$ F = t^N \cdot x_i^NF + (1 - t^Nx_i^N)F , $$ {#eq:prj-quotient-trick}
and $1 - tx_i$ divides $1 - t^Nx_i^N$. So step 1 is correct. Step 2 computes the intersection $J \cap Q_i$ by @prop:grob-intersection. An ideal has only one reduced Gröbner basis for a fixed order (@thm:grob-reduced), so the comparison decides equality.

The program works over $\mathbb{Q}$ and uses the package for Gröbner bases of A7.

```go file=examples/G13/proj/proj.go region=saturate
// Quotient returns the reduced lex Gröbner basis of the ideal of all F such that x_i^N F is in the ideal of the
// polynomials fs in n variables for some N.
func Quotient(n int, fs []groebner.Poly, i int) []groebner.Poly {
    one := groebner.Poly{{C: big.NewRat(1, 1), E: make([]int, n)}}
    x := groebner.Poly{{C: big.NewRat(1, 1), E: make([]int, n)}}
    x[0].E[i] = 1
    gs := []groebner.Poly{append(times(-1, 1, x), times(1, 0, one)...)} // 1 - t x_i
    for _, f := range fs {
        gs = append(gs, times(1, 0, f))
    }
    return eliminate(gs)
}

// Intersect returns the reduced lex Gröbner basis of the intersection of the ideals of fs and gs.
func Intersect(fs, gs []groebner.Poly) []groebner.Poly {
    var hs []groebner.Poly
    for _, f := range fs {
        hs = append(hs, times(1, 1, f)) // t f
    }
    for _, g := range gs {
        hs = append(hs, append(times(-1, 1, g), times(1, 0, g)...)) // (1 - t) g
    }
    return eliminate(hs)
}

// Saturate returns the reduced lex Gröbner basis of the saturation of the ideal of the forms fs in n variables.
func Saturate(n int, fs []groebner.Poly) []groebner.Poly {
    sat := Quotient(n, fs, 0)
    for i := 1; i < n; i++ {
        sat = Intersect(sat, Quotient(n, fs, i))
    }
    return sat
}

// SameSubscheme reports whether the forms fs and gs in n variables define the same closed subscheme of P^(n-1) over Q.
func SameSubscheme(n int, fs, gs []groebner.Poly) bool {
    return slices.EqualFunc(Saturate(n, fs), Saturate(n, gs), equal)
}
```

::: example ex:prj-saturate (Three ideals)
In $k[x, y, z]$ let $I_1 = (x)$, $I_2 = (x^2, xy, xz)$ and $I_3 = (x^2, xy)$. By hand: $I_2 = S_+I_1$, so $I_2$ has the saturation $(x)$. The ideal $I_3$ is saturated. The program gives the same answers. So $I_1$ and $I_2$ define the line $x = 0$, and $I_3$ defines a different subscheme, the line with a nilpotent function at the point $(0 : 0 : 1)$. The dimensions of the quotients show the same thing:

| degree | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ |
|---|---|---|---|---|---|---|
| $k[x, y, z]/I_1$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |
| $k[x, y, z]/I_2$ | $1$ | $3$ | $3$ | $4$ | $5$ | $6$ |
| $k[x, y, z]/I_3$ | $1$ | $3$ | $4$ | $5$ | $6$ | $7$ |

The first two rows agree from degree $2$ on, as part 3 of @thm:prj-saturation says. The Hilbert polynomials are $d + 1$, $d + 1$ and $d + 2$.
:::

Two quadrics in $\mathbb{P}^3$ show that equations can define more than you want. For the ideal $(xz - y^2, xw - yz)$ the program adds the form $y^2w - yz^2 = y(yw - z^2)$. So on the common zeros of the two quadrics $y = 0$ or $yw = z^2$. The second case is the twisted cubic, and the first gives also the line $x = y = 0$.

Equal Hilbert polynomials are not enough for equal subschemes: the ideals $(x)$ and $(y)$ have the same one. If $I \subseteq I'$, they are enough. Then the quotients have the same dimension in all large degrees, so $I$ and $I'$ agree there, and @thm:prj-saturation applies.

::: check chk:prj-computing
1. Follow @alg:prj-clear for $(0 : -6/5 : 4)$.
2. Compute $(I : x^\infty)$ and $(I : y^\infty)$ for $I = (x^2, xy)$ in $k[x, y]$, and then the saturation.
3. What does @alg:prj-saturate give for $(x^3, y^5)$ in $k[x, y]$, and why?
4. For which of the ideals $I = (x, y)$, $(x^2, y)$ and $(x)$ of $k[x, y, z]$ does the saturation change if you replace $I$ by $S_+I$?
:::
