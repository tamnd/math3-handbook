---
title: Curves in use
---

T4 showed how to add points on every elliptic curve over a finite field, and how to build the exchange of Diffie and Hellman on the group of points (@def:eccr-ecdh). Miller and Koblitz proposed these groups for cryptography independently [@miller1986; @koblitz1987]. But the formulas work on every curve, and not every curve is safe. Which curves do we use, and why those? This chapter answers the question in two directions. Some curves have a hidden structure that makes the discrete logarithm easy, and a good curve must avoid it. A good curve also needs good programs: a formula with an exception leaks time, and a receiver that does not check its input leaks its key. This section names the curves in use, explains their size, and shows the second danger on a small curve.

## Three curves in use

Three curves of the standards serve as examples in this chapter. Their parameters below are copied from the standards.

| curve | field | equation | cofactor | source |
| --- | --- | --- | --- | --- |
| P-256 | $p = 2^{256} - 2^{224} + 2^{192} + 2^{96} - 1$ | $y^2 = x^3 - 3x + b$ | 1 | [@sp800186, Section 3.2.1.3] |
| Curve25519 | $p = 2^{255} - 19$ | $v^2 = u^3 + 486662u^2 + u$ | 8 | [@sp800186, Section 3.2.2.1] |
| secp256k1 | $p = 2^{256} - 2^{32} - 977$ | $y^2 = x^3 + 7$ | 1 | [@secg2010, Section 2.4.1] |

For P-256 the coefficient $b$ is `0x5ac635d8 aa3a93e7 b3ebbd55 769886bc 651d06b0 cc53b0f6 3bce3c3e 27d2604b`, and the group of points has the prime order $n$ = `0xffffffff 00000000 ffffffff ffffffff bce6faad a7179e84 f3b9cac2 fc632551`. The group of Curve25519 has order $8n$ with the prime $n = 2^{252} + 27742317777372353535851937790883648493$. The group of secp256k1 has the prime order `0xffffffff ffffffff ffffffff fffffffe baaedce6 af48a03b bfd25e8c d0364141`. In all three the order of the base point is a prime of about 256 bits, and a program confirmed that the three values of $n$ are prime. P-256 is a curve of the NIST standard. Curve25519 is the curve of Bernstein in Montgomery form [@bernstein2006], with the ladder of @alg:eccr-ladder, and @sec:eccp-edwards meets it again in Edwards form. The curve secp256k1 has an endomorphism that makes multiples faster, the theme of @sec:eccp-endomorphisms.

## Why 256 bits

The best known algorithms for the discrete logarithm on these curves are the generic ones of Chapter 6. Rho needs about $\sqrt{\pi n/2}$ steps (@thm:eccr-rho-bound), and Shoup's bound says that a generic algorithm needs about $\sqrt{n}$ operations to succeed with probability $\frac12$ (@thm:dlgc-generic-bound). For $n \approx 2^{256}$ this is about $2^{128}$ operations. SP 800-186 states the rule: "if an elliptic curve has a basepoint of order n, then the security strength will be approximately one half of the bit length of n" [@sp800186, Section 3.1.2]. That no faster algorithm exists for these curves is not a theorem. It is an assumption, and no efficient algorithm is known as of 2026.

RSA is different. The number field sieve factors a modulus $N$ in subexponential time (@eq:rsac-nfs-cost), so the modulus must grow much faster than the strength. NIST SP 800-57 matches the two: for a strength of 128 bits it lists RSA moduli of 3072 bits and curve groups of 256 to 383 bits [@barker2020, Table 2]. @fig:eccp-sizes shows its table. SEC 2 makes the same match for secp256k1 [@secg2010, Table 1]. A public key of Curve25519 is 32 bytes long [@bernstein2006], against 384 bytes for a modulus of 3072 bits.

::: figure fig:eccp-sizes {fig=c9-eccp-sizes width=0.75}
Key sizes for the same security strength, after Table 2 of NIST SP 800-57 Part 1, Revision 5 (2020). The black line is the size of the RSA modulus. The coloured line is the least size of the order of a curve group, twice the strength, and the bar above it is the range that the table gives. The scale is logarithmic. The sizes of RSA grow faster, because the number field sieve is subexponential, while the generic methods on curves need about $\sqrt{n}$ steps.
:::

## The running curves

Three curves over $\mathbb{F}_{1019}$ run through the chapter. Each stands for one kind of curve, and a program counted their points.

| curve | equation | points | role |
| --- | --- | --- | --- |
| prime curve | $y^2 = x^3 - 3x + 41$ | 1021, a prime | a curve like P-256 |
| supersingular curve | $y^2 = x^3 + x$ | $1020 = 2^2 \cdot 3 \cdot 5 \cdot 17$ | a curve with a pairing |
| anomalous curve | $y^2 = x^3 + 5x + 33$ | $1019 = p$ | a curve with an easy logarithm |

The prime curve has $a = -3$, as P-256, and a prime number of points, so each point $G \ne O$ generates the whole group. We use $G = (2, 166)$, with $2G = (974, 532)$. @fig:eccp-running shows its points. The supersingular curve returns in @sec:eccp-mov and @sec:eccp-pairings, and the anomalous curve in @sec:eccp-anomalous.

::: figure fig:eccp-running {fig=c9-eccp-running width=0.5}
The 1020 affine points of the prime curve $y^2 = x^3 - 3x + 41$ over $\mathbb{F}_{1019}$; with $O$ there are 1021 points. They look scattered, but they are symmetric about the dashed line, since $(x, y)$ and $(x, -y)$ are both points. The marked points are $G = (2, 166)$, $2G = (974, 532)$ and the public key $K = 437G = (678, 407)$ of @ex:eccp-invalid-curve.
:::

## A point that is not on the curve

The formulas of the group law do not contain the coefficient $b$. A receiver that computes $kQ$ for a point $Q$ that it gets, without a check, computes on whatever curve $Q$ lies on.

::: proposition prop:eccp-invalid-curve (A point off the curve)
Let $p > 3$ be a prime, $E : y^2 = x^3 + ax + b$ a curve over $\mathbb{F}_p$, and $k$ an integer.

1. Let $b' \in \mathbb{F}_p$ with $4a^3 + 27b'^2 \ne 0$, and $E' : y^2 = x^3 + ax + b'$. Double and add (@alg:eccr-double-add) with the formulas for $E$, run on a point $Q \in E'(\mathbb{F}_p)$, returns the multiple $kQ$ in the group $E'(\mathbb{F}_p)$.
2. Each pair $(x_0, y_0) \in \mathbb{F}_p^2$ lies on the curve $y^2 = x^3 + ax + b'$ with $b' = y_0^2 - x_0^3 - ax_0$.
3. Let $0 \le k < n$. Let $Q_1, \dots, Q_r$ be points of orders $\ell_1, \dots, \ell_r$ on such curves, where the $\ell_i$ are pairwise coprime and $\ell_1 \cdots \ell_r \ge n$. Then $kQ_1, \dots, kQ_r$ determine $k$, and $k$ can be found from them with at most $\ell_1 + \dots + \ell_r$ additions of points.
4. Let $\#E(\mathbb{F}_p) = n$ be prime. If the receiver rejects $O$ and every pair that does not satisfy the equation of $E$, then every point that it accepts has order $n$.
:::

::: proof
1. The formulas are @eq:glaw-short-add with the slope $(y_2 - y_1)/(x_2 - x_1)$ or $(3x_1^2 + a)/(2y_1)$, and the rules for $O$ and for $P_2 = -P_1$. None of them contains $b$. The derivation of @prop:glaw-formulas, done for $E'$, gives the same formulas, and by @thm:glaw-group-law they are the group law of $E'(\mathbb{F}_p)$. So each doubling and each addition of the algorithm is a doubling or an addition in $E'(\mathbb{F}_p)$, and the output is $kQ$ there.
2. Solve the equation $y_0^2 = x_0^3 + ax_0 + b'$ for $b'$.
3. Let $r_i = k \bmod \ell_i$. Since $Q_i$ has order $\ell_i$, we have $kQ_i = r_iQ_i$, and the multiples $O, Q_i, 2Q_i, \dots, (\ell_i - 1)Q_i$ are distinct. So $r_i$ is the unique $j < \ell_i$ with $jQ_i = kQ_i$, and the list $Q_i, 2Q_i, \dots$ finds it after fewer than $\ell_i$ additions. By the Chinese remainder theorem the residues $r_i$ determine $k$ modulo $\ell_1 \cdots \ell_r$, and since $0 \le k < n \le \ell_1 \cdots \ell_r$ they determine $k$.
4. An accepted point $Q \ne O$ lies in $E(\mathbb{F}_p)$. By Lagrange's theorem its order divides the prime $n$, and it is not 1, so it is $n$.
:::

An attack that uses parts 1 to 3 is an **invalid curve attack**. Biehl, Meyer and Müller pointed out such attacks on curves [@biehl2000], after Lim and Lee had described the same idea for groups of numbers modulo $p$ [@limlee1997]; the history is in [@bernstein2006, Section 3]. We give the adversary the plainest access, the point $kQ$ itself. A receiver that only uses $kQ$ as a key gives less, but if the adversary can test one guess of $kQ$ at a time, $\ell$ guesses still give $k \bmod \ell$.

::: algorithm alg:eccp-invalid-curve (The key from small groups)
Input: a curve $E : y^2 = x^3 + ax + b$ over $\mathbb{F}_p$ with a point $G$ of prime order $n$, a public key $K = kG$, distinct primes $\ell_1, \dots, \ell_r$ with product at least $n$, and a receiver that returns $kQ$ for each point $Q$ that it gets.

1. For each $i$, find $b' \ne b$ with $4a^3 + 27b'^2 \ne 0$ such that $\ell_i$ divides the number of points of $E' : y^2 = x^3 + ax + b'$, and a point $Q_i \in E'(\mathbb{F}_p)$ of order $\ell_i$.
2. Send $Q_i$ and get $R_i = kQ_i$.
3. Find $r_i < \ell_i$ with $r_iQ_i = R_i$ by computing $Q_i, 2Q_i, \dots$ on $E'$.
4. Find $k_0$ modulo $\ell_1 \cdots \ell_r$ with $k_0 \equiv r_i \pmod{\ell_i}$ for all $i$.
5. Return the $k \equiv k_0$ with $0 \le k < n$ and $kG = K$.
:::

Step 1 works because the number of points of $E'$ moves through the Hasse interval as $b'$ changes. For the prime curve, 917 of the 1017 values $b'$ with $4a^3 + 27b'^2 \ne 0$ give a curve whose number of points has a prime factor at most 11. By @prop:eccp-invalid-curve the answer of step 5 is correct.

```go file=examples/C9/curves/invalid.go region=invalid
// Receiver holds a secret k and answers each point Q with kQ, computed by
// the formulas of Curve.Add, which use A but not B. With Check set it first
// rejects O and every point that is not on E, as in the partial public key
// validation of SP 800-186, Appendix D.1.1.1.
type Receiver struct {
    E     Curve
    k     int64
    Check bool
}

// Answer returns kQ and true, or O and false when the check rejects Q.
func (r Receiver) Answer(Q Point) (Point, bool) {
    if r.Check && (Q.Inf || !r.E.On(Q)) {
        return O, false
    }
    R, _ := r.E.Mul(r.k, Q)
    return R, true
}

// SmallPoint returns the least b' != E.B with 4A^3 + 27b'^2 != 0 for which
// y^2 = x^3 + Ax + b' has a number of points divisible by the prime l, and
// the point of order l with the least x, and of the two with this x the one
// with the least y.
func (E Curve) SmallPoint(l int64) (int64, Point) {
    p := E.M
    for b := int64(0); b < p; b++ {
        if b == E.B || Mod(4*E.A*E.A%p*E.A+27*b*b, p) == 0 {
            continue
        }
        F := Curve{E.A, b, p}
        if F.Count()%l != 0 {
            continue
        }
        for _, Q := range F.Points() {
            if R, _ := F.Mul(l, Q); R.Inf {
                if 2*Q.Y > p {
                    Q = F.Neg(Q)
                }
                return b, Q
            }
        }
    }
    return 0, O
}

// InvalidCurveAttack finds the secret of r from points of the prime orders
// ls, whose product must be at least the order n of G. For each l it sends
// one point Q of order l and finds k mod l by a search among 0, Q, 2Q, ...
// It joins the residues by the Chinese remainder theorem and checks the
// result against the public key K = kG. It returns the key, the number of
// points sent, and false if the receiver rejected a point.
func InvalidCurveAttack(r Receiver, n int64, G, K Point, ls []int64) (int64, int, bool) {
    F := Curve{r.E.A, 0, r.E.M}
    x, m := int64(0), int64(1) // k = x mod m
    for i, l := range ls {
        b, Q := r.E.SmallPoint(l)
        F.B = b
        R, ok := r.Answer(Q)
        if !ok {
            return 0, i + 1, false
        }
        j, S := int64(0), O
        for S != R {
            S, _ = F.Add(S, Q)
            j++
        }
        // Join x mod m with j mod l.
        for x%l != j%l {
            x += m
        }
        m *= l
    }
    for k := x; k < n; k += m {
        if P, _ := r.E.Mul(k, G); P == K {
            return k, len(ls), true
        }
    }
    return 0, len(ls), false
}
```

::: example ex:eccp-invalid-curve (The attack on the prime curve)
The receiver holds $k = 437$ on the prime curve, with public key $K = 437G = (678, 407)$. Take the primes $2, 3, 5, 7, 11$, with product $2310 \ge 1021$. The curve $y^2 = x^3 - 3x$ ($b' = 0$) has $1020 = 2^2 \cdot 3 \cdot 5 \cdot 17$ points, and $y^2 = x^3 - 3x + 11$ has $1001 = 7 \cdot 11 \cdot 13$. The program picks on them the points below, sends them, and reads the answers.

| $\ell$ | $b'$ | $Q$ | answer $kQ$ | $k \bmod \ell$ |
| --- | --- | --- | --- | --- |
| 2 | 0 | $(0, 0)$ | $(0, 0)$ | 1 |
| 3 | 0 | $(581, 315)$ | $(581, 704)$ | 2 |
| 5 | 0 | $(612, 34)$ | $(869, 846)$ | 2 |
| 7 | 11 | $(78, 268)$ | $(800, 737)$ | 3 |
| 11 | 11 | $(83, 396)$ | $(475, 862)$ | 8 |

For $\ell = 3$ the answer is $-Q$, so $k \equiv 2 \pmod 3$. The Chinese remainder theorem gives $k \equiv 437 \pmod{2310}$, and $437G = K$ confirms it. Five points were enough, and the searches took fewer than $2 + 3 + 5 + 7 + 11 = 28$ additions. One point does it too: $Q = (0, 101)$ on $y^2 = x^3 - 3x + 11$ has order 1001, the receiver answers $kQ = (61, 893)$, and Pohlig and Hellman (@prop:eccr-pohlig-hellman) give $k \bmod 1001 = 437$. The program ran the attack for every key from 1 to 1020 and found each one.
:::

::: figure fig:eccp-invalid {fig=c9-eccp-invalid width=0.9}
The five small groups of @ex:eccp-invalid-curve. Each circle holds the multiples $jQ$ of a point $Q$ of prime order $\ell$ on a curve $y^2 = x^3 - 3x + b'$, with $O$ at the top and $Q$ the next point clockwise. The filled point is the answer $kQ = (k \bmod \ell)Q$ of the receiver. The five residues give $k = 437$.
:::

The defence is part 4 of @prop:eccp-invalid-curve. SP 800-186 calls it partial public key validation: reject $O$, reject coordinates outside $[0, p - 1]$, and check the equation $y^2 = x^3 + ax + b$ [@sp800186, Appendix D.1.1.1]. Full validation also checks that $nQ = O$ [@sp800186, Appendix D.1.1.2]. For a curve of prime order such as P-256 the two agree, by part 4. A program with this check gives the attack nothing: the receiver of the Go package rejects the first point.

A ladder that uses only $x$ needs a different argument. Each $x \in \mathbb{F}_p$ is the $x$-coordinate of a point of the curve or of its quadratic twist, so a ladder on $x$ that does not check computes on one of the two groups. Curve25519 was chosen so that this is harmless. Its group has order $8n$, and its twist has order $4n_1$ with $n_1$ prime [@sp800186, Section 3.2.2.1]. Its secret keys are multiples of 8 by definition, so the only small parts, of order 1, 2, 4 or 8, give $k \bmod 8 = 0$ [@bernstein2006, Section 3]. A curve can be safe only together with the programs that use it.

::: check chk:eccp-opening
1. Check that $(2, 166)$ lies on the prime curve over $\mathbb{F}_{1019}$.
2. In @ex:eccp-invalid-curve the answer for $\ell = 2$ is $Q$ itself. What would it be for an even key?
3. Why does a check of the equation not protect a curve with cofactor 4, and what else must the receiver test?
:::
