---
title: Division with remainder
---

In one variable each germ $g$ is $q(z) \, z^k + r(z)$ with a polynomial $r$ of degree less than $k$. The remainder is the beginning of the Taylor series. In $n$ variables we divide by a Weierstrass polynomial $W$ of degree $k$, and the remainder is a polynomial in $z_n$ with coefficients that depend on $z'$.

For $W = w^2 - z$ this is the division that we know from school. For example
$$ w^3 = w \, (w^2 - z) + zw , $$ {#eq:wprp-cube}
so the quotient is $w$ and the remainder is $zw$. But the theorem divides each holomorphic function and not only polynomials. The proof gives a formula with an integral, and the formula gives a bound.

::: theorem thm:wprp-division (Weierstrass division for germs) {lean="none: Mathlib has the formal version as PowerSeries.exists_isWeierstrassDivision"}
Let $f \in \mathcal{O}_n$ be regular of order $k$ in $z_n$, for example a Weierstrass polynomial of degree $k$. Let $P = P' \times D$ be a polydisc that is good for $f$.

1. Let $U' \subseteq P'$ be open and not empty. Each $g \in \mathcal{O}(U' \times D)$ is
$$ g = qf + r , \qquad r(z) = \sum_{j = 0}^{k - 1} r_j(z') \, z_n^j , $$ {#eq:wprp-division}
with exactly one $q \in \mathcal{O}(U' \times D)$ and exactly one system of functions $r_j \in \mathcal{O}(U')$.
2. There is a number $C$ that depends only on $f$ and $P$, and not on $U'$ or $g$, with
$$ \sup_{U' \times D} |q| + \sup_{U' \times D} |r| + \sum_{j = 0}^{k - 1} \sup_{U'} |r_j| \le C \sup_{U' \times D} |g| . $$ {#eq:wprp-division-bound}
3. For each germ $g \in \mathcal{O}_n$ there are exactly one $q \in \mathcal{O}_n$ and exactly one polynomial $r \in \mathcal{O}_{n - 1}[z_n]$ of degree less than $k$ with $g = qf + r$.
:::

We call this **Weierstrass division for germs**. The case $U' = P'$ is the division on a polydisc with center $0$. The case of a small polydisc $U'$ with a center $c' \in P'$ is the division near other points. It still needs the whole disc $D$ in the last variable, because the $k$ zeros of $f(c', \cdot)$ can lie anywhere in $D$. By @lem:wprp-good good polydiscs form a basis of the neighborhoods of $0$. The radii in $z'$ have to be small compared with $\rho$: for $f = w^2 - z$ the polydisc $\{|z| < \delta, |w| < \rho\}$ is good exactly if $\delta < \rho^2$.

::: proof
We first divide by the Weierstrass polynomial $W$ of $f$. By @thm:wprp-preparation the polydisc $P$ is good for $W$.

*A smaller circle.* The function $W$ has no zeros on the compact set $\bar P' \times \partial D$. By compactness there are $\rho_1 < \rho$ and $\delta > 0$ with $|W| \ge \delta$ for $z' \in \bar P'$ and $\rho_1 \le |z_n| \le \rho$. So all zeros of $W(z', \cdot)$ have modulus less than $\rho_1$.

*Existence.* Let $z' \in U'$ and $|z_n| < \rho$. Choose $\sigma$ with $\rho_1 < \sigma < \rho$ and $|z_n| < \sigma$, and put
$$ q(z) = \frac{1}{2\pi i} \oint_{|\zeta| = \sigma} \frac{g(z', \zeta)}{W(z', \zeta)} \, \frac{d\zeta}{\zeta - z_n} . $$ {#eq:wprp-quotient}
The integral does not depend on $\sigma$, because the integrand is holomorphic between two such circles. As in the last proof, $q$ is holomorphic on $U' \times D$. By @thm:cif-integral-formula for $g(z', \cdot)$
$$ g(z) - q(z) W(z) = \frac{1}{2\pi i} \oint_{|\zeta| = \sigma} \frac{g(z', \zeta)}{W(z', \zeta)} \, \frac{W(z', \zeta) - W(z', z_n)}{\zeta - z_n} \, d\zeta . $$ {#eq:wprp-remainder}
The last fraction is a polynomial in $z_n$ of degree less than $k$. With $a_0 = 1$ it is $\sum_{j < k} b_j(z', \zeta) \, z_n^j$, where
$$ b_j(z', \zeta) = \sum_{i = j + 1}^{k} a_{k - i}(z') \, \zeta^{i - 1 - j} , $$ {#eq:wprp-kernel}
since $(\zeta^i - z_n^i)/(\zeta - z_n) = \sum_{j < i} \zeta^{i - 1 - j} z_n^j$. So $r = g - qW$ has the form in @eq:wprp-division with
$$ r_j(z') = \frac{1}{2\pi i} \oint_{|\zeta| = \sigma} \frac{g(z', \zeta)}{W(z', \zeta)} \, b_j(z', \zeta) \, d\zeta , $$ {#eq:wprp-coefficient-integral}
and $r_j$ is holomorphic on $U'$.

*Uniqueness.* The difference of two solutions gives $qW + r = 0$ on $U' \times D$ with $r$ of degree less than $k$. Fix $z' \in U'$. The polynomial $W(z', \cdot)$ has $k$ zeros in $D$, counted with their orders. The polynomial $r(z', \cdot) = -q(z', \cdot)W(z', \cdot)$ has at least these zeros. Its degree is less than $k$, so it is $0$. Then $q(z', \cdot)$ is $0$ outside of the zeros of $W(z', \cdot)$, and by continuity everywhere.

*The bound.* Let $M = \sup |g|$, and let $B$ be a bound of all $|b_j|$ on $\bar P' \times \bar D$. By @eq:wprp-coefficient-integral $|r_j| \le \rho BM/\delta$, so $|r| \le C_1M$ with a number $C_1$ that depends on $W$ and $P$. For $\rho_1 \le |z_n| < \rho$ we have
$$ |q| = \frac{|g - r|}{|W|} \le \frac{(1 + C_1)M}{\delta} . $$
For $|z_n| < \rho_1$ the same bound holds by @thm:hsev-maximum in the variable $z_n$ on a disc $|z_n| < \sigma$. This proves parts 1 and 2 for $W$.

*Division by $f$.* Let $f = uW$ with $u$ holomorphic and without zeros near $\bar P$. If $g = qW + r$, then $g = (q/u)f + r$, and each division by $f$ comes from one by $W$ in this way. The function $1/u$ is bounded on $P$, so the bound holds with another number $C$.

*Germs.* A germ $g$ is holomorphic on some good polydisc, and part 1 gives $q$ and $r$. Two divisions of the germ $g$ are both defined on one good polydisc, and there they agree by part 1.
:::

The number $C$ is explicit. For $W = w^2 - z$ on $\{|z| < \frac14\} \times \{|w| < 1\}$ we have $|W| \ge \frac34$ on the circle $|w| = 1$. The functions of @eq:wprp-kernel are $b_0 = \zeta$ and $b_1 = 1$. So $|r_0|$ and $|r_1|$ are at most $\frac43 \sup|g|$.

The theorem can fail when the function has too few zeros in the disc. Let $k \ge 1$, and take a small polydisc around a point $(c', c_n)$ with $f(c', c_n) \ne 0$. There $1/f$ is holomorphic. So $1 = \frac{1}{f} \cdot f + 0$ and $1 = 0 \cdot f + 1$ are two divisions of the same function, both with a remainder of degree less than $k$. The number of zeros in the disc has to be the number $k$ that bounds the degree of the remainder.

::: corollary cor:wprp-polynomial-quotient (Quotients of polynomials) {lean="none: rests on thm:wprp-division"}
Let $W$ be a Weierstrass polynomial in $z_n$ and $g \in \mathcal{O}_{n - 1}[z_n]$. If $W$ divides $g$ in $\mathcal{O}_n$, then the quotient is a polynomial in $\mathcal{O}_{n - 1}[z_n]$.
:::

::: proof
The Euclidean division $g = q_1W + r_1$ in $\mathcal{O}_{n - 1}[z_n]$ is also a division in $\mathcal{O}_n$. Let $g = qW$ in $\mathcal{O}_n$. The two divisions agree, so $q = q_1$ and $r_1 = 0$.
:::

## Formal series

In a computation we compare coefficients and forget convergence. Let $\hat{\mathcal{O}}_n = \mathbb{C}[[z_1, \dots, z_n]]$ be the ring of formal power series. The next result says that no wrong solutions can come from this.

::: proposition prop:wprp-formal (A formal quotient converges) {lean="none: rests on thm:wprp-division"}
Let $f, g \in \mathcal{O}_n$ with $f \ne 0$, and let $h \in \hat{\mathcal{O}}_n$ with $g = fh$. Then $h \in \mathcal{O}_n$. So if $f$ divides $g$ as a formal series, then $f$ divides $g$ in $\mathcal{O}_n$.
:::

::: proof
A linear change of coordinates maps formal series to formal series, and it keeps convergence. So by @lem:wprp-regular and @thm:wprp-preparation we may take $f = W$, a Weierstrass polynomial of degree $k$ in $z_n$. Divide in $\mathcal{O}_n$: $g = qW + r$. With $H = h - q$ we get $WH = r$, and $r$ has degree less than $k$ in $z_n$. We show $H = 0$.

Write $H = \sum_{j \ge 0} H_j(z') \, z_n^j$ with $H_j \in \hat{\mathcal{O}}_{n - 1}$. The coefficient of $z_n^{k + j}$ in $WH$ is
$$ H_j + a_1 H_{j + 1} + \dots + a_k H_{j + k} = 0 , \qquad j \ge 0 . $$ {#eq:wprp-formal}
Suppose that $H \ne 0$, and let $m$ be the least order of the series $H_j$. All $a_i$ have order at least 1. So by @eq:wprp-formal each $H_j$ has order at least $m + 1$, a contradiction. Hence $H = 0$ and $h = q$ converges.
:::

The same proof shows that a division $g = qW + r$ of formal series is unique, and @exr:wprp-lean-division proves this in Lean for one variable over a ring of coefficients. The next listing divides truncated series with exact fractions. It goes up in the power of $z$, and in each step it divides by $f(0, w) = w^k \cdot (\text{unit})$.

```go file=examples/N15/weierstrass/weierstrass.go region=divide
// Divide writes g = q*f + r for a germ f that is regular of order k in w.
// The remainder r has degree less than k in w. The row q[0] has k terms
// fewer in w than g[0], and each further row loses k more terms.
func Divide(g, f Series, k int) (q, r Series) {
    unit := invert(f[0][k:])
    for i := range g {
        rest := row(len(g[i]) - i*k)
        for j := range rest {
            rest[j].Set(g[i][j])
        }
        for l := 0; l < i; l++ {
            subProduct(rest, q[l], f[i-l])
        }
        // Now rest = q[i]*f[0] + r[i], and f[0] = w^k times a unit.
        r = append(r, rest[:k])
        q = append(q, multiply(rest[k:], unit))
    }
    return q, r
}
```

By the proposition the numbers that it finds are the Taylor coefficients of the convergent solution. The preparation of $f$ is a division too. Let $w^k = qf + r$. For $z = 0$ the right side has the term $q(0, w)f(0, w)$ with only powers $w^i$, $i \ge k$, so $r(0, w) = 0$ and $q(0, 0) \ne 0$. Then $w^k - r$ is a Weierstrass polynomial, and it is the unit $q$ times $f$. For $f = e^w - 1 - w + z$ the program returns the coefficients of @eq:wprp-coefficients.

::: check chk:wprp-division
1. Divide $w^2$ by $w - z$ with remainder. What is the remainder of $g(z, w)$ after division by $w - z$?
2. Let $W = w^2 - z$ and $\rho = 1$. Which $q$ and $r$ belong to $g = z$?
:::
