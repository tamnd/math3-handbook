---
title: Integers of bounded size
---

A rational integer has a size, its absolute value, and only finitely many integers have a size at most $B$. For the integers of a number field one absolute value is not enough, because $\sqrt 2 - 1$ has powers as small as we want. We measure an integer by all its conjugates.

::: definition def:nfld-house (House)
Let $\alpha$ be an element of a number field, with the conjugates $\alpha_1, \dots, \alpha_d$ in $\mathbb{C}$. The **house of an algebraic integer** $\alpha$, and of any algebraic number, is
$$ \operatorname{house}(\alpha) = \max_{1 \leq i \leq d} \lvert \alpha_i \rvert . $$ {#eq:nfld-house}
:::

::: lean def:nfld-house
:::

Many books draw the house as a small roof over the letter $\alpha$, and this gave the name. If $\alpha$ lies in a number field $K$ of degree $n$, then @prop:nfld-embeddings shows
$$ \operatorname{house}(\alpha) = \max_{1 \leq i \leq n} \lvert \sigma_i(\alpha) \rvert . $$ {#eq:nfld-house-embeddings}
The right side seems to depend on $K$, but the left side does not. For example, $\operatorname{house}(\sqrt 2 - 1) = 1 + \sqrt 2$ in $\mathbb{Q}(\sqrt 2)$ and in $\mathbb{Q}(\sqrt 2, \sqrt 3)$.

::: proposition prop:nfld-house (Rules for the house)
Let $\alpha$ and $\beta$ be elements of a number field $K$.

1. $\operatorname{house}(\alpha + \beta) \leq \operatorname{house}(\alpha) + \operatorname{house}(\beta)$, and $\operatorname{house}(\alpha\beta) \leq \operatorname{house}(\alpha)\operatorname{house}(\beta)$.
2. $\operatorname{house}(\alpha^k) = \operatorname{house}(\alpha)^k$ for $k \geq 1$.
3. If $\alpha$ is a nonzero algebraic integer, then $\operatorname{house}(\alpha) \geq 1$.
:::

::: proof
Parts 1 and 2 hold for each $\lvert \sigma_i(\cdot) \rvert$, and we take the maximum in @eq:nfld-house-embeddings. For part 3, the product of the conjugates of $\alpha$ is $\pm m_\alpha(0)$. This is a rational integer by @prop:nfld-minimal-polynomial, and it is not $0$, since $m_\alpha$ is irreducible and $\alpha \neq 0$. So the product has absolute value at least $1$, and so has one of its factors.
:::

::: lean prop:nfld-house
:::

## Finitely many integers

::: theorem thm:nfld-bounded (Integers with bounded conjugates) {lean="none: this library has the statement only for the integers of one number field, not for all algebraic integers of bounded degree"}
Let $n \geq 1$ be an integer and $B \geq 0$ a real number. There are finitely many algebraic integers of degree at most $n$ whose conjugates all have absolute value at most $B$.
:::

::: proof
Let $\alpha$ be such an integer, of degree $d \leq n$, with the conjugates $\alpha_1, \dots, \alpha_d$. Its minimal polynomial is
$$ m_\alpha(x) = \prod_{i=1}^{d} (x - \alpha_i) = x^d + a_1x^{d-1} + \dots + a_d , $$
where $(-1)^ka_k$ is the sum of all products of $k$ of the $\alpha_i$ with different indices. There are $\binom{d}{k}$ such products, and each has absolute value at most $B^k$, so
$$ \lvert a_k \rvert \leq \binom{d}{k}B^k \qquad (1 \leq k \leq d) . $$ {#eq:nfld-coefficient-bound}
The $a_k$ are rational integers by @prop:nfld-minimal-polynomial. So there are finitely many choices for each $a_k$, and finitely many polynomials $m_\alpha$ of degree at most $n$. Each has at most $n$ roots.
:::

All hypotheses are needed. The numbers $\sqrt[k]{2}$ all have house at most $2$, but their degrees grow. And the bound must hold for all conjugates: the powers of $\sqrt 2 - 1$ are infinitely many integers of degree $2$ in the interval $(0, 1)$. The number $\alpha$ must also be an integer, since there are infinitely many rational numbers between $0$ and $1$.

The proof is an algorithm, if we can decide whether the roots of a polynomial lie in a disc. A computation of the roots with rounding errors fails when a root lies on the circle. The next test uses only rational numbers.

::: proposition prop:nfld-disc-test (An exact test for a disc) {lean="none: the proof counts exactly the roots in a disc of the polynomial whose roots are the products of pairs of roots, and Mathlib has no resultants of this kind and no counting of roots in the manner of Sturm"}
Let $f \in \mathbb{Q}[x]$ be monic with the complex roots $\alpha_1, \dots, \alpha_d$, with repetitions, and let $B \geq 0$. Put
$$ P(y) = \prod_{i=1}^{d}\prod_{j=1}^{d} (y - \alpha_i\alpha_j) . $$ {#eq:nfld-products}
All $\alpha_i$ satisfy $\lvert \alpha_i \rvert \leq B$ exactly when all coefficients of $P(y + B^2)$ are at least $0$.
:::

::: proof
The roots of $f$ are closed under complex conjugation, so the roots of $P$ are too, and $P$ has real coefficients. Let $h$ be the maximum of the $\lvert \alpha_i \rvert$. All roots of $P$ have absolute value at most $h^2$. If $\lvert \alpha_i \rvert = h$, then $\overline{\alpha_i}$ is also a root of $f$, so $h^2 = \alpha_i\overline{\alpha_i}$ is a root of $P$.

Let $h \leq B$. A real root $\rho$ of $P$ gives the factor $y + (B^2 - \rho)$ of $P(y + B^2)$. A pair $\rho, \overline{\rho}$ gives the factor
$$ y^2 + 2(B^2 - \operatorname{Re}\rho)y + \lvert B^2 - \rho \rvert^2 . $$
Since $\lvert \rho \rvert \leq B^2$, all these coefficients are at least $0$, and so are the coefficients of the product.

Let $h > B$. Then $h^2 - B^2$ is a positive root of $P(y + B^2)$. This polynomial is monic, and a monic polynomial with coefficients at least $0$ has positive values at positive numbers. So some coefficient is negative.
:::

The coefficients of $P$ come from those of $f$ without the roots. If $s_k = \sum_i \alpha_i^k$, then the $k$-th power sum of the $d^2$ products $\alpha_i\alpha_j$ is $s_k^2$. The [[newton-identities|Newton identities]] (A5, @prop:splf-newton-identities) lead from the coefficients of $f$ to the $s_k$, and from the numbers $s_k^2$ back to the coefficients of $P$.

::: algorithm alg:nfld-bounded (All integers of degree at most $n$ and house at most $B$) {lean="none: the algorithm keeps a polynomial by the exact test for a disc, whose proof needs a count of roots that Mathlib does not have"}
Input: $n \geq 1$ and a rational $B \geq 0$.

1. for $d = 1, \dots, n$, list all monic $f = x^d + a_1x^{d-1} + \dots + a_d$ in $\mathbb{Z}[x]$ with $\lvert a_k \rvert \leq \binom{d}{k}B^k$ for all $k$
2. keep $f$ if all its roots satisfy $\lvert \alpha_i \rvert \leq B$, by the test of @prop:nfld-disc-test
3. remove each $f$ that is a product of two kept polynomials of smaller degree
4. return the roots of the remaining polynomials
:::

Step 3 leaves the irreducible polynomials. If $f \in \mathbb{Z}[x]$ is monic and reducible over $\mathbb{Q}$, then it is a product of monic polynomials in $\mathbb{Z}[x]$ of smaller degree, by Gauss's lemma (A4, @thm:pring-gauss-lemma). Their roots are roots of $f$, so step 2 kept them. The program does step 2 as follows.

```go file=examples/T2/nfld/nfld.go region=indisc
// InDisc reports whether all complex roots of the monic polynomial f lie in
// the disc |z| <= b, for a rational b >= 0. The test is exact.
func InDisc(f Poly, b *big.Rat) bool {
    n := len(f) - 1
    s := powerSums(f, n*n)
    for _, v := range s {
        v.Mul(v, v) // the power sums of the n^2 products of two roots
    }
    p := fromPowerSums(s)
    for _, c := range p.shift(new(big.Rat).Mul(b, b)) {
        if c.Sign() < 0 {
            return false
        }
    }
    return true
}
```

::: example ex:nfld-degree-two (Degree 2 and house at most 2)
For $d = 2$ and $B = 2$ the bounds are $\lvert a_1 \rvert \leq 4$ and $\lvert a_2 \rvert \leq 4$, so there are $81$ polynomials to test. The algorithm leaves $26$ irreducible ones with $52$ roots. The four polynomials $x^2 - 2$, $x^2 - 3$ and $x^2 \pm x - 1$ have real roots, $8$ in all. The other $44$ numbers are not real and form the pattern of @fig:nfld-house. In degree $1$ there are the five integers $0, \pm 1, \pm 2$.
:::

::: figure fig:nfld-house {fig=t2-nfld-house width=0.75}
The $52$ algebraic integers of degree $2$ whose conjugates all lie in the closed disc of radius $2$. The six on the unit circle, drawn hollow, are roots of unity.
:::

## The smallest size

With $B = 1$ the bounds for $d = 2$ are $\lvert a_1 \rvert \leq 2$ and $\lvert a_2 \rvert \leq 1$. Of the $15$ polynomials, three are left: $x^2 + 1$, $x^2 + x + 1$ and $x^2 - x + 1$. Their roots are the roots of unity of orders $4$, $3$ and $6$. No other integer of degree $2$ has a house of $1$. Kronecker proved that this is the rule in every degree [@kronecker1857]. We call it **Kronecker's theorem on conjugates**.

::: theorem thm:nfld-kronecker (Kronecker)
Let $\alpha \neq 0$ be an algebraic integer whose conjugates all have absolute value at most $1$. Then $\alpha$ is a root of unity.
:::

::: proof
Let $K = \mathbb{Q}(\alpha)$, of degree $n$. The powers $\alpha, \alpha^2, \alpha^3, \dots$ are integers of $K$, so their degrees are at most $n$. By @prop:nfld-house, $\operatorname{house}(\alpha^k) = \operatorname{house}(\alpha)^k \leq 1$. By @thm:nfld-bounded with $B = 1$ there are finitely many such integers. So two powers are equal, say $\alpha^k = \alpha^l$ with $k < l$. Since $\alpha \neq 0$, we get $\alpha^{l-k} = 1$.
:::

::: lean thm:nfld-kronecker
:::

The proof uses both properties of the house: a power of $\alpha$ has the power of its size, and few integers are small. Conversely, a root of unity has the house $1$, because each conjugate is again a root of unity. So the integers of house $1$ are the roots of unity, and every other nonzero integer has a house greater than $1$. How close to $1$ can it be? @exr:nfld-smallest-house follows this question.

::: pitfall pit:nfld-kronecker (One conjugate is not enough)
The hypothesis asks for all conjugates of an algebraic integer.

1. The number $(3 + 4i)/5$ and its conjugate have absolute value $1$. But the minimal polynomial is $x^2 - \tfrac65x + 1$, so the number is not an integer, and it is not a root of unity.
2. The polynomial $x^4 - 2x^3 + x^2 - 2x + 1$ is irreducible, and it has two roots on the unit circle. They are integers of absolute value $1$, but not roots of unity, because a third conjugate is real and about $1.883$.
:::

To check the second example, divide by $x^2$ and put $y = x + 1/x$. The equation becomes $y^2 - 2y - 1 = 0$, so $y = 1 \pm \sqrt 2$. For $y = 1 - \sqrt 2$, which lies between $-2$ and $2$, the two solutions $x$ are on the unit circle. For $y = 1 + \sqrt 2 > 2$ they are real, and one is greater than $1$. The numbers $\pm 1$ are not roots, so there is no linear factor over $\mathbb{Q}$. A quadratic factor has the complex pair or the two real numbers as its roots, but the sums $1 - \sqrt 2$ and $1 + \sqrt 2$ are not rational.

::: check chk:nfld-house
1. What is the house of $(1 + \sqrt 5)/2$, and what is the house of its inverse?
2. Which polynomials does @alg:nfld-bounded list for $n = 1$ and $B = 3/2$, and which numbers does it return?
3. The number $\alpha = (1 + \sqrt{-15})/4$ and its conjugate have absolute value $1$. Is $\alpha$ a root of unity?
:::
