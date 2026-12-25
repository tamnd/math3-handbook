---
title: Class numbers of quadratic fields
---

For a quadratic field the formula becomes a computation with whole numbers. Here $K$ is a quadratic field with discriminant $d$ and character $\chi_d$, and $w$, $h$ are $w_K$, $h_K$. For $d > 0$ let $\varepsilon > 1$ be the fundamental unit.

::: proposition prop:dzet-quadratic-factorization (Two factors) {lean="none: the proof uses the Euler product of the Dedekind zeta function, which Mathlib does not have"}
We have $\zeta_K(s) = \zeta(s)L(s, \chi_d)$ for $\operatorname{Re} s > 1$. Therefore
$$ L(1, \chi_d) = \frac{2\pi h}{w\sqrt{\lvert d\rvert}} \quad (d < 0), \qquad L(1, \chi_d) = \frac{2h\log\varepsilon}{\sqrt d} \quad (d > 0) . $$ {#eq:dzet-l-one}
:::

@exr:dzet-quadratic asks for the proof of the first statement. The second one follows from it: the residue of $\zeta$ at $1$ is $1$, and the residue of $\zeta_K$ is in @ex:dzet-residues. So @eq:dzet-imaginary is true for each imaginary quadratic field. @fig:dzet-l-values shows three of these series. They converge slowly. We now replace them by finite sums.

::: figure fig:dzet-l-values {fig=t2-dzet-l-values width=0.9}
The partial sums of $\sum\chi_d(m)/m$ for $d = -4$, $-23$ and $5$, and the values $\pi/4$, $3\pi/\sqrt{23}$ and $2\log\varepsilon/\sqrt5$ (dashed).
:::

## The Gauss sum with its sign

We extend $\chi_d$ to all integers with the period $\lvert d\rvert$. By @thm:qfld-character we have $\chi_d(-a) = \chi_d(a)$ for $d > 0$ and $\chi_d(-a) = -\chi_d(a)$ for $d < 0$. We write $e(x) = e^{2\pi ix}$. In this section $\sqrt d$ is the positive root for $d > 0$, and $\sqrt d = i\sqrt{\lvert d\rvert}$ for $d < 0$.

::: theorem thm:dzet-gauss-sum (The Gauss sum of a quadratic field) {lean="none: the value of the Gauss sum of a fundamental discriminant needs the sign of the quadratic Gauss sum, which Mathlib does not have"}
Let $d$ be a fundamental discriminant. For all integers $k$
$$ G_d(k) = \sum_{a=1}^{\lvert d\rvert}\chi_d(a)\,e\!\left(\frac{ak}{\lvert d\rvert}\right) = \chi_d(k)\sqrt d . $$
:::

T1 finds the square of this sum for an odd prime $\lvert d\rvert$ (@thm:rcp-gauss-sum-square). The square does not know the sign. For us the sign decides whether the class number comes out positive. Our proof compares two elements of $\mathbb{Z}[\zeta_p]$ close to the prime over $p$.

::: proof
*From $k = 1$ to coprime $k$.* If $\gcd(k, d) = 1$, then $ak$ runs through all classes with $a$. So $G_d(k) = \chi_d(k)G_d(1)$.

*Products.* Let $d = d_1d_2$ with coprime fundamental discriminants. Each class modulo $\lvert d\rvert$ is $a_1\lvert d_2\rvert + a_2\lvert d_1\rvert$ for one pair of classes $a_1$ modulo $\lvert d_1\rvert$ and $a_2$ modulo $\lvert d_2\rvert$. Since $\chi_d = \chi_{d_1}\chi_{d_2}$, we get
$$ G_d(k) = \eta\,G_{d_1}(k)G_{d_2}(k), \qquad \eta = \chi_{d_1}(\lvert d_2\rvert)\,\chi_{d_2}(\lvert d_1\rvert) . $$ {#eq:dzet-gauss-product}
We claim that $\eta = -1$ if $d_1$ and $d_2$ are both negative, and $\eta = 1$ otherwise. Both sides of the claim are multiplicative in $d_1$ and in $d_2$. So it is enough to check prime discriminants (@lem:qfld-prime-discriminants). For odd primes $p \neq q$ the number $\eta = \left(\frac qp\right)\left(\frac pq\right)$ is $-1$ exactly when $p \equiv q \equiv 3 \pmod 4$, by quadratic reciprocity. For $p^*$ and $-4$, $8$, $-8$ it is $\left(\frac{-1}{p}\right)$, $\left(\frac2p\right)\left(\frac2p\right) = 1$ and $\left(\frac2p\right)\left(\frac{-2}{p}\right) = \left(\frac{-1}{p}\right)$. In each case the claim holds. If $d_1$ and $d_2$ are both negative, then $\sqrt{d_1}\sqrt{d_2} = i^2\sqrt{d_1d_2} = -\sqrt d$. So always $\eta\sqrt{d_1}\sqrt{d_2} = \sqrt d$, and the theorem for $d_1$ and $d_2$ gives the theorem for $d$. It remains to prove it for prime discriminants.

*The prime $2$.* For $d = -4$ we have $G_d(1) = i - (-i) = 2i$. For $d = 8$ the values of $\chi_d$ at $1, 3, 5, 7$ are $1, -1, -1, 1$, and $G_d(1) = 4\cos\frac{\pi}{4} = 2\sqrt2$. For $d = -8$ they are $1, 1, -1, -1$, and $G_d(1) = 4i\sin\frac{\pi}{4} = 2\sqrt2\,i$. Let $k$ be even. The number $\lvert d\rvert/2$ is $2$ or $4$, and $\chi_d(a + \lvert d\rvert/2) = -\chi_d(a)$ for odd $a$, while $e(ak/\lvert d\rvert)$ does not change. So $G_d(k) = 0$.

*An odd prime $p$.* Let $d = p^*$, $\zeta = e(1/p)$, $q = (p-1)/2$ and $g = G_d(1) = \sum_{a=1}^{p-1}\left(\frac ap\right)\zeta^a$. For $p \mid k$ the sum $G_d(k)$ is $\sum\left(\frac ap\right) = 0$. For $k = 1$ we compare $g$ with the product
$$ P = \prod_{j=1}^{q}(\zeta^{2j-1} - \zeta^{-(2j-1)}) . $$

*The value of $P$.* The factors are $\zeta^c - \zeta^{-c} = 2i\sin(2\pi c/p)$ for the odd $c$ from $1$ to $p - 2$. The absolute value of a factor is $\lvert 1 - \zeta^{2c}\rvert = \lvert 1 - \zeta^{-2c}\rvert$, and the numbers $\pm2c$ run through all classes other than $0$. So $\lvert P\rvert^2 = \prod_{a=1}^{p-1}\lvert 1 - \zeta^a\rvert = p$. The sine is negative for the odd $c$ between $p/2$ and $p$. For $p = 4u + 1$ and for $p = 4u + 3$ there are $u$ such $c \leq p - 2$. So $P/\lvert P\rvert$ is $i^{2u}(-1)^u = 1$ in the first case and $i^{2u+1}(-1)^u = i$ in the second. Hence $P = \sqrt{p^*}$.

*The sign.* By @thm:rcp-gauss-sum-square $g^2 = p^* = P^2$, so $g = P$ or $g = -P$. Let $\lambda = 1 - \zeta$. For $p \nmid a$ each of $1 - \zeta^a$ and $\lambda$ divides the other in $\mathbb{Z}[\zeta]$, and $\prod_{a=1}^{p-1}(1 - \zeta^a) = p$. So $(p) = (\lambda)^{2q}$ (@lem:cyfd-lambda). We compute modulo $\lambda^{q+1}$, which divides $p$. Euler's criterion gives $\left(\frac ap\right) \equiv a^q \pmod p$, and $\zeta^a = (1 - \lambda)^a = \sum_j\binom aj(-\lambda)^j$. So
$$ q!\,g \equiv \sum_{j=0}^{q}(-\lambda)^j\sum_{a=1}^{p-1}q!\binom aja^q \pmod{\lambda^{q+1}} . $$
Here $q!\binom aj$ is a polynomial in $a$ with integer coefficients of degree $j$. Modulo $p$ the sum of $a^i$ over $1 \leq a \leq p - 1$ is $0$ for $0 < i < p - 1$ and $-1$ for $i = p - 1$. The exponents that occur are at least $q$ and at most $q + j$. So only $j = q$ gives something, namely the term $a^{q}\cdot a^{q}$, and $q!\,g \equiv -(-\lambda)^q$.

For $P$ we have $\zeta^{c} - \zeta^{-c} = \zeta^{-c}((1 - \lambda)^{2c} - 1) \equiv -2c\lambda \pmod{\lambda^2}$. So
$$ P \equiv (-\lambda)^q\prod_{j=1}^{q}(4j - 2) = (-\lambda)^q\,\frac{(2q)!}{q!} \pmod{\lambda^{q+1}} . $$
By Wilson's theorem $(2q)! = (p-1)! \equiv -1$, so $q!\,P \equiv -(-\lambda)^q$. Therefore $\lambda^{q+1}$ divides $q!(g - P)$. If $g = -P$, then it divides $2q!\,P$, and so it divides $P$, because $2q!$ is prime to $p$. Then $\lambda^{2q+2}$ divides $P^2 = p^*$. This is a contradiction. So $g = P$.
:::

## A finite sum for the class number

::: theorem thm:dzet-finite-formula (Dirichlet's finite formulas) {lean="none: the proof uses the factorization of the zeta function of a quadratic field and the Gauss sum of its character, and Mathlib has neither"}
Let $d$ be a fundamental discriminant.

1. If $d < 0$, then $\displaystyle h = -\frac{w}{2\lvert d\rvert}\sum_{0 < a < \lvert d\rvert}a\,\chi_d(a)$. So $\displaystyle h = -\frac{1}{\lvert d\rvert}\sum_{0 < a < \lvert d\rvert}a\,\chi_d(a)$ for $d < -4$.
2. If $d > 0$, then $\displaystyle h\log\varepsilon = -\frac12\sum_{0 < a < d}\chi_d(a)\log\sin\frac{\pi a}{d}$.
:::

::: proof
By @thm:dzet-gauss-sum $\chi_d(m)\sqrt d = \sum_a\chi_d(a)e(am/\lvert d\rvert)$. We divide by $m$ and add over all $m \geq 1$:
$$ \sqrt d\,L(1, \chi_d) = \sum_{0 < a < \lvert d\rvert}\chi_d(a)\sum_{m=1}^{\infty}\frac{e(am/\lvert d\rvert)}{m} = -\sum_{0 < a < \lvert d\rvert}\chi_d(a)\operatorname{Log}\bigl(1 - e(a/\lvert d\rvert)\bigr) . $$
The inner series converges, since $z = e(a/\lvert d\rvert) \neq 1$ (N5, @ex:cps-boundary). For $0 < t < 1$ we have $\sum z^mt^m/m = -\operatorname{Log}(1 - tz)$. Abel's theorem (N1, @thm:abel) for the real and the imaginary part gives the value at $t = 1$, since $\operatorname{Log}$ is continuous at $1 - z$. With $x = a/\lvert d\rvert$ we have $1 - e(x) = -2i\sin(\pi x)\,e^{\pi ix} = 2\sin(\pi x)\,e^{i(\pi x - \pi/2)}$, and $\pi x - \pi/2$ lies between $-\pi/2$ and $\pi/2$. So
$$ \operatorname{Log}(1 - e(x)) = \log 2 + \log\sin(\pi x) + i\left(\pi x - \frac{\pi}{2}\right) . $$
The sum of all $\chi_d(a)$ is $G_d(0) = 0$. So the constants $\log 2$ and $-i\pi/2$ drop out, and
$$ \sqrt d\,L(1, \chi_d) = -\sum_{0 < a < \lvert d\rvert}\chi_d(a)\log\sin\frac{\pi a}{\lvert d\rvert} - \frac{\pi i}{\lvert d\rvert}\sum_{0 < a < \lvert d\rvert}a\,\chi_d(a) . $$ {#eq:dzet-two-sums}
Now we replace $a$ by $\lvert d\rvert - a$. The sine does not change. For $d < 0$ the character changes its sign, so the first sum is $0$. With $\sqrt d = i\sqrt{\lvert d\rvert}$ and @eq:dzet-l-one we get part 1. For $d > 0$ the character does not change, so $\sum a\chi_d(a) = \sum(d - a)\chi_d(a) = -\sum a\chi_d(a)$, and the second sum is $0$. With @eq:dzet-l-one we get part 2.
:::

::: example ex:dzet-minus-23 (The field $\mathbb{Q}(\sqrt{-23})$ for the last time)
By @ex:qfld-chi-23 the numbers $a < 23$ with $\chi_{-23}(a) = 1$ are $1, 2, 3, 4, 6, 8, 9, 12, 13, 16, 18$, the squares modulo $23$. Their sum is $92$. The sum of all $a$ from $1$ to $22$ is $253$, so the other eleven add up to $161$. Hence $h = -\frac{92 - 161}{23} = 3$. We used no ideal, no form and no bound (@fig:dzet-finite-sum).
:::

::: figure fig:dzet-finite-sum {fig=t2-dzet-finite-sum width=0.9}
The terms $a\chi_{-23}(a)$ for $0 < a < 23$. The bars above the axis add up to $92$ and those below it to $161$. The difference is $3 \cdot 23$.
:::

::: example ex:dzet-real (Two real fields)
1. For $d = 5$ the values of $\chi_d$ at $1, 2, 3, 4$ are $1, -1, -1, 1$. The formula gives
$$ h\log\varepsilon = \log\frac{\sin 72^\circ}{\sin 36^\circ} = \log(2\cos 36^\circ) = \log\frac{1 + \sqrt5}{2} . $$
Since $\varepsilon = (1 + \sqrt5)/2$, we get $h = 1$.
2. For $d = 229$ the sum of the $228$ logarithms gives $h\log\varepsilon = 8.137\ldots$. The fundamental unit is $\varepsilon = (15 + \sqrt{229})/2$ with $\log\varepsilon = 2.712\ldots$. So $h = 3$. An error below $1$ in the sum would still show this, because $h$ is an integer.
:::

::: algorithm alg:dzet-class-number (The class number from the finite formula) {lean="none: the specification of the algorithm is the finite class number formula of Dirichlet, which Mathlib does not have"}
Input: a fundamental discriminant $d < 0$. Output: the class number $h(d)$.

```go file=examples/T2/zeta/zeta.go region=classnumber
// ClassNumber returns the class number of the imaginary quadratic field of
// discriminant d, from the sum of a chi_d(a) for 0 < a < |d|.
func ClassNumber(d int64) int64 {
    w := int64(2)
    switch d {
    case -3:
        w = 6
    case -4:
        w = 4
    }
    sum := int64(0)
    for a := int64(1); a < -d; a++ {
        sum += a * int64(quadratic.Chi(d, a))
    }
    return -w * sum / (2 * -d) // the division is exact
}
```
:::

The algorithm needs about $\lvert d\rvert$ steps, and @alg:qfld-class-number with reduced forms needs fewer. So it is not the best way to compute, but it is an independent check: the two agree for all fundamental $d$ with $-2000 < d < 0$. The formula also gives theorems. For $d < -4$ it can be turned into
$$ h = \frac{1}{2 - \chi_d(2)}\sum_{0 < a < \lvert d\rvert/2}\chi_d(a) $$ {#eq:dzet-half-sum}
(@exr:dzet-half-sum). Since $h > 0$, more than half of the squares modulo a prime $p \equiv 3 \pmod 4$, $p > 3$, lie below $p/2$ (@exr:dzet-residues). The statement is elementary, but the proof goes through a limit at $s = 1$.

::: check chk:dzet-quadratic
1. Compute $h(-15)$ from @thm:dzet-finite-formula.
2. Check @thm:dzet-gauss-sum for $d = -3$ and $k = 1, 2, 3$.
3. Which value has $L(1, \chi_8)$? Give the first four terms of the series that are not $0$.
:::
