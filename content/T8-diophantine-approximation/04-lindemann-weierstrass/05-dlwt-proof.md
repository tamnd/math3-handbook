---
title: The end of the proof
---

Each $J_i$ is small, and each $J_i$ has a factor $(p-1)!$ in a ring of algebraic integers. There is no contradiction yet: a nonzero algebraic integer can be small. For example, $(\sqrt2 - 1)^{10}$ is about $0.00015$. Which integer do we take in place of $J_i$? We take the product of all of them.

::: proposition prop:dlwt-product (The product of the numbers $J_i$) {lean="none: a step of the proof on paper"}
Let $C$ and the numbers $J_1, \dots, J_n$ be as in @def:dlwt-integrals, and suppose that $\operatorname{ev}(C) = 0$. Let $D = D_1 \cdots D_n$ with $D_i$ from @lem:dlwt-divisible, let $b = \beta_1 \cdots \beta_n$, and let $N = J_1 \cdots J_n$.

1. $D$ and $b$ are nonzero integers.
2. $N$ is an integer, $((p-1)!)^n$ divides $N$, and
$$ \frac{N}{((p-1)!)^n} \equiv (-1)^n\,l^{np}\,b\,D^p \pmod p . $$ {#eq:dlwt-congruence}

So if the prime $p$ divides none of $l$, $b$ and $D$, then $N \neq 0$ and $\lvert N\rvert \geq ((p-1)!)^n$.
:::

The primes to avoid form a finite set, the prime divisors of $l\,b\,D$. This set does not depend on $p$, because $l$, $b$ and $D$ do not.

::: proof
*The permutation.* Let $G$ be the Galois group of $K$, and let $\sigma \in G$. The number $\sigma(\alpha_i)$ is a conjugate of $\alpha_i$. Since $C$ is complete, it is one of the exponents, say $\sigma(\alpha_i) = \alpha_{\tau(i)}$ and $\beta_{\tau(i)} = \beta_i$. The map $\sigma$ is injective, so $\tau$ is a permutation of $1, \dots, n$. It depends on $\sigma$.

Apply $\sigma$ to the coefficients of $f_i$. The product $(x - \alpha_1) \cdots (x - \alpha_n)$ does not change, because its factors are permuted. The divisor $x - \alpha_i$ becomes $x - \alpha_{\tau(i)}$. So $f_i$ becomes $f_{\tau(i)}$, and $F_i$ becomes $F_{\tau(i)}$. Therefore $\sigma(F_i(\alpha_k)) = F_{\tau(i)}(\alpha_{\tau(k)})$. By @lem:dlwt-values and $\beta_k = \beta_{\tau(k)}$,
$$ \sigma(J_i) = -\sum_k\beta_{\tau(k)}F_{\tau(i)}(\alpha_{\tau(k)}) = J_{\tau(i)} . $$ {#eq:dlwt-permutation}
In the same way $\sigma(D_i) = \prod_{k \neq i}(l\alpha_{\tau(i)} - l\alpha_{\tau(k)}) = D_{\tau(i)}$.

*Part 1.* By the last formula $\sigma$ permutes the factors of $D$, so $\sigma(D) = D$ for all $\sigma \in G$. So $D$ is rational (@thm:ftgt-galois-equiv). It is an algebraic integer, so $D \in \mathbb{Z}$ (@prop:nfld-fractions). No $D_i$ is zero. The number $b$ is a product of nonzero integers.

*Part 2.* By @lem:dlwt-divisible there are algebraic integers $\theta_i \in K$ with
$$ J_i = (p-1)!\,\bigl(-\beta_i\,l^pD_i^p + p\,\theta_i\bigr) . $$
Multiply these equations. We get $N = ((p-1)!)^nM$ with
$$ M = (-1)^n\,b\,l^{np}D^p + p\,\theta , $$
where $\theta$ is a polynomial in the algebraic integers $\theta_i$, $D_i$ with integer coefficients. So $M$ and $\theta$ are algebraic integers. By @eq:dlwt-permutation the product $N$ is fixed by $G$, so $N$ and $M$ are rational. Hence $M \in \mathbb{Z}$. Then $\theta = \frac1p\bigl(M - (-1)^nb\,l^{np}D^p\bigr)$ is rational too, and also an integer. This is @eq:dlwt-congruence.

If $p$ does not divide $l$, $b$ and $D$, then $p$ does not divide $M$. In particular $M \neq 0$, so $\lvert M\rvert \geq 1$.
:::

Now all parts are ready.

::: proof
*Proof of @thm:dlwt-linear.* Suppose that $\beta_1e^{\alpha_1} + \dots + \beta_ne^{\alpha_n} = 0$ for distinct algebraic numbers $\alpha_i$ and algebraic coefficients that are not all zero. By @prop:dlwt-reduction there is a complete formal sum $C$ with $\operatorname{ev}(C) = 0$ and at least two terms. From now on $n$, $\alpha_i$ and $\beta_i$ belong to $C$, as in @eq:dlwt-complete-sum. Let $p$ be a prime that does not divide $l\,b\,D$. By @prop:dlwt-product and @lem:dlwt-small,
$$ ((p-1)!)^n \leq \lvert J_1 \cdots J_n\rvert \leq c^{np}, \quad\text{so}\quad (p-1)! \leq c^p . $$
The number $c$ does not depend on $p$, and $c^p/(p-1)! \to 0$. There are infinitely many primes, and only finitely many divide $l\,b\,D$. So we can choose $p$ such that the last inequality is false. This is a contradiction.
:::

By @prop:dlwt-equivalent this also proves @thm:dlwt-independence.

## A false relation, step by step

::: example ex:dlwt-false-relation (Two plus two exponentials)
The formal sum $C = 2 + [\sqrt2] + [-\sqrt2]$ is complete. Its value is $6.3563\ldots$ We suppose that it is $0$, and follow the proof until it breaks. The data are $n = 3$, $(\alpha_i) = (0, \sqrt2, -\sqrt2)$, $(\beta_i) = (2, 1, 1)$, $l = 1$ and $b = 2$. Here $D_1 = -2$ and $D_2 = D_3 = 4$, so $D = -32$. The only prime to avoid is $2$.

For $p = 3$ the polynomials are $f_1$, $f_2$ in @fig:dlwt-polynomials and $f_3(x) = -f_2(-x)$. The supposed relation gives
$$ J_1 = -(2F_1(0) + F_1(\sqrt2) + F_1(-\sqrt2)) = -230560, \qquad J_2, J_3 = -238592 \mp 29136\sqrt2 . $$
The automorphism $\sqrt2 \mapsto -\sqrt2$ fixes $J_1$ and exchanges $J_2$ and $J_3$. The product is
$$ N = -12733443643064320 = (2!)^3 \cdot (-1591680455383040) . $$
The last factor is $1$ modulo $3$. The congruence predicts $(-1)^3 \cdot 2 \cdot (-32)^3 = 65536 \equiv 1$.

The integrals say something else. By numerical integration they are $-1.852$, $2.840$, $-1.648$, with the product $8.67$. For $p = 5$ the relation gives $N = (4!)^3 \cdot (-10565327879477146247374815625216)$, and the integrals have the product $5.90$. But a nonzero multiple of $(4!)^3 = 13824$ cannot be $5.90$. So the relation is false.
:::

For this argument we need numerical integration. The bound of the proof does it without: on $[-\sqrt2, \sqrt2]$ we have $\lvert x(x^2-2)\rvert \leq 1.0887$, and this gives $\lvert J_1J_2J_3\rvert \leq 32\,\bigl(2\sqrt2\,e^{\sqrt2}\bigr)^3 \cdot 1.0887^{3(p-1)}$. At $p = 7$ this is less than $240000$, and $(6!)^3 = 373248000$. The rough constant of @lem:dlwt-small needs a larger prime. @fig:dlwt-size shows a bound of this type.

::: figure fig:dlwt-size {fig=t8-dlwt-size width=0.85}
The two bounds for $\lvert N\rvert$ in @ex:dlwt-false-relation on a logarithmic scale. The bound from above uses $\lvert x - \alpha_m\rvert \leq 2\sqrt2$ for each factor. It is below $((p-1)!)^3$ from $p = 67$ on.
:::

The numbers $J_i$ lie in $\mathbb{Q}(\sqrt2)$. For other exponents the field can have a large degree. A program can avoid the field. Let $g(x) = \prod_i(x - \alpha_i)$, a polynomial with rational coefficients. Then $J_i = \Psi(\alpha_i)$ for one polynomial $\Psi$ with rational coefficients, and $\prod_i\Psi(\alpha_i)$ is the determinant of the multiplication by $\Psi$ on $\mathbb{Q}[y]/(g)$. The function below computes this determinant.

```go file=examples/T8/hermite/dlwt_product.go region=norm
// NormMod returns the product of psi(a) over the zeros a of g, as the
// determinant of the multiplication by psi on Q[y]/(g). Index i belongs to y^i.
// The leading coefficient of g is 1, and psi has len(g)-1 coefficients.
func NormMod(psi, g []*big.Rat) *big.Rat {
    n := len(g) - 1
    m := mulRows(psi, g) // row i is y^i psi modulo g
    det := big.NewRat(1, 1)
    for c := range n {
        r := c
        for r < n && m[r][c].Sign() == 0 {
            r++
        }
        if r == n {
            return new(big.Rat)
        }
        if r != c {
            m[r], m[c] = m[c], m[r]
            det.Neg(det)
        }
        det.Mul(det, m[c][c])
        for r := c + 1; r < n; r++ {
            q := new(big.Rat).Quo(m[r][c], m[c][c])
            for j := c; j < n; j++ {
                m[r][j].Sub(m[r][j], new(big.Rat).Mul(q, m[c][j]))
            }
        }
    }
    return det
}
```

::: check chk:dlwt-proof
1. For $C = 1 - 2[2]$ compute $D_1$, $D_2$, $D$ and $b$. Which primes does the proof avoid?
2. Why is $J_1$ rational in @ex:dlwt-false-relation, and $J_2$ not?
3. Where does the proof use that conjugate exponents have equal coefficients?
:::
