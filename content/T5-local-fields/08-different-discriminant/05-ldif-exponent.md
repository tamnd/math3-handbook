---
title: Which exponents are possible?
---

Let $\ell/k$ be separable from now on. The exponent $d(L/K)$ is not free if $e$ is given. We begin with the totally ramified case, where everything can be read from the coefficients of a polynomial.

::: proposition prop:ldif-eisenstein (The exponent from an Eisenstein polynomial) {lean="none: the proof is long and is left to a later pass"}
Let $L/K$ be totally ramified and separable of degree $n$, and let $g(x) = \sum_{i = 0}^n a_ix^i$ be the minimal polynomial of a uniformizer $\Pi$, with $a_n = 1$. Then
$$ d(L/K) = \min_{1 \leq i \leq n} v_L(ia_i\Pi^{i - 1}) = \min_{1 \leq i \leq n} \bigl( n\,v_K(ia_i) + i - 1 \bigr) . $$ {#eq:ldif-eisenstein}
:::

::: proof
By @thm:lunr-eisenstein $\mathcal{O}_L = \mathcal{O}_K[\Pi]$. So $d(L/K)$ is the valuation of $g'(\Pi) = \sum_i ia_i\Pi^{i - 1}$, by @prop:ldif-derivative. The number $ia_i$ lies in $K$, and its valuation $v_L$ is a multiple of $n$ or $\infty$. So the terms that are not $0$ have valuations in different classes modulo $n$, and the smallest one is the valuation of the sum.
:::

So the number $d(L)$ of @lem:lunr-discriminant, which counts in Serre's mass formula, is the exponent of the different.

::: theorem thm:ldif-exponent (Bounds for the exponent) {lean="none: this library has only a lower bound for the exponent"}
Let $L/K$ be a finite separable extension with a separable residue extension.

1. If $L/K$ is tame, then $d(L/K) = e - 1$.
2. If $L/K$ is wild, then
$$ e \leq d(L/K) \leq e - 1 + v_L(e) . $$ {#eq:ldif-bounds}
:::

::: proof
Let $L_0$ be the largest unramified extension of $K$ in $L$ (@cor:lunr-inertia-field). By @thm:ldif-unramified $d(L_0/K) = 0$. So $d(L/K) = d(L/L_0)$ by the rule for towers. Now $L/L_0$ is totally ramified of degree $e$, and we use @prop:ldif-eisenstein for it with $n = e$.

The term with $i = n$ is $v_L(e) + e - 1$. So this is an upper bound in each case. For $i < n$ the coefficient $a_i$ is divisible by the uniformizer of $L_0$. So the term with $i$ is at least $n + i - 1 \geq e$.

If $L/K$ is tame, then $v_L(e) = 0$, and the term with $i = n$ is $e - 1$. It is the smallest one. If $L/K$ is wild, then the residue characteristic divides $e$. So $v_L(e) \geq e$, and all terms are at least $e$.
:::

Part 1 is the theorem of T2 on the exponent $e - 1$ (@thm:ramk-different-exponent) with a shorter proof. New is the upper bound. For a finite extension $K$ of $\mathbb{Q}_p$ it is a finite number that depends only on $K$ and $e$. For a wild prime T2 had only the bound $d \geq e$.

::: example ex:ldif-exponents (Small degrees over $\mathbb{Q}_2$ and $\mathbb{Q}_3$)
Let $L/\mathbb{Q}_p$ be totally ramified of degree $n$. We go through all Eisenstein polynomials with @eq:ldif-eisenstein.

*$p = 2$, $n = 2$.* The terms are $2v(a_1) \geq 2$ and $2 + 1 = 3$. So $d$ is $2$ or $3$.

*$p = 2$, $n = 4$.* The terms are $4v(a_1)$, then $4v(a_2) + 5$ since $2a_2$ occurs, then $4v(a_3) + 2$, and $8 + 3 = 11$. The coefficients have the valuation $1$ or more. So the terms are at least $4$, $9$ and $6$, and in steps of $4$. The minimum can be $4, 6, 8, 9, 10$ or $11$. The numbers $5$ and $7$ do not occur.

*$p = 3$, $n = 3$.* The terms are $3v(a_1)$, $3v(a_2) + 1$ and $3 + 2 = 5$. So $d$ is $3$, $4$ or $5$.

The other cases with $n \leq 4$ are tame, with $d = n - 1$. @fig:ldif-exponents has all of them.
:::

::: figure fig:ldif-exponents {fig=t5-ldif-exponents width=0.95}
The exponents $d$ of totally ramified extensions of $\mathbb{Q}_2$ and $\mathbb{Q}_3$ of degree $2$, $3$ and $4$. A full dot is an exponent that occurs. The bar goes from $e$ to $e - 1 + v_L(e)$ in the wild cases. The hollow dots are the numbers in the bar that do not occur.
:::

If the characteristic of $K$ does not divide $n$, the upper bound is reached: the polynomial $x^n - \pi$ has only the term with $i = n$. The lower bound $e$ is reached exactly if $v_K(a_1) = 1$ for some Eisenstein polynomial. The numbers between the bounds were determined by Ore [@ore1926], and the notes of this chapter give his condition.

::: example ex:ldif-characteristic-p (No bound in characteristic $p$)
Let $K = \mathbb{F}_p((t))$ and $L = K(y)$ with $y^p - y = t^{-m}$, where $m \geq 1$ is prime to $p$. By @exr:lrmg-artin-schreier $L/K$ is totally ramified of degree $p$ with the only break $m$. So Hilbert's formula gives
$$ d(L/K) = (p - 1)(m + 1) . $$
This number is not bounded. The upper bound of the theorem says nothing here: in characteristic $p$ we have $v_L(p) = v_L(0) = \infty$. The missing bound is one reason why $K$ has infinitely many extensions of degree $p$, while $\mathbb{Q}_p$ has finitely many (@thm:lunr-finitely-many).
:::

::: algorithm alg:ldif-exponent (The exponent of the different)
Input: a prime $p$ and an Eisenstein polynomial $g(x) = \sum_i a_ix^i$ over $\mathbb{Z}_p$ of degree $n$. Output: the exponent $d(L/\mathbb{Q}_p)$ of the field $L$ of a root.

1. For $i = 1, \dots, n$ with $a_i \neq 0$ compute $n\,v_p(ia_i) + i - 1$.
2. Return the smallest of these numbers.
:::

```go file=examples/T5/different/different.go region=exponent
// Exponent returns the exponent of the different for the field of a root of
// the Eisenstein polynomial a[0] + a[1]x + ... + a[n]x^n over Z_p.
func Exponent(p int64, a []int64) int {
    n := len(a) - 1
    d := n*val(int64(n), p) + n - 1 // the term with i = n
    for i := 1; i < n; i++ {
        if a[i] != 0 {
            d = min(d, n*val(int64(i)*a[i], p)+i-1)
        }
    }
    return d
}
```

The exact coefficients are not necessary. A coefficient $a_i$ matters only if $n\,v_p(ia_i) + i - 1$ is below the bound in @eq:ldif-bounds. So it is enough to know the $a_i$ modulo $p^r$ for an $r$ that depends only on $n$ and $p$.

::: check chk:ldif-exponent
1. Find $d(L/\mathbb{Q}_2)$ for the fields of $x^4 + 2x + 2$, of $x^4 + 2x^3 + 2$ and of $x^4 - 2$.
2. Which exponents are possible for a totally ramified extension of degree $6$ of $\mathbb{Q}_3$?
3. Let $L/\mathbb{Q}_2$ have $e = 2$ and $f = 3$. Which powers of $2$ can be the discriminant?
:::
