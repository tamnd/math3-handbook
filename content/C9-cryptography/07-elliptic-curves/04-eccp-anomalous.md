---
title: Anomalous curves
---

By the Hasse bound (@thm:ecff-hasse), a curve over $\mathbb{F}_p$ has $p + 1 - t$ points with $|t| \le 2\sqrt{p}$. A group of prime order looks ideal for cryptography, and the order $p$ itself, with $t = 1$, is one of the primes in this range. An elliptic curve over $\mathbb{F}_p$ with exactly $p$ points is an **anomalous curve**. The third running curve $y^2 = x^3 + 5x + 33$ over $\mathbb{F}_{1019}$ is one. On such a curve the rho method of @thm:eccr-rho-bound still needs about $\sqrt{p}$ steps, but another method needs only $O(\log p)$ operations. This section proves it.

The idea is to leave $\mathbb{F}_p$. Lift the two points to a curve over $\mathbb{Q}$ and multiply them by $p$. The products lie in the kernel of reduction, and there T4, Chapter 3 gives a coordinate $t$ that turns the group law into addition, modulo a power of $p$. On this coordinate the discrete logarithm is a division.

## The lift

Fix a prime $p > 3$ and an elliptic curve $\tilde{E} : y^2 = x^3 + ax + b$ over $\mathbb{F}_p$ with $\# \tilde{E}(\mathbb{F}_p) = p$. Let $\tilde{P} \ne O$ and $\tilde{Q} = k\tilde{P}$ with $0 \le k < p$. If $\tilde{Q}$ is $O$ or $\pm \tilde{P}$, then $k$ is $0$, $1$ or $p - 1$. Otherwise the two points have different first coordinates. Choose integers $x_1, y_1$ whose residues are the coordinates of $\tilde{P}$, and $x_2, y_2$ for $\tilde{Q}$, so that $u = x_1 - x_2$ is prime to $p$. There is exactly one curve
$$ E : y^2 = x^3 + Ax + B , \qquad A = \frac{(y_1^2 - x_1^3) - (y_2^2 - x_2^3)}{x_1 - x_2} , \quad B = y_1^2 - x_1^3 - Ax_1 , $$ {#eq:eccp-lift}
over $\mathbb{Q}$ that passes through $P = (x_1, y_1)$ and $Q = (x_2, y_2)$. The denominators of $A$ and $B$ divide $u$, so they are prime to $p$, and $A, B$ reduce to $a, b$: modulo $p$ the two linear equations for $A$ and $B$ have the unique solution $(a, b)$, since $\tilde{x}_1 \ne \tilde{x}_2$.

T4 works with integer coefficients. The change $(x, y) \mapsto (u^2 x, u^3 y)$ gives the curve $y^2 = x^3 + u^4 A x + u^6 B$ with integer coefficients and maps the group isomorphically. It does not change $v_p(x)$ and $v_p(y)$, and it divides $t = x/y$ by the unit $u$. So the results of T4 that we use hold for $E$ as well, and we apply them to $E$ directly. Here a congruence of rational numbers modulo $p^j$ means that the difference has $p$-adic valuation at least $j$.

From T4 we need three facts. The kernel of reduction $E(p)$ is the set of points $(x, y)$ of $E(\mathbb{Q})$ with $v_p(x) < 0$, together with $O$. By @thm:tors-reduction-injective, reduction is a homomorphism $E(\mathbb{Q}) \to \tilde{E}(\mathbb{F}_p)$ with kernel $E(p)$; it applies since $p$ does not divide $2(4a^3 + 27b^2)$. By @lem:tors-denominators, a point of $E(p)$ has $v_p(x) = -2j$ and $v_p(y) = -3j$ for some $j \ge 1$, so $t = x/y$ has $v_p(t) = j$. The point lies in the smaller group $E(p^2)$ exactly when $j \ge 2$, that is when $v_p(t) \ge 2$. By @thm:tors-filtration, $t(S_1 + S_2) \equiv t(S_1) + t(S_2) \pmod{p^5}$ for $S_1, S_2 \in E(p)$. Induction and $t(-S) = -t(S)$ give $t(jS) \equiv j\,t(S) \pmod{p^5}$ for every integer $j$.

::: theorem thm:eccp-anomalous (The logarithm on an anomalous curve)
Let $p > 3$, $\tilde{E}$, $\tilde{P}$, $\tilde{Q} = k\tilde{P}$ and the lifts $P, Q$ on $E$ be as above.

1. The points $pP$ and $pQ$ lie in $E(p)$, and $t(pQ) \equiv k\, t(pP) \pmod{p^2}$.
2. If $pP \notin E(p^2)$, then $t(pP)/p$ is prime to $p$, and $k \equiv \dfrac{t(pQ)/p}{t(pP)/p} \pmod p$.
3. Let $S = (p - 1)P$. Then $t(pP) \equiv (x_S - x_1)/(y_1 - y_S) \pmod{p^2}$. The point $S$ modulo $p^2$, and so $t(pP)$ modulo $p^2$, can be computed with $O(\log p)$ additions, multiplications and inversions modulo $p^2$. The same holds for $Q$.
:::

::: proof
Part 1. The point $P$ reduces to $\tilde{P}$, and $p\tilde{P} = O$, since the group $\tilde{E}(\mathbb{F}_p)$ has order $p$. So $pP$ reduces to $O$ and lies in $E(p)$. The same holds for $pQ$. The point $R = Q - kP$ reduces to $\tilde{Q} - k\tilde{P} = O$, so $R \in E(p)$ and $v_p(t(R)) \ge 1$. Then $t(pR) \equiv p\, t(R) \pmod{p^5}$ gives $v_p(t(pR)) \ge 2$. Now $pQ = k(pP) + pR$ is a sum in $E(p)$, so
$$ t(pQ) \equiv k\, t(pP) + t(pR) \equiv k\, t(pP) \pmod{p^2} . $$

Part 2. If $pP \in E(p) \setminus E(p^2)$, then $v_p(t(pP)) = 1$, so $t(pP)/p$ has valuation 0. Divide the congruence of part 1 by $p$; it becomes a congruence modulo $p$, and we divide it by the unit $t(pP)/p$.

Part 3. Compute $S$ by double and add (@alg:eccr-double-add) from $P$. Each step doubles a point $jP$ with $1 \le j < p$, or adds $P$ to $jP$ with $2 \le j \le p - 2$. The reductions $j\tilde{P}$ are not $O$, and $j\tilde{P} \ne \pm \tilde{P}$ in the second case. Also $\tilde{E}(\mathbb{F}_p)$ has odd order, so no point of it has $\tilde{y} = 0$. So every denominator $x_2 - x_1$ or $2y_1$ in the formulas of @prop:glaw-formulas is prime to $p$. Then the formulas, computed modulo $p^2$, give the residues modulo $p^2$ of the rational coordinates. By @prop:eccr-double-add-cost there are at most $2\log_2 p$ steps.

For the formula, let $pP = S + P = (x_3, y_3)$. If $pP = O$, then $x_S = x_1$, and both sides are 0. Otherwise $\tilde{S} = -\tilde{P}$, so $x_S \equiv x_1$ and $y_1 - y_S \equiv 2y_1 \not\equiv 0 \pmod p$. The chord through $S$ and $P$ has slope $\lambda$ with $\mu = 1/\lambda = (x_1 - x_S)/(y_1 - y_S)$ and $v_p(\mu) \ge 1$. By @eq:glaw-short-add, $x_3 = \lambda^2 - x_1 - x_S$ and $y_3 = \lambda(x_1 - x_3) - y_1$. Multiply both by $\mu^3$:
$$ \mu^3 x_3 = \mu \bigl( 1 - (x_1 + x_S)\mu^2 \bigr) , \qquad \mu^3 y_3 = -1 + (2x_1 + x_S)\mu^2 - y_1 \mu^3 . $$
The second factor is $\equiv -1 \pmod{p^2}$, and the first is $\equiv \mu \pmod{p^3}$. So $t(pP) = x_3/y_3 \equiv -\mu \pmod{p^3}$, which is the formula.
:::

@fig:eccp-lift shows the path of the proof. In part 3 the subtraction $x_S - x_1$ is the step that needs $p^2$: modulo $p$ it is 0, and only its next digit in base $p$ carries the information.

::: figure fig:eccp-lift {fig=c9-eccp-lift width=0.85}
The lift attack on $y^2 = x^3 + 5x + 33$ over $\mathbb{F}_{1019}$. The points $\tilde{P}$ and $\tilde{Q} = 700\tilde{P}$ lift to $P$ and $Q$ on a curve over $\mathbb{Q}$. Reduction maps the lifted curve onto the curve over $\mathbb{F}_{1019}$, with kernel $E(p)$. Multiplication by $p$ moves $P$ and $Q$ into $E(p)$, where $t/p$ is read modulo $p$. The point $p(Q - 700P)$ lies deeper, in $E(p^2)$, and this is why $t(pQ) \equiv 700\, t(pP)$.
:::

## The attack

::: algorithm alg:eccp-smart (The logarithm on an anomalous curve)
Input: a prime $p > 3$, a curve $\tilde{E} : y^2 = x^3 + ax + b$ over $\mathbb{F}_p$ with $p$ points, $\tilde{P} \ne O$ and $\tilde{Q} = k\tilde{P}$.

1. If $\tilde{Q} = O$, $\tilde{P}$ or $-\tilde{P}$, return $0$, $1$ or $p - 1$.
2. Choose random integers $x_1, y_1, x_2, y_2$ modulo $p^2$ that reduce to the coordinates of $\tilde{P}$ and $\tilde{Q}$.
3. Compute $A$ and $B$ modulo $p^2$ by @eq:eccp-lift.
4. On $y^2 = x^3 + Ax + B$ modulo $p^2$, compute $S = (p - 1)(x_1, y_1)$ and $T = (p - 1)(x_2, y_2)$.
5. Put $\psi_P = \frac{x_S - x_1}{p} \cdot \frac{1}{y_1 - y_S} \bmod p$ and $\psi_Q = \frac{x_T - x_2}{p} \cdot \frac{1}{y_2 - y_T} \bmod p$.
6. If $\psi_P = 0$, go back to step 2. Otherwise return $k = \psi_Q / \psi_P \bmod p$.
:::

By @thm:eccp-anomalous, the answer is correct whenever $\psi_P \ne 0$, and one pass costs $O(\log p)$ operations modulo $p^2$. The pass fails when $pP \in E(p^2)$. This is one condition modulo $p$ on the lift, and one expects it for about one lift in $p$. For the running curve and $\tilde{P} = (2, 207)$, a program tried $10^6$ random lifts: 969 of them failed, close to $10^6/1019 \approx 981$, and none gave a wrong $k$. So step 6 almost never repeats, and the expected cost is $O(\log p)$ operations modulo $p^2$. This is exponentially faster than the $\sqrt{p}$ steps of rho.

```go file=examples/C9/curves/smart.go region=smart
// Smart finds k with Q = kP on a curve E over F_p with exactly p points,
// for P != O. It lifts P and Q to a curve modulo p^2 through both lifts,
// multiplies them by p - 1 there, and reads t(pP)/p and t(pQ)/p modulo p.
// It returns the number of lifts that it tried, since a lift fails when
// t(pP) is divisible by p^2.
func Smart(E Curve, P, Q Point, rng *rand.Rand) (k int64, tries int) {
    p := E.M
    switch {
    case Q.Inf:
        return 0, 0
    case Q == P:
        return 1, 0
    case Q == E.Neg(P):
        return p - 1, 0
    }
    m := p * p
    for {
        tries++
        x1, y1 := P.X+p*rng.Int63n(p), P.Y+p*rng.Int63n(p)
        x2, y2 := Q.X+p*rng.Int63n(p), Q.Y+p*rng.Int63n(p)
        // The curve y^2 = x^3 + Ax + B modulo p^2 through both lifts.
        c1 := Mod(y1*y1-x1*x1%m*x1, m)
        c2 := Mod(y2*y2-x2*x2%m*x2, m)
        A := Mod(c1-c2, m) * Inv(x1-x2, m) % m
        L := Curve{A: A, B: Mod(c1-A*x1, m), M: m}
        psiP, ok1 := psi(L, Point{X: x1, Y: y1}, p)
        psiQ, ok2 := psi(L, Point{X: x2, Y: y2}, p)
        if !ok1 || !ok2 || psiP == 0 {
            continue // this lift fails: take another one
        }
        return psiQ * Inv(psiP, p) % p, tries
    }
}

// psi is t(pR)/p modulo p for a lift R, where pR = (p-1)R + R and
// t(pR) = (x(S) - x(R)) / (y(R) - y(S)) modulo p^2 with S = (p-1)R.
func psi(L Curve, R Point, p int64) (int64, bool) {
    S, ok := L.Mul(p-1, R)
    if !ok || S.Inf {
        return 0, false
    }
    num := Mod(S.X-R.X, L.M) // divisible by p
    return (num / p) * Inv(R.Y-S.Y, p) % p, true
}
```

::: example ex:eccp-anomalous (One logarithm on the anomalous curve)
On $y^2 = x^3 + 5x + 33$ over $\mathbb{F}_{1019}$ take $\tilde{P} = (2, 207)$ and $\tilde{Q} = (505, 839)$. Lift both with the same integers. Then @eq:eccp-lift gives, modulo $1019^2 = 1038361$,
$$ A \equiv 63183 , \qquad B \equiv 954836 , $$
and indeed $63183 \equiv 5$ and $954836 \equiv 33 \pmod{1019}$. On this curve modulo $p^2$ the program finds $S = 1018\tilde{P} \equiv (920159, 962748)$ and $T = 1018\tilde{Q} \equiv (349003, 283462)$. Now $x_S - x_1 = 920157 = 903 \cdot 1019$ and $y_1 - y_S \equiv 414 \pmod{1019}$, so $\psi_P = 903/414 = 364$ in $\mathbb{F}_{1019}$. In the same way $x_T - x_2 = 348498 = 342 \cdot 1019$ and $y_2 - y_T \equiv 659$, so $\psi_Q = 342/659 = 50$. The answer is
$$ k = 50/364 = 700 \quad \text{in } \mathbb{F}_{1019} , $$
and indeed $364 \cdot 700 = 254800 = 250 \cdot 1019 + 50$. A search over all multiples confirms that $700\tilde{P} = \tilde{Q}$.
:::

Semaev [@semaev1998] and Smart [@smart1999] found the attack independently. We follow the form of Smart, with the lift. The lesson for the choice of curves is a rule in the standards: a curve over $\mathbb{F}_q$ must not have exactly $q$ points. SP 800-186 states it among its criteria, "so as to avoid attacks using additive transfers" [@sp800186, Appendix C.1]. The word transfer fits: $\psi$ is a homomorphism from the group of points onto the additive group of $\mathbb{F}_p$, where logarithms are divisions. @sec:eccp-mov meets a second transfer, into a multiplicative group.

::: check chk:eccp-anomalous
1. Which values of $t$ in $p + 1 - t$ give an anomalous curve, and why is there at most one?
2. In part 3 of @thm:eccp-anomalous, why can the computation of $(p - 1)P$ modulo $p^2$ not meet a denominator divisible by $p$, while the step to $pP$ does?
3. A lift with $pP \in E(p^2)$ fails. What does the algorithm compute for $\psi_P$ and $\psi_Q$ then?
:::
