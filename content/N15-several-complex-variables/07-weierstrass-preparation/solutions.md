---
title: Solutions
---

## Check yourself

::: answer chk:wprp-opening
The three terms of $-a_1$ are $0.0666667 - 0.0002963 - 0.0000009 = 0.0663694$, rounded, and the two terms of $a_2$ are $0.2 - 0.0011111 = 0.1988889$. The numbers $0.0664$ and $0.1989$ agree with them. For $z = 0$ both zeros are $0$, so the sum and the product are $0$.
:::

::: answer chk:wprp-germs
1. The germ $z$ is $0$ for $z = 0$, so it is not regular in $w$. The others are, with the orders 3, 1 and $0$: for $z = 0$ they are $w^3$, $w$ and $1$.
2. $f(L_b(z, w)) = (z + bw)^2 - w^2$, and for $z = 0$ this is $(b^2 - 1)w^2$. So all $b$ except $1$ and $-1$ serve. For $b = \pm 1$ the germ is $z^2 \pm 2zw$, and it is not regular in $w$.
:::

::: answer chk:wprp-preparation
1. $w^3$ is a Weierstrass polynomial itself. In the second germ $1 + z + w$ is a unit, so the polynomial is $w^2 - z$.
2. For $0 < |w| \le 1$ we have $|e^w - 1 - w| \ge |w|^2 \left( \frac12 - \sum_{m \ge 3} \frac{1}{m!} \right) = (3 - e)|w|^2 > 0$. This is condition 1. For $|w| = 1$ and $|z| \le 0.28$ the bound is $3 - e > 0.28 \ge |z|$, so the sum is not $0$. This is condition 2.
:::

::: answer chk:wprp-division
1. $w^2 = (w + z)(w - z) + z^2$, so the remainder is $z^2$. For any $g$ the remainder is a function $r(z)$. Put $w = z$ in $g = q \cdot (w - z) + r$. This gives $r(z) = g(z, z)$.
2. $q = 0$ and $r = z$. The function $z$ is already a polynomial of degree less than 2 in $w$, and the division is unique.
:::

::: answer chk:wprp-noetherian
1. $w^2 - z^5$ is irreducible: a factorization would give $a \in \mathcal{O}_1$ with $a^2 = z^5$, but the order of a square is even. $w^2 - z^4 = (w - z^2)(w + z^2)$ is not.
2. Each germ in $\mathcal{O}_1$ that is not $0$ is $z^k$ times a unit. So $z$ is the only irreducible element up to units.
:::

::: answer chk:wprp-closure
1. The remainder of $z$ is $(r_0, r_1) = (z, 0)$, and $z^2$ does not divide $z$. The multiple $z^2$ is in $I$: it is $w \cdot zw - z(w^2 - z)$.
2. No. The limit is $w^2 - z$, and it is not a unit. The units do not form a module. The ideal that the units generate is all of $\mathcal{O}_2$, and the limit is in it, as the theorem says.
:::

::: answer chk:wprp-puiseux
1. The zeros are $i^jz^{1/2}$ for $j = 0, 1, 2, 3$. One turn multiplies $z^{1/2}$ by $-1$. So it exchanges the zeros with $j = 0, 2$ and those with $j = 1, 3$. The permutation has two cycles, and the polynomial is not irreducible: $w^4 - z^2 = (w^2 - z)(w^2 + z)$.
2. The edge goes from $(0, 3)$ to $(2, 0)$. It has the slope $-\frac32$ and the length 2. Both zeros have the order $\frac32$, and the first coefficients solve $X^2 - 1 = 0$. The series is $z^{3/2}$, that is, $h(t) = t^3$ and $d = 2$.
:::

::: answer chk:wprp-finite
1. The dimension is 1, by @thm:wprp-noether, since the ring is a finite extension of $\mathbb{C}\{z\} = \mathcal{O}_1$. The basis is $1, w, w^2$.
2. By @ex:wprp-ideal $F$ is in $I$ exactly if three linear conditions on its Taylor coefficients hold. So $\mathcal{O}_2/I$ has the dimension 3 over $\mathbb{C}$, and $d = 0$. The conditions show that $z$, $w$ and $w^2$ are not in $I$. But $z^2 \in I$, and $w^3 = wW + zw \in I$. So $I$ contains $z^j$ for $j \ge 2$ and $w^j$ for $j \ge 3$.
:::

## Exercises

::: solution exr:wprp-orders
We put $z = 0$ and look for the first power of $w$.

1. $\sin w$ has a zero of order 1. The germ has the order 1.
2. $w^2$, so the order in $w$ is 2, and the order of the germ is 2.
3. $z e^w$ is $0$ for $z = 0$. It is not regular in $w$. The order of the germ is 1.
4. $\cos w - 1 = -\frac{w^2}{2} + \cdots$, so the order in $w$ is 2. The first part is $z^2 - \frac{w^2}{2}$, so the order of the germ is 2.
5. $w - \sin w = \frac{w^3}{6} - \cdots$, so the order in $w$ is 3. The first part is $zw$, so the order of the germ is 2.
:::

::: solution exr:wprp-units
The values at $0$ are $1$, $0$, $1$ and $2$. So all germs except $e^z - 1$ are units. In general $f$ is a unit exactly if $f(0) \ne 0$, by @prop:wprp-ring. The function $f(0, z_n)$ of one variable has the value $f(0)$ at $z_n = 0$. If $f(0) \ne 0$, then $1/f(0, z_n)$ is holomorphic near $0$. If $f(0) = 0$, then $f(0, z_n)$ is $0$ at the point $z_n = 0$, and no holomorphic function is its inverse there.
:::

::: solution exr:wprp-sine
In $w$ the germ is regular of order 1. Its zero over $z$ is $w = \arcsin z$, the inverse function of the sine near $0$. So the polynomial is
$$ W = w - \arcsin z = w - z - \frac{z^3}{6} - \frac{3z^5}{40} - \cdots . $$
In $z$ the germ is regular of order 1 too, and $\sin w - z = (-1) \cdot (z - \sin w)$. The polynomial is $z - \sin w$, and the unit is $-1$.
:::

::: solution exr:wprp-fourth
$w^4 = (w^2 + z)(w^2 - z) + z^2$. So $q = w^2 + z$ and $r = z^2$.

Let $f = w^2 + zw - z$. It is a Weierstrass polynomial, and we can use the division of polynomials. From $w^2 = f + z - zw$ we get
$$ w^4 = w^2f + zw^2 - zw^3 , \qquad w^3 = wf + zw - zw^2 . $$
So $w^4 = (w^2 - zw)f + (z + z^2)w^2 - z^2w$, and with $w^2 = f + z - zw$ again
$$ w^4 = (w^2 - zw + z + z^2)f + (z^2 + z^3) - (2z^2 + z^3)w . $$
The remainder is $r = z^2 + z^3 - (2z^2 + z^3)w$.
:::

::: solution exr:wprp-cubic-discriminant
The coefficients are $a_1 = 0$, $a_2 = a$ and $a_3 = b$. Newton's formulas give $s_1 = 0$, $s_2 = -2a$ and $s_3 = -3b$. From $w_i^4 = -aw_i^2 - bw_i$ we get $s_4 = -as_2 - bs_1 = 2a^2$. With $s_0 = 3$ the determinant is
$$ \begin{vmatrix} 3 & 0 & -2a \\ 0 & -2a & -3b \\ -2a & -3b & 2a^2 \end{vmatrix} = 3(-4a^3 - 9b^2) + 8a^3 = -4a^3 - 27b^2 . $$
If this germ in $\mathcal{O}_1$ is not $0$, then it has no zeros for small $z \ne 0$, and there the three zeros are different. The exception is $4a^3 = -27b^2$. If $a = b = 0$, take $c = 0$. Otherwise $3 \operatorname{ord} a = 2 \operatorname{ord} b$, so $\operatorname{ord} a$ is even. Hence $a = -3c^2$ with $c \in \mathcal{O}_1$, and $b^2 = 4c^6$. We choose the sign of $c$ with $b = 2c^3$. So the exceptions are the polynomials $(w - c)^2(w + 2c)$ with $c \in \mathcal{O}_1$ and $c(0) = 0$.
:::

::: solution exr:wprp-principal
Let $I \ne 0$, and let $m$ be the least order of the elements of $I$. An element $f$ of order $m$ is $z^mu$ with a unit $u$, so $z^m \in I$. Each other element has order at least $m$, so it is a multiple of $z^m$. Hence $I = (z^m)$.

If $f_1, \dots, f_s$ generate $I$, then each combination has an order that is at least the least order of the $f_i$. So $m = \min_i \operatorname{ord} f_i$. The intersection of $(z^a)$ and $(z^b)$ consists of the germs whose order is at least $a$ and at least $b$. It is generated by $z^{\max(a, b)}$.
:::

::: solution exr:wprp-irreducible
1. $w^2 - z^2(1 + z^2) = (w - z\sqrt{1 + z^2})(w + z\sqrt{1 + z^2})$. Both factors have order 1, so they are irreducible.
2. The Newton polygon has one edge, from $(0, 4)$ to $(3, 0)$. So the three zeros have the order $\frac43$. By @lem:wprp-factors a factorization would have a Weierstrass polynomial of degree 1 or 2 as a factor. Its constant term is, up to sign, the product of one or two zeros. It has the order $\frac43$ or $\frac83$. But the order of a germ in $\mathcal{O}_1$ is an integer. So $w^3 - z^4$ is irreducible.
3. The germ is $(w - z)^2 - z^3$. In the coordinates $(z, v)$ with $v = w - z$ it is $v^2 - z^3$. This is irreducible, since $z^3$ is not a square in $\mathcal{O}_1$. A change of coordinates is an automorphism of $\mathcal{O}_2$, so the given germ is irreducible.
:::

::: solution exr:wprp-entire
1. Let $I$ be the set of the entire functions $f$ with $f(m) = 0$ for all integers $m$ except finitely many. The sum of two such functions and each multiple are of this kind, so $I$ is an ideal. Suppose that $f_1, \dots, f_s$ generate it. Then there is an integer $N$ at which all $f_i$ vanish, and so all elements of $I$ vanish at $N$. But $\sin(\pi z)/(z - N)$ is entire, it is in $I$, and its value at $N$ is $\pi \cos \pi N \ne 0$. This is a contradiction.
2. The units are the entire functions without zeros. Let $f$ be irreducible. It is no unit, so it has a zero $a$, and $f = (z - a)g$ with an entire function $g$. Since $z - a$ is no unit, $g$ is a unit. So $f$ has exactly one zero, and a finite product of irreducible elements has finitely many zeros. But $\sin \pi z$ has infinitely many. In a factorial ring each element other than $0$ and the units is a finite product of irreducible elements. So $\mathcal{O}(\mathbb{C})$ is not factorial.
:::

::: solution exr:wprp-no-isolated
For $f = 0$ both statements hold, since $\mathcal{O}_n$ contains all powers of $z_1$. Let $f \ne 0$. By @lem:wprp-regular we may assume that $f$ is regular in $z_n$. Its order $k$ is at least 1, since $f(0) = 0$. By @lem:wprp-good each neighborhood of $0$ contains a good polydisc $P' \times D$, and for each $z' \in P'$ there is a zero $(z', z_n)$ with $z_n \in D$. Since $n - 1 \ge 1$, the polydisc $P'$ has infinitely many points. So there are infinitely many zeros.

By @prop:wprp-free $\mathcal{O}_n/(f)$ is a free module over $\mathcal{O}_{n - 1}$ of rank $k \ge 1$. The ring $\mathcal{O}_{n - 1}$ contains the powers of $z_1$, so its dimension over $\mathbb{C}$ is infinite.

The germs $z$ and $w$ in $\mathcal{O}_2$ have $0$ as their only common zero.
:::

::: solution exr:wprp-hensel-root
1. We apply @lem:wprp-hensel with $\lambda_1 = \lambda$ and $k_1 = 1$. It gives $F = (w - a)G$ with $a \in \mathcal{O}_{n - 1}$, $a(0) = \lambda$ and $G(0, \lambda) \ne 0$. So $a$ is a zero. Let $b$ be another one with $b(0) = \lambda$. Then $(b - a) \, G(z', b(z')) = 0$, and $G(z', b(z'))$ has the value $G(0, \lambda) \ne 0$ at $0$. So it is a unit, and $b = a$.
2. Let $u$ be a unit, and let $F = w^m - u$. The polynomial $F(0, w) = w^m - u(0)$ has $m$ different simple zeros, because $u(0) \ne 0$. By part 1 each of them belongs to exactly one zero $a \in \mathcal{O}_{n - 1}$ of $F$. The value at $0$ of each zero of $F$ is one of these $m$ numbers. So there are exactly $m$ roots.
3. Here $F = w^3 - w + z$ and $F(0, w) = w(w - 1)(w + 1)$, so $\lambda = 1$ is simple. Put $a = 1 + \alpha z + \beta z^2 + \cdots$. Then
$$ a^3 = 1 + 3\alpha z + (3\beta + 3\alpha^2)z^2 + \cdots . $$
The coefficient of $z$ in $a^3 - a + z$ is $2\alpha + 1$, so $\alpha = -\frac12$. The coefficient of $z^2$ is $2\beta + 3\alpha^2$, so $\beta = -\frac38$. Hence $a = 1 - \frac{z}{2} - \frac{3z^2}{8} + \cdots$.
:::

::: solution exr:wprp-implicit
We use induction on $m$.

*One equation.* Let $m = 1$. Then $\partial f/\partial y \ne 0$ at $0$, so $f(0, y)$ has a zero of order 1. The germ $f$ is regular of order 1 in $y$. By @thm:wprp-preparation $f = u \cdot (y - h(x))$ near $0$ with $u$ without zeros. So $f = 0$ is the graph of $h$ near $0$.

*From $m - 1$ to $m$.* The last column of the matrix $(\partial f_i/\partial y_j)(0)$ is not $0$. We number the equations such that $\partial f_m/\partial y_m \ne 0$ at $0$. Let $y' = (y_1, \dots, y_{m - 1})$. By the first case, $f_m = 0$ means $y_m = \eta(x, y')$ near $0$. Put $g_i(x, y') = f_i(x, y', \eta(x, y'))$ for $i < m$. From $f_m(x, y', \eta(x, y')) = 0$ we get $\partial \eta/\partial y_j = -(\partial f_m/\partial y_j)/(\partial f_m/\partial y_m)$, so
$$ \frac{\partial g_i}{\partial y_j} = \frac{\partial f_i}{\partial y_j} - \frac{\partial f_i}{\partial y_m} \cdot \frac{\partial f_m/\partial y_j}{\partial f_m/\partial y_m} \quad \text{at } 0 . $$
This is the matrix that we get if we subtract multiples of the last column of $(\partial f_i/\partial y_j)$ from the other columns, so that the last row becomes $(0, \dots, 0, \partial f_m/\partial y_m)$. So the determinant of $(\partial f_i/\partial y_j)(0)$ is $\partial f_m/\partial y_m$ times the determinant of $(\partial g_i/\partial y_j)(0)$, and the second one is not $0$. By the induction hypothesis $g_1 = \dots = g_{m - 1} = 0$ is a graph $y' = h'(x)$ near $0$. So the solutions of all equations are the graph of $h = (h', \eta(x, h'(x)))$.
:::

::: solution exr:wprp-monomials
If one of the two monomials is $1$, then $I = \mathcal{O}_2$ and the dimension is $0$. Let both be different from $1$.

If $\mathcal{O}_2/I$ has finite dimension, then the classes of $1, z, z^2, \dots$ are linearly dependent. So a nonzero polynomial $p(z) = z^m \cdot (\text{unit})$ is in $I$, and $z^m \in I$. Put $w = 0$: one of the generators is not $0$ there, so it is a power $z^a$ with $a \ge 1$. In the same way the other one is $w^e$ with $e \ge 1$. In the other direction, let $I = (z^a, w^e)$. We divide first by $w^e$ and then the coefficients by $z^a$. So each germ is modulo $I$ a combination of the monomials $z^iw^j$ with $i < a$ and $j < e$. A combination of these monomials is in $I$ only if it is $0$, because each term of an element of $I$ is a multiple of $z^a$ or of $w^e$. So the dimension is $ae$.

In $\mathcal{O}_n$ the same argument shows that the generators contain a power of each variable, or $1$. So a proper ideal of finite codimension needs at least $n$ monomials, and $(z_1, \dots, z_n)$ has $n$. The ideal $\mathcal{O}_n$ itself needs only the monomial $1$.
:::

::: solution exr:wprp-quartic
*The first term.* The points of the Newton polygon are $(4, 0)$, $(2, 3)$, $(1, 5)$ and $(0, 6)$. The edge from $(0, 6)$ to $(4, 0)$ has the slope $-\frac32$. The point $(2, 3)$ lies on it, and $(1, 5)$ lies above it, since the edge has the height $4.5$ at $1$. So all zeros have the order $\frac32$, and the first coefficients solve $X^4 - 2X^2 + 1 = (X^2 - 1)^2 = 0$. The zeros begin with $\pm z^{3/2}$, each sign twice.

*The next term.* We write
$$ W = (w^2 - z^3)^2 - 4z^5w - z^7 . $$
Put $z = t^4$ and $w = t^6 + v$, where $v$ has an order greater than 6 in $t$. Then $w^2 - z^3 = 2t^6v + v^2$, and the equation is $(2t^6v + v^2)^2 = 4t^{20}(t^6 + v) + t^{28}$. The smallest terms are $4t^{12}v^2$ and $4t^{26}$, so $v = \pm t^7 + \cdots$. We try $v = t^7$. The left side is $(2t^{13} + t^{14})^2 = 4t^{26} + 4t^{27} + t^{28}$. The right side is $4t^{26} + 4t^{27} + t^{28}$. So $h(t) = t^6 + t^7$ is an exact solution.

*All zeros.* With $h(t)$ also $h(\zeta t)$ is a zero of $W(t^4, \cdot)$ for $\zeta^4 = 1$, since $(\zeta t)^4 = t^4$. If $h(\zeta t) = h(t)$ for all $t$, then $\zeta^6 = \zeta^7 = 1$ and $\zeta = 1$. So the four zeros $h(\zeta t)$ are different, and they are all zeros.

*Irreducible.* By @lem:wprp-factors a factorization in $\mathcal{O}_2$ would give a Weierstrass polynomial $V \in \mathcal{O}_1[w]$ that is a factor of $W$, with a degree between 1 and 3. The set of the zeros of $V(t^4, \cdot)$ does not change if we replace $t$ by $it$. This replacement moves $h(\zeta t)$ to $h(i\zeta t)$, so it permutes the four zeros in one cycle. The only sets that it does not change are the empty set and the set of all four. So there is no such $V$.
:::

::: solution exr:wprp-circle
The program takes the power sums $s_m$ from @eq:wprp-power-sums, with the integral replaced by the mean value over $N$ equal steps on the circle. Then it uses @eq:wprp-newton-formulas.

```go file=examples/N15/weierstrass/circle.go region=circle
// Circle returns the coefficients a[1], ..., a[k] at one point z' of the
// Weierstrass polynomial of f, from N points on the circle |w| = r. Here f
// and df are the function w -> f(z', w) and its derivative.
func Circle(f, df func(complex128) complex128, k, N int, r float64) []complex128 {
    s := make([]complex128, k+1) // the power sums of the zeros
    for l := range N {
        w := cmplx.Rect(r, 2*math.Pi*float64(l)/float64(N))
        t := w * df(w) / f(w) / complex(float64(N), 0)
        for p := range s {
            s[p] += t
            t *= w
        }
    }
    a := make([]complex128, k+1)
    a[0] = 1
    for m := 1; m <= k; m++ {
        for j := range m {
            a[m] -= a[j] * s[m-j]
        }
        a[m] /= complex(float64(m), 0)
    }
    return a
}
```

At $z = 0.1$ the exact values are $a_1 = -0.0663694455$ and $a_2 = 0.1988889407$, rounded. The errors of the program are these.

| Points | Error of $a_1$ | Error of $a_2$ |
|---|---|---|
| 8 | $8.7 \cdot 10^{-4}$ | $2.9 \cdot 10^{-4}$ |
| 16 | $2.1 \cdot 10^{-6}$ | $2.5 \cdot 10^{-7}$ |
| 32 | $3.4 \cdot 10^{-12}$ | $7.5 \cdot 10^{-13}$ |

Twice as many points give about twice as many correct digits. The reason is a geometric series. For $|\alpha| < 1$ the mean value of $w/(w - \alpha) = \sum_j \alpha^jw^{-j}$ over the $N$ points with $w^N = 1$ is $1 + \alpha^N + \alpha^{2N} + \cdots$. The integral gives $1$. The two zeros have the modulus $0.446$, and $0.446^{32} < 10^{-11}$. The other zeros of $f$ lie far outside of the circle, and they give still smaller errors.
:::

::: solution exr:wprp-completion
1. By @prop:wprp-ring $\mathfrak{m}_n^k$ consists of the series without terms of degree less than $k$. So $\mathcal{O}_n/\mathfrak{m}_n^k = \mathbb{C}[z_1, \dots, z_n]/(z_1, \dots, z_n)^k$ for each $k$. The completion is the inverse limit of these rings. By @prop:acmp-power-series it is $\hat{\mathcal{O}}_n$. The ring $\mathcal{O}_n$ is Noetherian and local by @thm:wprp-noetherian, so $\mathfrak{m}_n$ is its Jacobson radical. By @prop:flt-completion $\hat{\mathcal{O}}_n$ is faithfully flat over $\mathcal{O}_n$.
2. Let $A$ have $p$ rows and $q$ columns, and let $M = A\mathcal{O}_n^q \subseteq \mathcal{O}_n^p$. Let $\hat x$ be a formal solution. For each $k$ let $x_k$ be the vector of the parts of $\hat x$ of degree less than $k$. These are polynomials. Then $b - Ax_k = A(\hat x - x_k)$ has no terms of degree less than $k$, so it is in $\mathfrak{m}_n^k\mathcal{O}_n^p$. Hence $b \in M + \mathfrak{m}_n^k\mathcal{O}_n^p$ for each $k$. By @cor:acmp-embeds $b \in M$.
3. Take the equation $x_1 - x_2 = 0$ in $\mathcal{O}_1$, and let $\hat x = (h, h)$ with $h = \sum_k k! \, z^k$. This series converges only for $z = 0$. In @prop:wprp-formal there is one unknown $h$ with $fh = g$ and $f \ne 0$, and the solution is unique. So the formal solution is the convergent one.
:::

::: solution exr:wprp-closed-field
*A field.* Two Puiseux series are functions of one common root $t = z^{1/d}$. As such they are holomorphic for small $t \ne 0$ with at most a pole at $0$. The sum and the product have this property, and so has $1/h$ for $h \ne 0$, since $h = t^mu$ with a unit $u$.

*Zeros of polynomials.* Let $p(w) = w^m + \alpha_1w^{m - 1} + \dots + \alpha_m$ with $m \ge 1$ and convergent Puiseux series $\alpha_j$. Choose $d$ such that all $\alpha_j$ are functions of $t = z^{1/d}$ as above. Choose $N \ge 0$ such that each $t^{jN}\alpha_j$ is holomorphic near $t = 0$ with the value $0$ there. Then
$$ t^{mN}p(t^{-N}v) = v^m + t^N\alpha_1v^{m - 1} + t^{2N}\alpha_2v^{m - 2} + \dots + t^{mN}\alpha_m $$
is a Weierstrass polynomial in $v$ over the ring $\mathcal{O}_1$ of germs in $t$. By @thm:wprp-noetherian and @lem:wprp-factors it has an irreducible factor that is a Weierstrass polynomial, of some degree $e \ge 1$. By @thm:wprp-puiseux this factor has a zero $v = h(t^{1/e})$. So $w = t^{-N}h(t^{1/e})$ is a zero of $p$. It is a convergent Puiseux series in $z$ with the denominator $de$.
:::

::: solution exr:wprp-determinacy
*Step 1.* Let $\mu = 0$. Then $J = \mathcal{O}_n$, and some $\partial_if(0) \ne 0$. By @thm:hsev-inverse $\psi(z) = (z_1, \dots, f(z), \dots, z_n)$, with $f$ in the place $i$, has a holomorphic inverse $\varphi$ near $0$. Then $f \circ \varphi = z_i$ is a polynomial.

Let $\mu \ge 1$. Then $J \ne \mathcal{O}_n$, so all $\partial_if(0) = 0$. Let $V_k = (\mathfrak{m}_n^k + J)/J$, a decreasing sequence of subspaces of $V_0 = \mathcal{O}_n/J$. If $V_{k + 1} = V_k$, then $\mathfrak{m}_nV_k = V_k$, and $V_k = 0$ by @thm:jrad-nakayama. So the dimension goes down in each step until it is $0$. It begins with $\mu$, hence $V_\mu = 0$ and $\mathfrak{m}_n^\mu \subseteq J$. Then $\mathfrak{m}_n^{2\mu + 1} = \mathfrak{m}_n \cdot \mathfrak{m}_n^\mu \cdot \mathfrak{m}_n^\mu \subseteq \mathfrak{m}_nJ^2$.

*Step 2.* The germ $g - f$ has no terms of degree less than $2\mu + 1$, so $g - f \in \mathfrak{m}_n^{2\mu + 1} \subseteq \mathfrak{m}_nJ^2$ by @prop:wprp-ring. The products $\partial_if \, \partial_jf$ generate $J^2$. So $g - f = \sum_{i, j} \partial_if \, \partial_jf \, H_{ij}$ with $H_{ij} \in \mathfrak{m}_n$.

*Step 3.* The Taylor formula in $y$ is
$$ f(z + y) = f(z) + \sum_j \partial_jf(z) \, y_j + \sum_{a, b} y_ay_b \, q_{ab}(z, y) $$
with functions $q_{ab}$ that are holomorphic near $(0, 0)$, because the terms of degree at least 2 in $y$ are in the ideal of the products $y_ay_b$. Put $y_j = \sum_i \partial_if(z) \, Y_{ij}$. Then
$$ f(z + y) - f(z) = \sum_{i, j} \partial_if \, \partial_jf \, \left( Y_{ij} + \sum_{a, b} Y_{ia}Y_{jb} \, q_{ab}(z, y) \right) . $$
So $f(z + y) = g(z)$ holds if for all $i, j$
$$ Y_{ij} + \sum_{a, b} Y_{ia}Y_{jb} \, q_{ab}\Big( z, \Big( \sum_c \partial_cf(z) \, Y_{ce} \Big)_e \Big) = H_{ij}(z) . $$
These are $n^2$ equations for the $n^2$ unknowns $Y_{ij}$, holomorphic near $(z, Y) = (0, 0)$. At $(0, 0)$ both sides are $0$, since $H_{ij}(0) = 0$. The derivative with respect to $Y$ at $(0, 0)$ is the identity, because the second term is quadratic in $Y$. By the implicit function theorem (@thm:hsev-inverse) there is a holomorphic solution $Y(z)$ with $Y(0) = 0$.

Put $\varphi(z) = z + y(z)$ with $y_j = \sum_i \partial_if \, Y_{ij}$. Both $\partial_if$ and $Y_{ij}$ are $0$ at $0$, so $y$ has order at least 2 and $\varphi'(0)$ is the identity. By @thm:hsev-inverse $\varphi$ is a holomorphic change of coordinates near $0$. It satisfies $f \circ \varphi = g$.

A sharper result says that the Taylor polynomial of degree $\mu + 1$ is enough. It is Theorem 9.3.3 in the notes of L. Nicolaescu [@nicolaescu2013]. The proof there is different: it uses the flow of a vector field.
:::

::: solution exr:wprp-lean-division
Compare the coefficients at $X^{j + k}$ in $WH$. The term with $W_k = 1$ is $H_j$, and the other terms are $W_iH_{j + k - i}$ with $i < k$ and $W_i \in I$, or they are $0$. So $H_j = -\sum_{i < k} W_iH_{j + k - i}$. If all coefficients of $H$ are in $I^m$, then by this equation they are in $I^{m + 1}$. By induction each coefficient is in all powers of $I$, so it is $0$.

```lean
import Mathlib.RingTheory.Ideal.Operations
import Mathlib.RingTheory.PowerSeries.Basic

open PowerSeries Finset

theorem quotient_unique {R : Type*} [CommRing R] (I : Ideal R)
    (hI : ⨅ m : ℕ, I ^ m = ⊥) (k : ℕ) (W H : PowerSeries R)
    (h1 : coeff k W = 1) (hlt : ∀ i < k, coeff i W ∈ I)
    (hgt : ∀ i, k < i → coeff i W = 0)
    (h0 : ∀ j, coeff (j + k) (W * H) = 0) : H = 0 := by
  have key : ∀ m j, coeff j H ∈ I ^ m := by
    intro m
    induction m with
    | zero => intro j; simp
    | succ m ih =>
      intro j
      have h := h0 j
      rw [coeff_mul, ← add_sum_erase _ _ (a := (k, j))
        (by simp [add_comm]), h1, one_mul] at h
      rw [eq_neg_of_add_eq_zero_left h]
      refine neg_mem (sum_mem fun p hp => ?_)
      obtain ⟨hne, hp⟩ := mem_erase.1 hp
      have hs := mem_antidiagonal.1 hp
      rcases lt_trichotomy p.1 k with hl | he | hg
      · rw [pow_succ']
        exact Ideal.mul_mem_mul (hlt _ hl) (ih _)
      · exact absurd (Prod.ext he (by simp; omega)) hne
      · rw [hgt _ hg, zero_mul]
        exact zero_mem _
  ext j
  have : coeff j H ∈ ⨅ m : ℕ, I ^ m := by
    rw [Ideal.mem_iInf]
    exact fun m => key m j
  rw [hI] at this
  simpa using this
```
The proof compiles with Mathlib. For $WH = r$ with $r$ of degree less than $k$ the hypothesis `h0` holds. The case $R = \mathcal{O}_{n - 1}$, or the ring of formal series, and $I$ its maximal ideal is the uniqueness in this chapter.
:::
