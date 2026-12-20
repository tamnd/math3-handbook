---
title: Computing multiples fast
---

Every protocol of this chapter computes multiples $nP$ with $n$ of about 256 bits. Adding $P$ to itself $n - 1$ times is out of the question. Repeated squaring from T1 (@alg:zn-power-mod) carries over to the curve, with doubling in place of squaring.

## Double and add

Write $n = (d_{L-1} d_{L-2} \dots d_0)_2$ in binary with $d_{L-1} = 1$, so $L$ is the number of binary digits of $n$.

::: algorithm alg:eccr-double-add (Double-and-add)
Input: a point $P$ on an elliptic curve and an integer $n \geq 1$ with binary digits $d_{L-1} \dots d_0$.

1. Set $R \leftarrow P$.
2. For $i = L - 2, L - 3, \dots, 0$: set $R \leftarrow 2R$, and then, if $d_i = 1$, set $R \leftarrow R + P$.
3. Return $R$.
:::

::: proposition prop:eccr-double-add-cost (Cost of double-and-add)
Let $n \geq 1$ have $L$ binary digits, of which $s$ are 1. Then @alg:eccr-double-add returns $nP$ after $L - 1$ doublings and $s - 1$ additions. In total it uses at most $2(L - 1) \leq 2 \log_2 n$ group operations.
:::

::: proof
Let $m_i = (d_{L-1} \dots d_i)_2$, the number formed by the leading digits down to $d_i$. Then $m_{L-1} = 1$ and $m_i = 2m_{i+1} + d_i$. After step 1, $R = m_{L-1}P$. If $R = m_{i+1}P$ before the pass for $i$, then afterwards $R = (2m_{i+1} + d_i)P = m_iP$. So the result is $m_0P = nP$. Each of the $L - 1$ passes doubles once, and adds once for each digit 1 after the leading one. Finally $s - 1 \leq L - 1$ and $2^{L-1} \leq n$.
:::

The proof is that of @prop:zn-power-cost, with sums in place of products. @fig:eccr-double-add traces $n = 89$.

::: figure fig:eccr-double-add {fig=t4-eccr-double-add width=0.95}
Double-and-add for $89 = 1011001_2$. After the leading digit, each of the six digits gives a doubling (D), and each digit 1 also gives an addition of $P$ (A). The multiple of $P$ held in $R$ runs through 1, 2, 4, 5, 10, 11, 22, 44, 88, 89: six doublings and three additions.
:::

For a random $n$ of 256 bits, about half the digits are 1. So $nP$ costs about 255 doublings and 128 additions. Here is the algorithm in Go. The function `Add` is the addition of @sec:eccr-ecm, which over a field is the group law.

```go file=examples/T4/ecc/scalar.go region=double-add
// DoubleAdd is nP for n >= 0, by doubling and adding along the binary
// digits of n from the left. It also returns the number of doublings and
// the number of additions it made.
func DoubleAdd(E *Curve, n *big.Int, P Point) (Point, int, int, error) {
    if n.Sign() == 0 {
        return E.O(), 0, 0, nil
    }
    R, dbl, add := P, 0, 0 // the leading digit 1 gives R = P
    for i := n.BitLen() - 2; i >= 0; i-- {
        var err error
        if R, err = Add(E, R, R); err != nil {
            return R, dbl, add, err
        }
        dbl++
        if n.Bit(i) == 1 {
            if R, err = Add(E, R, P); err != nil {
                return R, dbl, add, err
            }
            add++
        }
    }
    return R, dbl, add, nil
}
```

## Signed digits

On a curve, subtraction costs the same as addition, since $-(x, y) = (x, y')$ with $y' = -y$. So the digits may be $-1$, $0$ and $1$. A signed binary expansion $n = \sum_i d_i 2^i$ with $d_i \in \{-1, 0, 1\}$ drives the same loop, with $R \leftarrow R - P$ when $d_i = -1$.

The useful expansion has no two adjacent nonzero digits. It is the non-adjacent form, and the digits come from the right. If $n$ is even, the digit is 0. If $n$ is odd, the digit is $d = 2 - (n \bmod 4)$, which is 1 or $-1$. In both cases one replaces $n$ by $(n - d)/2$ and continues:
$$ d = \begin{cases} 0 , & n \text{ even} , \\ 2 - (n \bmod 4) , & n \text{ odd} , \end{cases} \qquad n \leftarrow \frac{n - d}{2} . $$ {#eq:eccr-naf}
For odd $n$ the choice of $d$ makes $n - d$ divisible by 4. So the next digit is 0, and no two nonzero digits are adjacent.

For $n = 255 = 11111111_2$, plain double-and-add makes 7 doublings and 7 additions. The signed form is $255 = 2^8 - 1$, so it makes 8 doublings and one subtraction. For $n = 1000$ the binary form has six digits 1, and the signed form $2^{10} - 2^5 + 2^3$ has three nonzero digits.

After each nonzero digit comes a forced 0. At the other places a random $n$ gives a nonzero digit with probability $1/2$. So a nonzero digit is followed on average by one forced 0 and one more 0 before the next nonzero digit. One digit in three is nonzero, against one in two for plain binary. For $n$ of 256 bits this means about 85 additions in place of 128.

## Coordinates without division

Each addition in the affine formulas of @prop:glaw-formulas needs one inversion in $\mathbb{F}_p$. An inversion by the extended Euclidean algorithm is many times slower than a multiplication. Projective coordinates remove it, as in Chapter 1: a point is a triple $(X : Y : Z)$, and $Z = 0$ is the point $O$.

The common choice gives the coordinates different weights. In Jacobian coordinates the triple $(X : Y : Z)$ with $Z \neq 0$ stands for the affine point $(X/Z^2, Y/Z^3)$. The triples $(u^2X : u^3Y : uZ)$ with $u \neq 0$ stand for the same point, and $y^2 = x^3 + ax + b$ becomes $Y^2 = X^3 + aXZ^4 + bZ^6$. For a point with $Y \neq 0$, put
$$ S = 4XY^2 , \quad M = 3X^2 + aZ^4 , \quad X' = M^2 - 2S , \quad Y' = M(S - X') - 8Y^4 , \quad Z' = 2YZ . $$ {#eq:eccr-jacobian-double}
Then $2(X : Y : Z) = (X' : Y' : Z')$. To check this, put $x = X/Z^2$ and $y = Y/Z^3$. The tangent slope is $(3x^2 + a)/(2y) = M/Z'$, and $2x = 8XY^2/Z'^2$. So $x(2P) = (M^2 - 2S)/Z'^2$, and the formula for $y(2P)$ follows in the same way.

For $G = (8 : 4 : 1)$ on $y^2 = x^3 + x + 1$ over $\mathbb{F}_{101}$, @eq:eccr-jacobian-double gives $S = 512 \equiv 7$, $M = 193 \equiv 92$, $X' \equiv 67$, $Y' \equiv 7$ and $Z' = 8$. Back in affine coordinates, $x = 67/64 \equiv 67 \cdot 30 \equiv 91$ and $y = 7/512 \equiv 7/7 = 1$. This is $2G = (91, 1)$, found with one inversion at the end in place of one per step.

A doubling by @eq:eccr-jacobian-double costs a handful of multiplications and squarings in $\mathbb{F}_p$, and an addition costs a few more. Over a computation of $nP$, one inversion at the end replaces hundreds.

## The Montgomery ladder

Double-and-add does an addition only for the digits 1. A spy who measures the time or the power drawn by each step can read the digits of the secret $n$. Montgomery's ladder does the same work for every digit [@montgomery1987].

::: algorithm alg:eccr-ladder (Montgomery ladder)
Input: a point $P$ and an integer $n \geq 1$ with binary digits $d_{L-1} \dots d_0$.

1. Set $R_0 \leftarrow O$ and $R_1 \leftarrow P$.
2. For $i = L - 1, L - 2, \dots, 0$: if $d_i = 0$, set $(R_0, R_1) \leftarrow (2R_0, R_0 + R_1)$; if $d_i = 1$, set $(R_0, R_1) \leftarrow (R_0 + R_1, 2R_1)$.
3. Return $R_0$.
:::

The **Montgomery ladder** keeps two registers whose difference is always $P$.

::: proposition prop:eccr-ladder-correct (The ladder is correct)
Let $m_i = (d_{L-1} \dots d_i)_2$, and $m_L = 0$. After the pass of step 2 for the digit $d_i$, $R_0 = m_iP$ and $R_1 = (m_i + 1)P$. So @alg:eccr-ladder returns $nP$, after exactly $L$ additions and $L$ doublings.
:::

The proof is @exr:eccr-ladder-proof. It rests on $m_i = 2m_{i+1} + d_i$, which shows how both cases keep the pair of consecutive multiples. @fig:eccr-ladder traces $n = 11$.

::: figure fig:eccr-ladder {fig=t4-eccr-ladder width=0.85}
The ladder for $11 = 1011_2$. The two registers hold consecutive multiples $(m, m + 1)$ of $P$: $(0, 1)$ at the start, then $(1, 2)$, $(2, 3)$, $(5, 6)$ and $(11, 12)$. A digit 0 doubles the left register and a digit 1 doubles the right one; the other register receives the sum.
:::

```go file=examples/T4/ecc/scalar.go region=ladder
// Ladder is nP for n >= 0 by the Montgomery ladder. Every digit of n costs
// one addition and one doubling, whatever its value, and R1 - R0 = P
// before and after each step.
func Ladder(E *Curve, n *big.Int, P Point) (Point, error) {
    R0, R1 := E.O(), P
    for i := n.BitLen() - 1; i >= 0; i-- {
        var err error
        if n.Bit(i) == 0 {
            if R1, err = Add(E, R0, R1); err == nil {
                R0, err = Add(E, R0, R0)
            }
        } else {
            if R0, err = Add(E, R0, R1); err == nil {
                R1, err = Add(E, R1, R1)
            }
        }
        if err != nil {
            return R0, err
        }
    }
    return R0, nil
}
```

The listing shows the order of the steps, not a protected implementation: the branch on the digit and the field arithmetic must also run in fixed time. The fixed difference $R_1 - R_0 = P$ has a second use. On a curve $By^2 = x^3 + Ax^2 + x$, the $x$-coordinate of $R_0 + R_1$ follows from the $x$-coordinates of $R_0$, $R_1$ and $P$. So the ladder can run on $x$-coordinates only [@montgomery1987]. Curve25519 in @sec:eccr-ecdsa is built for this.

::: check chk:eccr-scalar
1. List the multiples of $P$ that double-and-add passes through for $n = 13$, and count the doublings and additions.
2. Show that the Jacobian point $(53 : 62 : 2)$ on $y^2 = x^3 + x + 1$ over $\mathbb{F}_{101}$ is $3G = (89, 33)$.
3. Run the ladder for $n = 6$ and list the pairs $(m, m + 1)$.
:::
