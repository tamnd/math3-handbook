---
title: Kummer's criterion and the irregular primes
---

The theorem of Section 6 needs regular primes, and the definition of a regular prime needs the class group of a large field. For $p = 37$ the field has degree $36$. Kummer found a test that uses only rational numbers. In this section we state it and use it. We also describe what is known about the second case.

## Bernoulli numbers

The Bernoulli numbers $B_0, B_1, B_2, \dots$ are the rational numbers with $\frac{z}{e^z - 1} = \sum_{k \geq 0} B_k\frac{z^k}{k!}$. By N5, @prop:laur-bernoulli they are given by $B_0 = 1$ and
$$ \sum_{j=0}^{k} \binom{k+1}{j}B_j = 0 \quad \text{for } k \geq 1 . $$ {#eq:cyfd-bernoulli}
So $B_1 = -\frac12$, and $B_k = 0$ for all odd $k \geq 3$. The next values are
$$ B_2 = \tfrac16, \quad B_4 = -\tfrac1{30}, \quad B_6 = \tfrac1{42}, \quad B_8 = -\tfrac1{30}, \quad B_{10} = \tfrac5{66}, \quad B_{12} = -\tfrac{691}{2730} . $$

::: theorem thm:cyfd-criterion (Kummer's criterion) {lean="none: the criterion of Kummer through Bernoulli numbers needs the analytic class number formula for cyclotomic fields, which Mathlib does not have"}
Let $p$ be an odd prime. Then $p$ is regular exactly when $p$ does not divide the numerator of any of the numbers $B_2, B_4, \dots, B_{p-3}$.
:::

We state **Kummer's criterion** without proof. Its proof uses a formula for the class number of $\mathbb{Q}(\zeta_p)$ that comes from analysis. Washington's book has it [@washington1997], and Chapter 10 proves the class number formula on which it rests. For $p = 3$ the list is empty, and for $p = 5$ it is only $B_2 = \frac16$. So the criterion agrees with @prop:cyfd-euclidean. The prime $691$ divides the numerator of $B_{12}$, so $691$ is irregular.

## Computing with the criterion

The numerators grow fast. The numerator of $B_{32}$ is $-7709321041217 = -37 \cdot 683 \cdot 305065927$. So $37$ is irregular. For a larger $p$ we do not need the exact numbers. In @eq:cyfd-bernoulli the coefficient of $B_k$ is $k + 1$, and for $k \leq p - 3$ it is not divisible by $p$. So by induction $p$ does not divide the denominator of any $B_k$ with $k \leq p - 3$, and we can calculate all of them in $\mathbb{F}_p$.

::: algorithm alg:cyfd-irregular (Irregular primes)
Input: an odd prime $p$. Output: the even numbers $k \leq p - 3$ for which $p$ divides the numerator of $B_k$. The prime $p$ is regular exactly when the list is empty.

```go file=examples/T2/cyclotomic/cyclotomic.go region=irregular
// BernoulliMod returns the classes of the Bernoulli numbers B_0, ..., B_{p-3}
// modulo the odd prime p. None of them has p in its denominator.
func BernoulliMod(p int64) []int64 {
    inv := make([]int64, p) // inv[a]*a = 1 in F_p
    inv[1] = 1
    for a := int64(2); a < p; a++ {
        inv[a] = (p - p/a) * inv[p%a] % p
    }
    b := make([]int64, p-2)
    b[0] = 1
    for k := int64(1); k <= p-3; k++ {
        sum, c := int64(0), int64(1) // c is the binomial (k+1 over j)
        for j := int64(0); j < k; j++ {
            sum = (sum + c*b[j]) % p
            c = c * (k + 1 - j) % p * inv[j+1] % p
        }
        b[k] = (p - sum) * inv[k+1] % p
    }
    return b
}

// Irregular returns the even k with 2 <= k <= p-3 for which p divides the
// numerator of B_k. By Kummer's criterion p is regular if there is none.
func Irregular(p int64) []int64 {
    var ks []int64
    for k, b := range BernoulliMod(p) {
        if k > 0 && k%2 == 0 && b == 0 {
            ks = append(ks, int64(k))
        }
    }
    return ks
}
```
:::

::: lean alg:cyfd-irregular
:::

The time is proportional to $p^2$. This is good enough for all $p$ up to some thousands.

::: example ex:cyfd-irregular (Irregular primes below 200)
The irregular primes below $200$ are
$$ 37, \quad 59, \quad 67, \quad 101, \quad 103, \quad 131, \quad 149, \quad 157 . $$
The indices $k$ are $32$, $44$, $58$, $68$, $24$, $22$ and $130$ for the first seven. The prime $157$ divides two numerators, those of $B_{62}$ and $B_{110}$. So $37$ of the $45$ odd primes below $200$ are regular (@fig:cyfd-irregular).
:::

::: figure fig:cyfd-irregular {fig=t2-cyfd-irregular width=0.95}
The odd primes below $200$. The eight dark boxes are the irregular primes, with the indices $k$ of the Bernoulli numbers $B_k$ whose numerators they divide.
:::

Of the $166$ primes from $5$ to $1000$, $64$ are irregular, about $39$ percent. A model with random residues agrees with this. The prime $p$ has $\frac{p-3}{2}$ chances to divide a numerator, each with the probability $\frac1p$. So the probability of no success is about $e^{-1/2} = 0.607$ for large $p$. This is a guess and not a proof. It is even unknown whether there are infinitely many regular primes. For irregular primes there is a theorem.

::: theorem thm:cyfd-infinite (Jensen 1915) {lean="none: the proof uses the criterion of Kummer through Bernoulli numbers, which Mathlib does not have"}
There are infinitely many irregular primes.
:::

Jensen published the first proof [@jensen1915]. In @exr:cyfd-infinitely-many you prove the theorem in the way of Carlitz [@carlitz1954], from Kummer's criterion and two known theorems on Bernoulli numbers that are stated there.

## The second case

Kummer proved more than the first case.

::: theorem thm:cyfd-regular-flt (Kummer 1850) {lean="none: Mathlib does not have the theorem of Kummer on the Fermat equation for regular primes"}
If $p$ is a regular prime, then there are no integers $x, y, z$ with $x^p + y^p = z^p$ and $xyz \neq 0$.
:::

We do not prove this theorem here [@kummer1850; @edwards1977]. But we can say what the proof looks like, because @thm:cyfd-three is an example of it. Let $p \mid z$. All factors $x + \zeta^i y$ are now divisible by $\lambda$, and exactly one of them is divisible by $\lambda^2$. After division by $\lambda$ the ideals are coprime, and the regularity of $p$ gives numbers whose $p$-th powers are the factors, up to units. A linear relation between three of the factors is a new equation
$$ x_1^p + \varepsilon y_1^p = \varepsilon_1\lambda^{mp}z_1^p $$
with units $\varepsilon$ and $\varepsilon_1$ and a smaller exponent of $\lambda$. For a descent one needs that $\varepsilon$ is a $p$-th power. The equation shows that $\varepsilon$ is congruent to an integer modulo $p$. For $p = 3$ we used at this place that $\varepsilon = \pm1$ (@lem:cyfd-unit-three). For the general case Kummer proved the following statement. It is also called Kummer's lemma, and it is much deeper than @lem:cyfd-kummer-units.

::: theorem thm:cyfd-second-lemma (Units that are $p$-th powers) {lean="none: the second lemma of Kummer on units needs p-adic methods for class numbers that Mathlib does not have"}
Let $p$ be a regular prime, and let $u$ be a unit of $\mathbb{Z}[\zeta]$ that is congruent to an integer modulo $p$. Then $u$ is the $p$-th power of a unit.
:::

This is stated without proof [@washington1997]. One proof studies the extension of $\mathbb{Q}(\zeta)$ by a $p$-th root of $u$. If $u$ is not a $p$-th power, then this is an unramified extension of degree $p$, and class field theory finds a class of order $p$. For an irregular prime the second case needs other methods.

::: check chk:cyfd-criterion
1. Use @eq:cyfd-bernoulli modulo $7$ to compute the classes of $B_2$ and $B_4$ in $\mathbb{F}_7$. Is $7$ regular?
2. The numerator of $B_{16}$ is $-3617$, and $3617$ is a prime. What does this say about the prime $3617$?
3. Show from the values above that $11$ and $13$ are regular. Which $B_k$ do you need for each of them?
:::
