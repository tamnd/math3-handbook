---
title: Complete formulas
---

The chord and tangent formulas of T4 have cases. One formula adds two different points, another one doubles a point, and the point $O$ and a sum $P + (-P)$ need tests of their own. A program that branches on these cases can take a different time in each case, and the case can depend on the secret scalar. An adversary who measures the time then learns digits of the key. This section gives a curve on which one formula adds every pair of points, doubles included, and a second form of the same curve on which the ladder needs only one coordinate.

::: definition def:eccp-edwards (Edwards curve)
Let $p$ be an odd prime and let $d \in \mathbb{F}_p$ with $d \ne 0, 1$. The **Edwards curve** $E_d$ is the curve
$$ x^2 + y^2 = 1 + d x^2 y^2 . $$ {#eq:eccp-edwards}
For two points $P_1 = (x_1, y_1)$ and $P_2 = (x_2, y_2)$ of $E_d(\mathbb{F}_p)$ with $d x_1 x_2 y_1 y_2 \ne \pm 1$, their *Edwards sum* is
$$ P_1 + P_2 = \left( \frac{x_1 y_2 + y_1 x_2}{1 + d x_1 x_2 y_1 y_2},\ \frac{y_1 y_2 - x_1 x_2}{1 - d x_1 x_2 y_1 y_2} \right) . $$ {#eq:eccp-edwards-add}
:::

For $d = 0$ the equation is the circle $x^2 + y^2 = 1$, and @eq:eccp-edwards-add is the addition of angles: with $x = \sin \alpha$ and $y = \cos \alpha$ the sum is $(\sin(\alpha + \beta), \cos(\alpha + \beta))$. The Edwards curve bends the circle, as @fig:eccp-edwards shows, and the formula keeps the form of the addition law. The point $(0, 1)$ is the neutral element, and the inverse of $(x, y)$ is $(-x, y)$ (@exr:eccp-edwards-identity). There is no point at infinity to treat apart, and a double $2P$ is the sum $P + P$ by the same formula.

::: figure fig:eccp-edwards {fig=c9-eccp-edwards width=0.62}
The real Edwards curve $x^2 + y^2 = 1 - 30x^2y^2$, with two points $P_1$ and $P_2$, their Edwards sum $P_1 + P_2$ and the neutral element $(0, 1)$. The dashed circle is the case $d = 0$. Since $d < 0$ is not a square in $\mathbb{R}$, the formula holds for all pairs of real points.
:::

::: theorem thm:eccp-edwards-complete (The Edwards law is complete)
Let $p > 3$ be a prime and let $d \in \mathbb{F}_p$ be a nonsquare. Then:

1. For all points $P_1, P_2 \in E_d(\mathbb{F}_p)$, $d x_1 x_2 y_1 y_2 \ne \pm 1$. So @eq:eccp-edwards-add gives a sum for every pair, equal or not.
2. The sum lies on $E_d$, and $E_d(\mathbb{F}_p)$ with this sum is an abelian group, with neutral element $(0, 1)$ and $-(x, y) = (-x, y)$.
:::

::: proof
Part 1. Suppose that $\varepsilon = d x_1 x_2 y_1 y_2$ is $1$ or $-1$. Then $x_1, x_2, y_1, y_2$ are not 0, and $d x_1^2 y_1^2 \cdot d x_2^2 y_2^2 = \varepsilon^2 = 1$. With @eq:eccp-edwards for $P_2$,
$$ d x_1^2 y_1^2 (x_2^2 + y_2^2) = d x_1^2 y_1^2 (1 + d x_2^2 y_2^2) = d x_1^2 y_1^2 + 1 = x_1^2 + y_1^2 , $$
where the last step is @eq:eccp-edwards for $P_1$. Since $2 \varepsilon x_1 y_1 = 2 d x_1^2 y_1^2 x_2 y_2$, we add or subtract it on both sides and get
$$ (x_1 + \varepsilon y_1)^2 = d x_1^2 y_1^2 (x_2 + y_2)^2 , \qquad (x_1 - \varepsilon y_1)^2 = d x_1^2 y_1^2 (x_2 - y_2)^2 . $$
The numbers $x_2 + y_2$ and $x_2 - y_2$ are not both 0, since their sum $2x_2$ is not 0. If $x_2 + y_2 \ne 0$, the first equation gives $d = \bigl( (x_1 + \varepsilon y_1) / (x_1 y_1 (x_2 + y_2)) \bigr)^2$, and else the second one gives $d$ as a square in the same way. Both contradict the choice of $d$.

Part 2 follows from part 1 of @prop:eccp-montgomery-form below. There a bijection $\psi$ from $E_d(\mathbb{F}_p)$ onto the group of a Montgomery curve carries @eq:eccp-edwards-add to the group law of that curve, so $P_1 + P_2 = \psi^{-1}(\psi(P_1) + \psi(P_2))$ lies on $E_d$. Each group axiom moves through $\psi^{-1}$: for example $(P_1 + P_2) + P_3$ and $P_1 + (P_2 + P_3)$ have the same image $\psi(P_1) + \psi(P_2) + \psi(P_3)$, so they are equal. The neutral element is $\psi^{-1}(O) = (0, 1)$, and the inverse of $P$ is $\psi^{-1}(-\psi(P))$, which is $(-x, y)$.
:::

The hypothesis on $d$ is needed. For a square $d$ there are pairs of points where a denominator of @eq:eccp-edwards-add is 0 (@exr:eccp-square-d). A nonsquare $d$ exists for every odd $p$, since half of the nonzero elements of $\mathbb{F}_p$ are not squares.

## Montgomery form

A **Montgomery curve** is a curve $M_{A,B}$ with equation
$$ B v^2 = u^3 + A u^2 + u , \qquad B \ne 0,\ A \ne \pm 2 . $$ {#eq:eccp-montgomery}
The roots of $u^3 + Au^2 + u = u(u^2 + Au + 1)$ are distinct, since $u^2 + Au + 1$ has discriminant $A^2 - 4 \ne 0$ and does not vanish at 0. For $p > 3$ the substitution $u = Bs - A/3$, $v = Bt$ turns @eq:eccp-montgomery into the Weierstrass equation
$$ t^2 = s^3 + \frac{3 - A^2}{3B^2} s + \frac{2A^3 - 9A}{27B^3} , $$
which is nonsingular because the roots stay distinct. The substitution maps lines to lines, so the chord and tangent law of @thm:glaw-group-law works on $M_{A,B}$ with its point $O$ at infinity. For points $P_1 \ne -P_2$ other than $O$ it reads
$$ u_3 = B\lambda^2 - A - u_1 - u_2 , \qquad v_3 = \lambda (u_1 - u_3) - v_1 , $$ {#eq:eccp-montgomery-add}
with $\lambda = (v_2 - v_1)/(u_2 - u_1)$ for $u_1 \ne u_2$ and $\lambda = (3u_1^2 + 2Au_1 + 1)/(2Bv_1)$ for $P_1 = P_2$. Indeed the line $v = v_1 + \lambda(u - u_1)$ meets the curve where $u^3 + (A - B\lambda^2) u^2 + \dots = 0$, so the three roots have sum $B\lambda^2 - A$. And $-(u, v) = (u, -v)$.

::: proposition prop:eccp-montgomery-form (Edwards form and Montgomery form)
Let $p > 3$ be a prime, let $d \in \mathbb{F}_p$ be a nonsquare, and put $A = 2(1 + d)/(1 - d)$ and $B = 4/(1 - d)$.

1. The map $\psi$ with $\psi(0, 1) = O$, $\psi(0, -1) = (0, 0)$ and
$$ \psi(x, y) = \left( \frac{1 + y}{1 - y},\ \frac{1 + y}{(1 - y)x} \right) \quad \text{for } x \ne 0 $$ {#eq:eccp-psi}
is a bijection from $E_d(\mathbb{F}_p)$ onto $M_{A,B}(\mathbb{F}_p)$. For all $P_1, P_2 \in E_d(\mathbb{F}_p)$ the Edwards sum lies on $E_d$ and $\psi(P_1 + P_2) = \psi(P_1) + \psi(P_2)$.
2. Write $u(P)$ for the first coordinate of a point $P \ne O$ of $M_{A,B}$. If $P, Q \ne O$, $P \ne \pm Q$ and $P - Q \ne (0, 0)$, then
$$ u(P + Q)\, u(P - Q) = \left( \frac{u(P) u(Q) - 1}{u(P) - u(Q)} \right)^2 . $$ {#eq:eccp-xadd}
If $2P \ne O$, then $u(2P) = (u(P)^2 - 1)^2 / \bigl( 4u(P)(u(P)^2 + Au(P) + 1) \bigr)$.
:::

::: proof
We prove part 1; part 2 is @exr:eccp-montgomery-proof. Let $(x, y) \in E_d$ with $x \ne 0$. Then $y \ne 1$, since $y = 1$ in @eq:eccp-edwards gives $x^2 = dx^2$. Put $u = (1 + y)/(1 - y)$ and $v = u/x$. A short computation with the values of $A$ and $B$ gives
$$ u^2 + Au + 1 = \frac{(1 + y)^2 + A(1 - y^2) + (1 - y)^2}{(1 - y)^2} = \frac{B(1 - dy^2)}{(1 - y)^2} . $$
Then $Bv^2 = u^3 + Au^2 + u$ means $Bu/x^2 = u^2 + Au + 1$, that is $(1 + y)(1 - y) = x^2(1 - dy^2)$, and this is @eq:eccp-edwards. So $\psi$ maps into $M_{A,B}$. Conversely, $M_{A,B}$ has no point with $u = -1$: there $Bv^2 = A - 2 = 4d/(1 - d)$, so $v^2 = d$. And $(0, 0)$ is its only point with $v = 0$, since $u^2 + Au + 1$ has the nonsquare discriminant $A^2 - 4 = 16d/(1 - d)^2$. So every other point $(u, v)$ has $u \ne 0, -1$ and $v \ne 0$, and $(x, y) = (u/v, (u - 1)/(u + 1))$ is the only point with image $(u, v)$, by the same computation read backwards. Together with $(0, \pm 1) \mapsto O, (0, 0)$, this makes $\psi$ a bijection.

For the sums let $S$ be the Edwards sum of $P_1 = (x_1, y_1)$ and $P_2 = (x_2, y_2)$, which exists by part 1 of @thm:eccp-edwards-complete. Four cases are short. If $P_2 = (0, 1)$, then $S = P_1$. If $P_2 = (-x_1, y_1)$, then $S = (0, (y_1^2 + x_1^2)/(1 + dx_1^2y_1^2)) = (0, 1)$, and $\psi(P_2) = (u_1, -v_1) = -\psi(P_1)$. If $P_2 = (0, -1)$ and $x_1 \ne 0$, then $S = (-x_1, -y_1)$ and $\psi(S) = (1/u_1, -v_1/u_1^2)$, while @eq:eccp-montgomery-add for $(0, 0) + (u_1, v_1)$ gives $\lambda = v_1/u_1$, $u_3 = (u_1^2 + Au_1 + 1)/u_1 - A - u_1 = 1/u_1$ and $v_3 = -v_1/u_1^2$. If $P_2 = (x_1, -y_1)$ with $x_1 \ne 0$, then $S = (0, -1)$, and $\psi(P_2) = \psi((-x_1, y_1) + (0, -1)) = -\psi(P_1) + (0, 0)$ by the two cases before. The formula is symmetric in $P_1$ and $P_2$, so the cases $P_1 = (0, \pm 1)$ are the same. In all other cases $x_1 x_2 \ne 0$, either $P_1 = P_2$ or $y_1 \ne y_2$, and the sum $\psi(P_1) + \psi(P_2)$ is a point $(u_3, v_3)$ with $v_3 \ne 0$. We may also take $y_1 \ne 0$. Indeed the law is symmetric in the two points, and $y_1 = y_2 = 0$ gives $P_2 = (\pm x_1, 0)$, which the short cases cover. Write the slope in the coordinates of $E_d$,
$$ \lambda = \frac{x_1 (1 - y_1)(1 + y_2) - x_2 (1 + y_1)(1 - y_2)}{2 x_1 x_2 (y_2 - y_1)} \quad (y_1 \ne y_2), $$
put it into @eq:eccp-montgomery-add, and replace $d$ by $(x_1^2 + y_1^2 - 1)/(x_1^2 y_1^2)$ from @eq:eccp-edwards. After this substitution the curve equation of $P_2$, times $x_1^2 y_1^2$, is $H = 0$ with
$$ H = x_1^2 y_1^2 (x_2^2 + y_2^2 - 1) - (x_1^2 + y_1^2 - 1)\, x_2^2 y_2^2 . $$
Let $(U, V) = \psi(S)$, from @eq:eccp-psi and @eq:eccp-edwards-add. The differences $u_3 - U$ and $v_3 - V$ are rational functions of $x_1, y_1, x_2, y_2$. Write each of them as one fraction. Then the numerator is a polynomial multiple of $H$, so it is zero at our two points, and $\psi(S) = (u_3, v_3)$. When $P_1 = P_2$, the tangent slope $(3u_1^2 + 2Au_1 + 1)/(2Bv_1)$ takes the place of $\lambda$, only $P_1$ occurs, and both differences are zero as rational functions. These expansions are long but mechanical. We did them with a computer algebra system, and the script `examples/C9/curves/testdata/montgomery_check.py` repeats them: it divides each numerator by $H$ and checks that the remainder is 0. Bernstein and Lange prove the same correspondence with the same split into cases, and they also leave the generic cases to a computer calculation [@bernsteinlange2007, Theorem 3.2]. So $\psi^{-1}(\psi(P_1) + \psi(P_2)) = S$, which shows both claims.
:::

The Go package checks the identity $\psi(P_1 + P_2) = \psi(P_1) + \psi(P_2)$ for all $1004^2$ pairs of points of the next example, and the identity of part 1 of @thm:eccp-edwards-complete for the same pairs.

::: example ex:eccp-edwards-table (An Edwards curve over $\mathbb{F}_{1019}$)
Take $p = 1019$. Since $p \equiv 3 \pmod 8$, the number 2 is not a square, and $34 = 2 \cdot 17$ is not a square either, since $(17/1019) = 1$. The curve $E_{34} : x^2 + y^2 = 1 + 34x^2y^2$ has $1004 = 4 \cdot 251$ points. Its points with $0 \le x \le 4$ are

| $x$ | 0 | 0 | 1 | 2 | 2 | 3 | 3 | 4 | 4 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $y$ | 1 | 1018 | 0 | 138 | 881 | 348 | 671 | 200 | 819 |
| order | 1 | 2 | 4 | 1004 | 1004 | 502 | 251 | 1004 | 1004 |

and each $(x, y)$ with $x \ne 0$ has the partner $(-x, y)$. The formula needs no case: $(2, 138) + (3, 671)$ has $dx_1x_2y_1y_2 = 789$ and is $(642, 467)$, and $(3, 671) + (3, 671) = (620, 94)$. Adding $(1, 0)$ turns $(x, y)$ into $(y, -x)$, a quarter turn, as on the circle.
:::

The Montgomery form of this curve has $A = 2 \cdot 35/(-33)$ and $B = 4/(-33)$ in $\mathbb{F}_{1019}$, that is $A = -33$ and $B = -31$. So $E_{34}$ is the curve $-31v^2 = u^3 - 33u^2 + u$ in other coordinates, and $\psi(3, 671) = (72, 24)$.

## The ladder on one coordinate

Part 2 of @prop:eccp-montgomery-form is what makes Montgomery form fast. The ladder of @alg:eccr-ladder keeps two points $R_0 = mP$ and $R_1 = (m + 1)P$, so their difference is always the input $P$. Then @eq:eccp-xadd gives $u(R_0 + R_1)$ from $u(R_0)$, $u(R_1)$ and $u(P)$ only, and the second formula gives $u(2R_0)$ and $u(2R_1)$. The coordinate $v$ is never needed. To avoid inversions one writes $u = X/Z$ and keeps the pair $(X : Z)$:
$$ X_{2} = (X^2 - Z^2)^2, \quad Z_{2} = 4XZ(X^2 + AXZ + Z^2) , $$ {#eq:eccp-xdbl}
$$ X_{+} = \bigl( (X_0 - Z_0)(X_1 + Z_1) + (X_0 + Z_0)(X_1 - Z_1) \bigr)^2, \quad Z_{+} = u(P) \bigl( (X_0 - Z_0)(X_1 + Z_1) - (X_0 + Z_0)(X_1 - Z_1) \bigr)^2 . $$ {#eq:eccp-xadd-proj}
The sum and the difference in @eq:eccp-xadd-proj are $2(X_0X_1 - Z_0Z_1)$ and $2(X_0Z_1 - Z_0X_1)$, so $X_+/Z_+$ is @eq:eccp-xadd solved for $u(R_0 + R_1)$. The point $O$ is $(1 : 0)$, and every step of the ladder makes the same field operations, whatever the digit. A point and its inverse have the same $u$, so the ladder computes $u(nP)$, which is all that an exchange needs. @fig:eccp-ladder follows $n = 11$ on the curve of @ex:eccp-edwards-table.

::: figure fig:eccp-ladder {fig=c9-eccp-ladder width=0.9}
The ladder for $n = 11 = 1011_2$ on $-31v^2 = u^3 - 33u^2 + u$ over $\mathbb{F}_{1019}$, from $P$ with $u(P) = 72$. Each column shows $u(R_0)$ and $u(R_1)$ after one digit: $(72, 503)$, $(503, 310)$, $(962, 544)$ and $(1005, 47)$, for the multiples $(1, 2)$, $(2, 3)$, $(5, 6)$ and $(11, 12)$. The difference $R_1 - R_0$ is $P$ in every column, which is what @eq:eccp-xadd needs.
:::

```go file=examples/C9/curves/edwards.go region=xladder
// XLadder is u(nP) from u = u(P) by the ladder on one coordinate. The
// registers hold R0 = mP and R1 = (m+1)P as pairs (X : Z), and every digit
// costs one doubling and one addition. It returns ok = false if nP = O.
func (M Montgomery) XLadder(n, u int64) (un int64, ok bool) {
    p, a := M.P, M.A
    dbl := func(x, z int64) (int64, int64) {
        s, t := Mod(x*x-z*z, p), Mod(x*x+a*x%p*z+z*z, p)
        return s * s % p, 4 * x % p * z % p * t % p
    }
    add := func(x0, z0, x1, z1 int64) (int64, int64) {
        f := Mod(x0-z0, p) * Mod(x1+z1, p) % p
        g := Mod(x0+z0, p) * Mod(x1-z1, p) % p
        return (f + g) * (f + g) % p, u * Mod(f-g, p) % p * Mod(f-g, p) % p
    }
    x0, z0, x1, z1 := int64(1), int64(0), Mod(u, p), int64(1)
    for i := 62; i >= 0; i-- {
        if n>>uint(i)&1 == 0 {
            x1, z1 = add(x0, z0, x1, z1)
            x0, z0 = dbl(x0, z0)
        } else {
            x0, z0 = add(x0, z0, x1, z1)
            x1, z1 = dbl(x1, z1)
        }
    }
    if z0 == 0 {
        return 0, false
    }
    return x0 * Inv(z0, p) % p, true
}
```

Curve25519 is the Montgomery curve $v^2 = u^3 + 486662u^2 + u$ over $\mathbb{F}_p$ with $p = 2^{255} - 19$, and the exchange X25519 runs this ladder on $u$ [@bernstein2006]. NIST lists it, and the twisted Edwards curve Edwards25519, $-x^2 + y^2 = 1 + dx^2y^2$ with $d = -121665/121666$, as curves of 128 bits of security [@sp800186, Table 1]. The standard maps one to the other by the formulas of @eq:eccp-psi, with a constant factor $\alpha$, $\alpha^2 = -486664$, in the second coordinate, because the coefficient of $x^2$ is $-1$ here and not 1 [@sp800186, Appendix B.1]. It also notes that $d$ is not a square [@sp800186, Section 3.2.3.1]. Edwards25519 is the curve of the signature scheme EdDSA, which Chapter 8 builds.

A program is constant time in the sense of cryptography when the sequence of its operations and the addresses of its memory accesses do not depend on secret data. The time then gives no information about the key. A complete formula removes the branches on the cases of the group law. The ladder removes the branch on the digit, if the program exchanges $R_0$ and $R_1$ by arithmetic on masks and not with an `if`. Field arithmetic must also avoid branches, for example in the reduction modulo $p$. The toy code of this chapter is not constant time. For real use, the Go package `crypto/ecdh` provides X25519.

::: pitfall pit:eccp-ladder-twist (The ladder accepts every $u$)
The ladder never uses $v$, so it never checks that $u^3 + Au^2 + u$ divided by $B$ is a square. For about half of the values of $u$ it is not, and then $u$ belongs to a point of the quadratic twist, the curve $B'v^2 = u^3 + Au^2 + u$ with a nonsquare $B'/B$. The ladder computes $u(nP)$ on the twist without a warning. So the twist must also have a large prime factor in its order, as for Curve25519, whose twist has order 4 times a prime [@sp800186, Section 3.2.2.1]. @sec:eccp-opening shows what goes wrong otherwise.
:::

::: check chk:eccp-edwards
1. Show that $(1, 0)$ lies on every Edwards curve, and compute $2(1, 0)$ and $4(1, 0)$ with @eq:eccp-edwards-add.
2. On $E_{34}$ over $\mathbb{F}_{1019}$, why can no point have $y = 1$ and $x \ne 0$?
3. The ladder for a scalar of 255 bits makes how many doublings and how many additions of @eq:eccp-xdbl and @eq:eccp-xadd-proj?
:::
