---
title: Reduction modulo p
---

The Nagell-Lutz test bounds the torsion from above by a finite list. Counting points over finite fields bounds it in a second way, and the two bounds often meet.

## Reduced curves and reduced points

::: definition def:tors-reduction (Reduction modulo p)
Let $E$ be given by a Weierstrass equation $[a_1, a_2, a_3, a_4, a_6]$ with $a_i \in \mathbb{Z}$, and let $p$ be a prime. The curve $\tilde{E}$ over $\mathbb{F}_p$ given by the equation $[\tilde{a}_1, \tilde{a}_2, \tilde{a}_3, \tilde{a}_4, \tilde{a}_6]$ of the residues is the **reduced curve**, the reduction of $E$ modulo $p$. For $P \in E(\mathbb{Q})$ write $P = [X : Y : Z]$ with integers $X$, $Y$, $Z$ of gcd 1. The reduction of $P$ is $\tilde{P} = [\tilde{X} : \tilde{Y} : \tilde{Z}]$.
:::

The triple $(X, Y, Z)$ is unique up to sign, and its residues are not all 0, so $\tilde{P}$ is a point of the projective plane over $\mathbb{F}_p$. The projective equation of $E$ has integer coefficients and holds for $(X, Y, Z)$, so it holds mod $p$, and $\tilde{P}$ lies on $\tilde{E}$. The reduced curve has discriminant $\tilde{\Delta}$, the residue of $\Delta$, since $\Delta$ is a polynomial in the $a_i$ with integer coefficients (@def:glaw-discriminant).

For the short form $y^2 = x^3 + ax + b$, write an affine point as $P = (m/e^2, n/e^3)$ in lowest terms, as in @lem:tors-denominators. Then
$$ P = [me : n : e^3] , $$
and the gcd of $me$, $n$ and $e^3$ is 1, since $n$ is prime to $e$. If $p \nmid e$, then $\tilde{P}$ is the affine point $(m/e^2, n/e^3)$ read mod $p$. If $p \mid e$, then $\tilde{P} = [0 : \tilde{n} : 0] = \tilde{O}$. So
$$ \tilde{P} = \tilde{O} \iff P \in E(p) . $$ {#eq:tors-kernel}

::: definition def:tors-good-reduction (Good and bad reduction)
A Weierstrass equation with integer coefficients has good reduction at $p$ when $p \nmid \Delta$, that is, when $\tilde{E}$ is an elliptic curve over $\mathbb{F}_p$ (@thm:glaw-nonsingular-delta). An elliptic curve $E$ over $\mathbb{Q}$ has **good reduction** at $p$ when some equation for $E$ with integer coefficients has $p \nmid \Delta$. Otherwise $E$ has **bad reduction** at $p$.
:::

A short form $y^2 = x^3 + ax + b$ has $\Delta = -16(4a^3 + 27b^2)$. So it has good reduction at $p$ exactly when $p$ is odd and $p \nmid 4a^3 + 27b^2$. It never has good reduction at 2, though the curve it defines may.

## Minimal equations

One curve has many equations, and the bad primes of an equation need not be those of the curve. The equation $y^2 = x^3 + 64$ has $\Delta = -1769472 = -2^{16} \cdot 3^3$. The change $x = 4x'$, $y = 8y'$, which is $[2, 0, 0, 0]$ in @eq:glaw-change, turns it into $y'^2 = x'^3 + 1$, with $\Delta' = -432 = -2^4 \cdot 3^3$. The factor is $2^{12}$, as @prop:glaw-delta-scale predicts.

An equation for $E$ with $v_p(a_i) \geq 0$ for all $i$ is a **minimal Weierstrass equation** at $p$ when $v_p(\Delta)$ is least among all such equations for $E$. If $v_p(\Delta) < 12$, the equation is minimal at $p$. Indeed, a change $[u, r, s, t]$ gives $\Delta' = u^{-12}\Delta$, so lowering $v_p(\Delta)$ needs $v_p(u) \geq 1$, and then $v_p(\Delta') \leq v_p(\Delta) - 12 < 0$. Such an equation cannot have $p$-integral coefficients. Every elliptic curve over $\mathbb{Q}$ has one equation with integer coefficients that is minimal at every $p$ at once [@silverman2009, Section VIII.8]. The curve has good reduction at $p$ exactly when this equation has $p \nmid \Delta$.

The curve 37a, $y^2 + y = x^3 - x$ of @ex:glaw-37a-multiples, has $\Delta = 37$. So its only bad prime is 37. Its short form $Y^2 = X^3 - 16X + 16$, with $X = 4x$ and $Y = 8y + 4$, has $\Delta = 2^{12} \cdot 37$. That equation is bad at 2, while the curve is good there. The test `TestReduction` checks the counts 7, 8, 9 of the short form at $p = 3, 5, 7$.

## Torsion injects

::: theorem thm:tors-reduction-injective (Reduction is injective on torsion)
Let $E : y^2 = x^3 + ax + b$ with $a, b \in \mathbb{Z}$, and let $p$ be a prime with $p \nmid 2(4a^3 + 27b^2)$. Then $\tilde{E}$ is an elliptic curve over $\mathbb{F}_p$, and $P \mapsto \tilde{P}$ is a homomorphism $E(\mathbb{Q}) \to \tilde{E}(\mathbb{F}_p)$ with kernel $E(p)$. It is injective on $E(\mathbb{Q})_{\mathrm{tors}}$. So the order of $E(\mathbb{Q})_{\mathrm{tors}}$ divides $\#\tilde{E}(\mathbb{F}_p)$.
:::

::: proof
The prime $p$ is odd and does not divide $\Delta = -16(4a^3 + 27b^2)$. So $\tilde{E}$ is nonsingular by @prop:cubc-weierstrass-smooth, which needs $2 \neq 0$ in $\mathbb{F}_p$.

Negatives and the zero. The point $O = [0 : 1 : 0]$ reduces to $\tilde{O}$. If $P = [X : Y : Z]$, then $-P = [X : -Y : Z]$, so $\widetilde{-P} = -\tilde{P}$.

Lines. Let $P_1$, $P_2$, $P_3 \in E(\mathbb{Q})$ lie on a line $L$, counted with multiplicity. We show that $\tilde{P}_1$, $\tilde{P}_2$, $\tilde{P}_3$ lie on a line of the plane over $\mathbb{F}_p$, counted with multiplicity. Write $L$ as $\alpha X + \beta Y + \gamma Z = 0$ with integers $\alpha$, $\beta$, $\gamma$ of gcd 1. The integer vectors on $L$ form the kernel $\Lambda$ of the map $\mathbb{Z}^3 \to \mathbb{Z}$, $w \mapsto \alpha w_1 + \beta w_2 + \gamma w_3$. This map is onto, so $\Lambda$ has a basis $u$, $v$. If $c u + d v \equiv 0 \pmod p$, then $(cu + dv)/p$ lies in $\Lambda$, so $p$ divides $c$ and $d$. Hence $\tilde{u}$ and $\tilde{v}$ are independent over $\mathbb{F}_p$, and they span a line $\tilde{L}$.

Let $F = Y^2Z - X^3 - aXZ^2 - bZ^3$ and $G(s, t) = F(su + tv)$, a cubic form with integer coefficients. The primitive vector of $P_i$ is $s_iu + t_iv$ with integers $s_i$, $t_i$ of gcd 1. By @def:cubc-multiplicity and @lem:cubc-no-line,
$$ G(s, t) = c \prod_{i=1}^{3} (t_is - s_it) $$
with $c \in \mathbb{Q}$ not 0. Each factor is primitive, so their product is primitive by Gauss's lemma (@thm:pring-gauss-lemma, applied to $G(s, 1)$, which has the same coefficients). Since $G$ has integer coefficients, $c$ is an integer. Reduce mod $p$: $\tilde{G} = \tilde{c} \prod (\tilde{t}_is - \tilde{s}_it)$, and $\tilde{G}(s, t) = \tilde{F}(s\tilde{u} + t\tilde{v})$. If $\tilde{c} = 0$, then $\tilde{F}$ vanishes on $\tilde{L}$, and $\tilde{E}$ contains a line, against @lem:cubc-no-line. So $\tilde{c} \neq 0$, and $\tilde{L}$ meets $\tilde{E}$ at the points $[\tilde{s}_i\tilde{u} + \tilde{t}_i\tilde{v}] = \tilde{P}_i$, with the multiplicities of the factors.

The homomorphism. By @exr:glaw-collinear-sum, $P_1 + P_2 = -P_3$ for collinear points, and then $\tilde{P}_1 + \tilde{P}_2 + \tilde{P}_3 = \tilde{O}$. So $\widetilde{P_1 + P_2} = -\tilde{P}_3 = \tilde{P}_1 + \tilde{P}_2$. Every pair $P_1$, $P_2$ has a third point $P_3$ of this kind, so reduction is a homomorphism. Its kernel is $E(p)$ by @eq:tors-kernel.

Torsion. If $P$ has finite order and $\tilde{P} = \tilde{O}$, then $P \in E(p)$, so $P = O$ by part 3 of @thm:tors-filtration. So the kernel meets $E(\mathbb{Q})_{\mathrm{tors}}$ only in $O$. The image of $E(\mathbb{Q})_{\mathrm{tors}}$ is a subgroup of $\tilde{E}(\mathbb{F}_p)$ of the same order, which divides $\#\tilde{E}(\mathbb{F}_p)$ by Lagrange's theorem.
:::

The theorem is stated for short forms, so it misses $p = 2$ for every curve, and $p = 3$ whenever $3 \mid a$. For an equation $[a_1, \dots, a_6]$ with integer coefficients and good reduction at $p$, reduction is again a homomorphism [@silverman2009, Proposition VII.2.1]. It is injective on the torsion points of order prime to $p$ [@silverman2009, Proposition VII.3.1]. We do not prove these.

## Two worked examples

::: example ex:tors-x3-plus-1-reduction (The torsion of y^2 = x^3 + 1 by counting)
Here $4a^3 + 27b^2 = 27$, so $p = 5$ and $p = 7$ are allowed. Over $\mathbb{F}_5$ the squares are 0, 1, 4. The values $x^3 + 1$ for $x = 0, \dots, 4$ are 1, 2, 4, 3, 0, so $x = 0$ and $x = 2$ give two points each and $x = 4$ gives one. With $\tilde{O}$ that makes 6 points. Over $\mathbb{F}_7$ the same count gives 12. So the torsion has order dividing $\gcd(6, 12) = 6$. The six points of @prop:glaw-e1-z6 have finite order, so $E(\mathbb{Q})_{\mathrm{tors}} \cong \mathbb{Z}/6\mathbb{Z}$, and reduction mod 5 is a bijection onto $\tilde{E}(\mathbb{F}_5)$ (@fig:tors-reduction).
:::

::: figure fig:tors-reduction {fig=t4-tors-reduction width=0.9}
The points of $y^2 = x^3 + 1$ over $\mathbb{F}_5$ (left, 6 points with $\tilde{O}$) and $\mathbb{F}_7$ (right, 12 points). The five affine torsion points of $E(\mathbb{Q})$ reduce to the filled dots. Mod 5 they fill the whole group. Mod 7 they form a subgroup of index 2.
:::

Reduction proved, without the candidate search of Nagell-Lutz, that there are at most six torsion points. This is the usual way to settle the torsion: two or three good primes give an upper bound, and a search for points of small height gives a lower bound.

::: example ex:tors-x3-plus-17 (The torsion of y^2 = x^3 + 17)
Here $4a^3 + 27b^2 = 7803 = 3^3 \cdot 17^2$, so $p = 5$ and $p = 7$ are allowed. Counting gives $\#\tilde{E}(\mathbb{F}_5) = 6$ and $\#\tilde{E}(\mathbb{F}_7) = 13$. Since $\gcd(6, 13) = 1$, the torsion is trivial. Every rational point other than $O$, such as $(-2, 3)$ or $(2, 5)$, has infinite order.
:::

::: algorithm alg:tors-reduce (A bound on the torsion by reduction)
Input: integers $a$, $b$ with $D = 4a^3 + 27b^2 \neq 0$, and a bound $N$.

1. Set $g = 0$.
2. For each odd prime $p \leq N$ with $p \nmid D$, count $n_p = \#\tilde{E}(\mathbb{F}_p)$: one point $\tilde{O}$, plus, for each $x \in \mathbb{F}_p$, the number of $y$ with $y^2 = x^3 + ax + b$.
3. Replace $g$ by $\gcd(g, n_p)$.
4. Return $g$, a multiple of the order of $E(\mathbb{Q})_{\mathrm{tors}}$.
:::

The count in step 2 takes $p$ steps per prime, if the squares mod $p$ are tabulated once. The Go function below uses `Count` from the same package.

```go file=examples/T4/torsion/reduce.go region=reduce
// ReductionBound returns the primes p <= maxP of good reduction for
// y^2 = x^3 + ax + b, that is p odd and p not dividing 4a^3 + 27b^2, the
// counts #E(F_p) at these primes, and their gcd. The torsion subgroup of
// E(Q) injects into each E(F_p), so its order divides the gcd.
func ReductionBound(a, b, maxP int64) (primes []int64, counts []int, g int) {
    D := Disc(a, b)
    for p := int64(3); p <= maxP; p += 2 {
        if !big.NewInt(p).ProbablyPrime(0) {
            continue
        }
        if new(big.Int).Rem(D, big.NewInt(p)).Sign() == 0 {
            continue // bad reduction at p
        }
        n := Count(a, b, p)
        primes, counts = append(primes, p), append(counts, n)
        g = gcd(g, n)
    }
    return primes, counts, g
}
```

The bound need not be sharp. For $y^2 = x^3 - 4x$ the torsion is $\{O, (0, 0), (2, 0), (-2, 0)\}$, of order 4, and the gcd is 4. For $y^2 = x^3 + 4x$ the torsion is cyclic of order 4 and the gcd is 4 again. The gcd sees the order but not the structure.

::: check chk:tors-reduction
1. For which primes does $y^2 = x^3 + 8$ have good reduction as written?
2. Is $y^2 = x^3 + 64$ minimal at 2? At 3?
3. What does @thm:tors-reduction-injective say about $y^2 = x^3 + 4$, given $\#\tilde{E}(\mathbb{F}_5) = 6$ and $\#\tilde{E}(\mathbb{F}_7) = 3$?
:::
