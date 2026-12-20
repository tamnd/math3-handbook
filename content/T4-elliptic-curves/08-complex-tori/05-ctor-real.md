---
title: Real points as a subgroup
---

Chapter 2 drew the real points of a curve as one piece or two, by the sign of $\Delta$, and proved that the piece through $O$ is a subgroup. On the torus both facts come from complex conjugation. This section also proves the formulas of @alg:ctor-periods and computes the elliptic logarithm.

## Lattices fixed by conjugation

::: lemma lem:ctor-real-lattice (Real lattices)
Let $\Lambda$ be a lattice with $\bar\Lambda = \Lambda$. Then $\Lambda \cap \mathbb{R} = \mathbb{Z}\omega_1$ for some $\omega_1 > 0$, and $\Lambda$ has a basis $\omega_1, \omega_2$ of one of two kinds:

1. *rectangular*: $\omega_2 \in i\mathbb{R}$ with $\operatorname{Im}\omega_2 > 0$;
2. *rhombic*: $\omega_2 = \omega_1/2 + iv$ with $v > 0$.
:::

::: proof
For $\lambda \in \Lambda$ both $\lambda + \bar\lambda = 2\operatorname{Re}\lambda$ and $\lambda - \bar\lambda = 2i\operatorname{Im}\lambda$ lie in $\Lambda$. Some $\lambda$ has $\operatorname{Re}\lambda \neq 0$, so $\Lambda \cap \mathbb{R}$ is a discrete subgroup of $\mathbb{R}$ other than $0$, that is, $\mathbb{Z}\omega_1$ with $\omega_1 > 0$. In the same way $\Lambda \cap i\mathbb{R} = \mathbb{Z}iu$ with $u > 0$.

Put $\Lambda_0 = \mathbb{Z}\omega_1 + \mathbb{Z}iu \subseteq \Lambda$. For $\lambda = a + ib \in \Lambda$ we have $2a \in \mathbb{Z}\omega_1$ and $2ib \in \mathbb{Z}iu$, so $\Lambda \subseteq \tfrac12\Lambda_0$. The classes of $\tfrac12\Lambda_0/\Lambda_0$ are $0$, $\omega_1/2$, $iu/2$ and $(\omega_1 + iu)/2$. The second and third are not in $\Lambda$, by the choice of $\omega_1$ and $u$. So either $\Lambda = \Lambda_0$, which is the rectangular case with $\omega_2 = iu$, or $\Lambda = \Lambda_0 + \mathbb{Z}(\omega_1 + iu)/2$. In the second case $\omega_1$ and $\omega_2 = \omega_1/2 + iu/2$ form a basis, and $v = u/2$.
:::

Now let $E$ be an elliptic curve over $\mathbb{R}$ with lattice $\Lambda$. Conjugating the terms of $G_k$ gives $G_k(\bar\Lambda) = \overline{G_k(\Lambda)}$. So $\bar\Lambda$ has the invariants $\bar g_2 = g_2$ and $\bar g_3 = g_3$, and $\bar\Lambda = \Lambda$ by the uniqueness in @thm:ctor-j-agree. Conjugating the terms of @eq:ell-wp gives $\wp(\bar z) = \overline{\wp(z)}$, and the same for $\wp'$. Since the $a_i$ are real, $\psi(\bar z) = \overline{\psi(z)}$.

## One or two circles

::: theorem thm:ctor-real-components (The real points)
Let $E$ be an elliptic curve over $\mathbb{R}$ with lattice $\Lambda$, and let $\omega_1 > 0$ generate $\Lambda \cap \mathbb{R}$.

1. If $\Delta > 0$, then $\Lambda$ is rectangular, and $E(\mathbb{R})$ is the union of the two circles $\psi(\mathbb{R}/\mathbb{Z}\omega_1)$ and $\psi(\omega_2/2 + \mathbb{R}/\mathbb{Z}\omega_1)$. As a group, $E(\mathbb{R}) \cong \mathbb{R}/\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z}$.
2. If $\Delta < 0$, then $\Lambda$ is rhombic, and $E(\mathbb{R}) = \psi(\mathbb{R}/\mathbb{Z}\omega_1) \cong \mathbb{R}/\mathbb{Z}$.

In both cases $t \mapsto \psi(t\omega_1)$ is an isomorphism from the circle group $\mathbb{R}/\mathbb{Z}$ onto the subgroup $E^0(\mathbb{R}) = \psi(\mathbb{R}/\mathbb{Z}\omega_1)$, the piece of $E(\mathbb{R})$ through $O$.
:::

::: proof
The real points. A point $\psi(z)$ is real exactly when $\psi(\bar z) = \psi(z)$, that is, when $z - \bar z = 2i\operatorname{Im} z$ lies in $\Lambda \cap i\mathbb{R}$. By @lem:ctor-real-lattice, $\Lambda$ is rectangular or rhombic.

If $\Lambda$ is rectangular, $\Lambda \cap i\mathbb{R} = \mathbb{Z}\omega_2$. The condition says $\operatorname{Im} z \in \tfrac12\mathbb{Z}\operatorname{Im}\omega_2$, so $z \in \mathbb{R} + \mathbb{Z}\omega_2/2$. Modulo $\Lambda$ this is $\mathbb{R}$ or $\omega_2/2 + \mathbb{R}$. The real points form the subgroup $(\mathbb{R} + \mathbb{Z}\omega_2/2)/\Lambda$, which is $\mathbb{R}/\mathbb{Z}\omega_1 \times \{0, \omega_2/2\}$.

If $\Lambda$ is rhombic, an element $m\omega_1 + n\omega_2 = (m + n/2)\omega_1 + inv$ is imaginary exactly when $n = 2k$ and $m = -k$. So $\Lambda \cap i\mathbb{R} = \mathbb{Z}\,2iv$. The condition says $z \in \mathbb{R} + \mathbb{Z}iv$. Since $iv = \omega_2 - \omega_1/2$, this set is $\mathbb{R} + \Lambda$, and the real points are $\psi(\mathbb{R}/\mathbb{Z}\omega_1)$.

The sign of $\Delta$. By @eq:ell-roots the monic cubic $X^3 - \tfrac14g_2X - \tfrac14g_3$ has the roots $e_i$ and discriminant $(g_2^3 - 27g_3^2)/16$. So
$$ \Delta = 16\big((e_1 - e_2)(e_1 - e_3)(e_2 - e_3)\big)^2 . $$
If $\Lambda$ is rectangular, each half period $h$ has $\bar h \equiv h$, so the three $e_i = \wp(h)$ are real. They are distinct, and $\Delta > 0$. If $\Lambda$ is rhombic, $\bar\omega_2 = \omega_1 - \omega_2$. So $\omega_1/2$ is fixed, and $\overline{\omega_2/2} \equiv (\omega_1 + \omega_2)/2$. Hence $e_1$ is real and $e_3 = \bar e_2$ with $e_2 \neq e_3$. Then $(e_1 - e_2)(e_1 - e_3) = |e_1 - e_2|^2 > 0$, while $e_2 - e_3$ is a nonzero imaginary number with negative square. So $\Delta < 0$. Each real lattice is of one of the two kinds, so $\Delta > 0$ exactly for rectangular lattices.

The circle. The map $t \mapsto \psi(t\omega_1)$ is a homomorphism from $\mathbb{R}$ onto $\psi(\mathbb{R}/\mathbb{Z}\omega_1)$ with kernel $\mathbb{Z}$, since $\Lambda \cap \mathbb{R} = \mathbb{Z}\omega_1$. It is continuous, and its image contains $O = \psi(0)$.
:::

This agrees with @prop:glaw-real-components, and it explains the oval of Chapter 2 as the coset $\psi(\omega_2/2) + E^0(\mathbb{R})$. On the torus the picture is plain: two horizontal circles, or one (@fig:ctor-real).

::: figure fig:ctor-real {fig=t4-ctor-real width=0.95}
Top: the rectangular lattice of $y^2 + y = x^3 - x$, with $\Delta = 37 > 0$. The lines $\operatorname{Im} z = 0$ and $\operatorname{Im} z = \operatorname{Im}\omega_2/2$ carry the real points, and they give the branch and the oval on the right. Bottom: the rhombic lattice of $y^2 = x^3 - 2$, with $\Delta = -1728 < 0$. Only the real axis carries real points, and they give the one piece on the right.
:::

The group structure tells us at once what the real torsion is. For $\Delta < 0$, $E(\mathbb{R})[n]$ is cyclic of order $n$. For $\Delta > 0$ it is $\mathbb{Z}/n\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z}$ for even $n$ and $\mathbb{Z}/n\mathbb{Z}$ for odd $n$. So a curve over $\mathbb{Q}$ never has $E(\mathbb{Q})[n] \cong (\mathbb{Z}/n\mathbb{Z})^2$ for $n \geq 3$.

## The periods of a real curve

We can now prove the formulas of @alg:ctor-periods. In the rectangular case, @fig:ell-wp-real of N5 shows that $\wp$ takes the values in $[e_1, \infty)$ on the real axis and those in $[e_3, e_2]$ on $\omega_2/2 + \mathbb{R}$. So the $e_i$ of @prop:ctor-half-periods are the roots $e_1 > e_2 > e_3$ of @sec:ctor-periods.

The real period. The map $\psi$ is one to one from $[0, \omega_1)$ onto $E^0(\mathbb{R})$, and $\omega = dz$ by @eq:ctor-omega-dz. So $\int_{E^0(\mathbb{R})} |\omega| = \omega_1$, and the oval $\psi(\omega_2/2 + [0, \omega_1))$ gives $\omega_1$ too. Hence $\Omega_E = 2\omega_1$ when $\Delta > 0$ and $\Omega_E = \omega_1$ when $\Delta < 0$. With @prop:ctor-agm-period this gives $\omega_1$ in both cases.

The imaginary period, $\Delta > 0$. Write $\omega_2 = iu$. Since $\overline{\omega_1/2 + is} = \omega_1 - (\omega_1/2 + is)$ and $\wp$ is even, $\wp$ is real on the line $\omega_1/2 + i\mathbb{R}$. It runs from $e_1$ at $s = 0$ to $e_2$ at $s = u/2$. On the open segment between them $\wp$ is one to one: $\wp - c$ has only the zeros $\pm w$, and $-w$ is not on the segment. So $\wp$ is monotone there, with $|d\wp/ds| = |\wp'| = \sqrt{-f(\wp)}$, and
$$ \frac u2 = \int_{e_2}^{e_1}\frac{dX}{\sqrt{-f(X)}} . $$
The substitution $X = e_2 + (e_1 - e_2)\sin^2\theta$ turns this into $\int_0^{\pi/2} d\theta/\sqrt{(e_2 - e_3)\cos^2\theta + (e_1 - e_3)\sin^2\theta}$, as in the proof of @prop:ctor-agm-period. By @eq:ell-agm-period, $u = \pi/M(\sqrt{e_1 - e_3}, \sqrt{e_2 - e_3})$.

The imaginary period, $\Delta < 0$. Here $\Lambda \cap i\mathbb{R} = \mathbb{Z}\,2iv$ and $iv \equiv \omega_1/2$, so $\wp(iv) = e_1$. Since $\overline{is} = -is$ and $\wp$ is even, $\wp$ is real on $i\mathbb{R}$. Near $0$ it is about $-1/s^2$, so on $(0, v]$ it rises from $-\infty$ to $e_1$, one to one as before. There $f(X) < 0$, since $X < e_1$. So $v = \int_{-\infty}^{e_1} dX/\sqrt{-f(X)}$. With $X = e_1 - s$ we get $-f(X) = 4s(s^2 - 3e_1s + \beta^2)$, so $v = \tfrac12 I(-3e_1) = \pi/M(2\sqrt\beta, \sqrt{2\beta - 3e_1})$, with $I$ from the proof of @prop:ctor-agm-period.

## The elliptic logarithm

To go from $z$ to the point $\psi(z)$ we need $\wp(z)$ and $\wp'(z)$ fast. Near $0$ the Laurent series of @prop:ell-wp-laurent converges. Write it as $\wp(z) = z^{-2} + \sum_{k \geq 2} c_kz^{2k-2}$, with $c_2 = 3G_4 = g_2/20$ and $c_3 = 5G_6 = g_3/28$. Differentiating @eq:ell-differential-equation gives $\wp'' = 6\wp^2 - g_2/2$. Comparing the coefficients of $z^{2k-4}$ on both sides gives, for $k \geq 4$,
$$ (2k + 1)(k - 3)\,c_k = 3\sum_{m = 2}^{k - 2} c_mc_{k - m} . $$ {#eq:ctor-laurent}
Far from $0$ the duplication formula @eq:ell-duplication helps. With $X = \wp(z)$, $Y = \wp'(z)$ and the slope $m = \wp''/\wp' = (12X^2 - g_2)/(2Y)$ of the tangent, the point $\Phi(2z)$ has
$$ X' = \frac{m^2}{4} - 2X , \qquad Y' = -Y - m(X' - X) . $$ {#eq:ctor-double}

The way back from a real point to $z$ is the Abel-Jacobi map on $E(\mathbb{R})$. By @thm:ctor-real-components the real points are $\psi(t)$ and, when $\Delta > 0$, $\psi(\omega_2/2 + t)$ with real $t$. On $(0, \omega_1/2]$, $\wp$ falls from $\infty$ to $e_1$. On $\omega_2/2 + [0, \omega_1/2]$ it rises from $e_3$ to $e_2$. So bisection finds $t$ from $X$, and the sign of $Y$ picks $t$ or $\omega_1 - t$.

::: algorithm alg:ctor-wp-map (The map to the curve and back)
Input: a lattice with invariants $g_2$, $g_3$ and a $z \in \mathbb{C}$; or a real curve and a point $(x, y)$ of $E(\mathbb{R})$.
1. To the curve: reduce $z$ modulo $\Lambda$, and scale so that the shortest period has length 1
2. | halve $z$ $k$ times until $|z| \leq 1/3$; sum 40 terms of the Laurent series with @eq:ctor-laurent
3. | apply @eq:ctor-double $k$ times, undo the scaling, and return $(\wp(z), \wp'(z))$
4. Back: $(X, Y) \gets$ @eq:ctor-to-lattice; if $X \geq e_1$, bisect for $t \in (0, \omega_1/2]$ with $\wp(t) = X$
5. | return $t$ if $Y \leq 0$, and $\omega_1 - t$ if $Y > 0$
6. If $e_3 \leq X \leq e_2$: bisect for $t \in [0, \omega_1/2]$ with $\wp(\omega_2/2 + t) = X$
7. | return $\omega_2/2 + t$ if $Y \geq 0$, and $\omega_2/2 + \omega_1 - t$ if $Y < 0$
:::

After the scaling every lattice point other than $0$ has $|\omega| \geq 1$, so at $|z| \leq 1/3$ the terms of the series fall by about a factor $9$ each. Each doubling loses a little precision to cancellation, and the halving keeps $k$ small.

```go file=examples/T4/torus/wp.go region=wp
// Wp returns wp(z) and wp'(z) for the lattice Z w1 + Z w2 with invariants
// g2 and g3, for z not in the lattice. It moves z into the parallelogram
// centred at 0 and scales the lattice so that its shortest period has
// length 1. It halves z k times until |z| <= 1/3, sums the Laurent series
// and doubles k times by X -> m^2/4 - 2X, Y -> -Y - m(X' - X), with the
// slope m = (12X^2 - g2)/(2Y) of the tangent.
func Wp(z, w1, w2, g2, g3 complex128) (p, dp complex128) {
    w1, w2 = reduce(w1, w2)
    // z = s w1 + t w2 with real s, t; subtract the nearest lattice point.
    det := imag(cmplx.Conj(w1) * w2)
    s := imag(z*cmplx.Conj(w2)) / -det
    t := imag(cmplx.Conj(w1)*z) / det
    z -= complex(math.Round(s), 0)*w1 + complex(math.Round(t), 0)*w2
    // wp(z; L) = r^-2 wp(z/r; L/r), g2(L/r) = r^4 g2, g3(L/r) = r^6 g3.
    r := complex(cmplx.Abs(w1), 0) // the shortest period of a reduced basis
    z /= r
    g2, g3 = g2*r*r*r*r, g3*r*r*r*r*r*r
    k := 0
    for cmplx.Abs(z) > 1.0/3 {
        z /= 2
        k++
    }
    c := laurent(g2, g3, 40) // the terms fall like 9^-k
    z2 := z * z
    p, dp = 1/z2, -2/(z2*z)
    zk := complex(1, 0) // z^(2j-4)
    for j := 2; j < len(c); j++ {
        p += c[j] * zk * z2
        dp += complex(float64(2*j-2), 0) * c[j] * zk * z
        zk *= z2
    }
    for range k {
        m := (12*p*p - g2) / (2 * dp)
        p2 := m*m/4 - 2*p
        dp = -dp - m*(p2-p)
        p = p2
    }
    return p / (r * r), dp / (r * r * r)
}
```

```go file=examples/T4/torus/wp.go region=log
// Log returns a z with (wp(z), wp'(z)) = (X, Y) for the real point (x, y)
// of c, where (X, Y) = c.ToLattice(x, y). On the branch X >= e1 it bisects
// on (0, w1/2], where wp falls from infinity to e1, and takes w1 - z when
// Y > 0. On the oval e3 <= X <= e2 (only when disc > 0) it bisects on
// w2/2 + [0, w1/2], where wp rises from e3 to e2, and takes w2/2 + w1 - t
// when Y < 0.
func (c Curve) Log(x, y float64) (complex128, error) {
    w1, w2, err := c.Periods()
    if err != nil {
        return 0, err
    }
    g2, g3, _ := c.Invariants()
    X, Y := c.ToLattice(x, y)
    if math.Abs(Y*Y-(4*X*X*X-g2*X-g3)) > 1e-9*(1+Y*Y) {
        return 0, ErrNotOnCurve
    }
    G2, G3 := complex(g2, 0), complex(g3, 0)
    wpAt := func(z complex128) float64 {
        p, _ := Wp(z, w1, w2, G2, G3)
        return real(p)
    }
    h := real(w1) / 2
    e1 := wpAt(complex(h, 0))
    var base complex128 // the bisection runs over base + [lo, hi]
    falling := X >= e1
    if !falling {
        base = complex(0, imag(w2)/2) // only reached when disc > 0
    }
    lo, hi := 0.0, h
    for range 200 {
        mid := (lo + hi) / 2
        if mid == lo || mid == hi {
            break
        }
        v := wpAt(base + complex(mid, 0))
        if (v > X) == falling {
            lo = mid
        } else {
            hi = mid
        }
    }
    t := (lo + hi) / 2
    switch {
    case falling && Y > 0:
        return complex(real(w1)-t, 0), nil
    case falling:
        return complex(t, 0), nil
    case Y < 0:
        return base + complex(real(w1)-t, 0), nil
    }
    return base + complex(t, 0), nil
}
```

For $y^2 + y = x^3 - x$ take $P = (0, 0)$. In @eq:ctor-37a it is $(X, Y) = (0, 1)$, and $e_3 \leq 0 \leq e_2$, so $P$ lies on the oval. The algorithm gives
$$ z(P) = \frac{\omega_2}{2} + 0.9295927152853957\ldots , \qquad z(2P) = 1.8591854305707913\ldots $$
for $2P = (1, 0)$, on the branch. Indeed $2z(P) = \omega_2 + 2 \cdot 0.92959\ldots \equiv z(2P)$, and the test `TestLog` checks this. Cremona's tables list $P$ as a generator of $E(\mathbb{Q}) \cong \mathbb{Z}$ [@cremona1997]. Since $z(nP) = nz(P)$ has imaginary part $\equiv n\operatorname{Im}\omega_2/2$, the multiples $nP$ lie on the oval for odd $n$ and on the branch for even $n$.

::: check chk:ctor-real
1. Which of $y^2 = x^3 - x$, $y^2 = x^3 - 2$ and $y^2 + y = x^3 - x$ have a rectangular lattice?
2. For a rectangular lattice, name the $z$ of the three real points of order 2, and say which piece of $E(\mathbb{R})$ each lies on.
3. Why does a curve over $\mathbb{R}$ with $\Delta < 0$ have exactly one real point of order 2?
:::
