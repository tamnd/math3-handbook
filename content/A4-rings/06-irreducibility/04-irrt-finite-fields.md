---
title: Irreducible polynomials over finite fields
---

Over $\mathbb{F}_p$ there are exactly $p^n$ monic polynomials of degree $n$, since each of the $n$ coefficients below the top can take $p$ values. So we can ask how many of them are irreducible. Gauss found the answer. It comes from one polynomial, $x^{p^n} - x$, which contains every monic irreducible polynomial of degree dividing $n$ exactly once.

## The count

Write $N_p(n)$ for the **number of irreducible polynomials** over $\mathbb{F}_p$ that are monic of degree $n$. Over $\mathbb{F}_2$ the first values are easy to list:

- degree 1: $x$ and $x + 1$, so $N_2(1) = 2$;
- degree 2: only $x^2 + x + 1$, so $N_2(2) = 1$;
- degree 3: $x^3 + x + 1$ and $x^3 + x^2 + 1$, so $N_2(3) = 2$;
- degree 4: $x^4 + x + 1$, $x^4 + x^3 + 1$ and $x^4 + x^3 + x^2 + x + 1$, so $N_2(4) = 3$.

A cubic is irreducible exactly when it has no root, by @thm:irrt-degree-three, and a quartic exactly when it has no root and is not divisible by $x^2 + x + 1$. @fig:irrt-f2-tree shows all monic polynomials of degree at most 4 over $\mathbb{F}_2$, with the irreducible ones marked.

::: figure fig:irrt-f2-tree {fig=a4-irrt-f2-tree width=0.98}
The monic polynomials of degree 1 to 4 over $\mathbb{F}_2$, as a tree. Each polynomial is written by its coefficients from the top down, so $10011$ is $x^4 + x + 1$. The two children of $f$ are $xf$ and $xf + 1$. The irreducible polynomials are drawn as filled circles. Column $n$ has $2^n$ polynomials and $N_2(n)$ filled circles: 2, 1, 2 and 3.
:::

## The polynomial whose roots are a whole field

The main fact is a factorization. Its proof uses the formal derivative of a polynomial over a field $F$: for $f = \sum a_i x^i$, put $Df = \sum i a_i x^{i - 1}$. This needs no limits. The derivative is linear, and the product rule $D(fg) = (Df) g + f (Dg)$ holds. Both sides of the product rule are linear in $f$ and in $g$, so it suffices to check it for $f = x^i$ and $g = x^j$, where both sides are $(i + j) x^{i + j - 1}$.

::: lemma lem:irrt-squarefree (A square factor divides the derivative)
Let $F$ be a field and $f, g \in F[x]$. If $g^2$ divides $f$, then $g$ divides $Df$.
:::

::: proof
Write $f = g^2 h$. By the product rule, $Df = 2g(Dg)h + g^2 Dh = g \cdot (2(Dg)h + g Dh)$.
:::

::: lean lem:irrt-squarefree
:::

::: proposition prop:irrt-frobenius-product (The factors of $x^{p^n} - x$)
Let $p$ be a prime and $n \geq 1$. In $\mathbb{F}_p[x]$,
$$ x^{p^n} - x = \prod g , $$
where $g$ runs over all monic irreducible polynomials over $\mathbb{F}_p$ whose degree divides $n$, each taken once.
:::

::: proof
Let $F = x^{p^n} - x$. There are three steps.

*No square factor.* Suppose $g^2 \mid F$ with $\deg g \geq 1$. By @lem:irrt-squarefree, $g$ divides $DF = p^n x^{p^n - 1} - 1$. But $p^n = 0$ in $\mathbb{F}_p$, so $DF = -1$, and no polynomial of degree at least 1 divides $-1$.

*Each g of degree dividing n divides F.* Let $g$ be monic irreducible of degree $d$. By @thm:rquo-adjoin-root, $K = \mathbb{F}_p[x]/(g)$ is a field, and every element is $c_0 + c_1 \alpha + \dots + c_{d-1}\alpha^{d-1}$ in exactly one way, with $c_i$ in $\mathbb{F}_p$ and $\alpha$ the class of $x$. So $K$ has $p^d$ elements, and its group of nonzero elements has $p^d - 1$ elements. By Lagrange (@cor:cos-order-divides), $\beta^{p^d - 1} = 1$ for every $\beta \neq 0$ in $K$. So $\beta^{p^d} = \beta$ for every $\beta$ in $K$, also for $\beta = 0$. In terms of the Frobenius map, $\operatorname{Fr}^d$ is the identity of $K$. If $d \mid n$, then $\operatorname{Fr}^n = (\operatorname{Fr}^d)^{n/d}$ is the identity too. So $\alpha^{p^n} = \alpha$, that is, the class of $F$ in $K$ is $0$, and $g \mid F$.

*Each irreducible factor of F has degree dividing n.* Let $g$ be a monic irreducible factor of $F$ of degree $d$, and let $K$ and $\alpha$ be as before. Then $\alpha^{p^n} = \alpha$. The map $\operatorname{Fr}^n$ is a ring homomorphism (@prop:idom-frobenius-hom), and it fixes each $c$ in $\mathbb{F}_p$, since $c^p = c$ (@cor:idom-fermat). It also fixes $\alpha$, so it fixes every $c_0 + c_1 \alpha + \dots + c_{d-1}\alpha^{d-1}$. So $\operatorname{Fr}^n$ is the identity of $K$, and so is $\operatorname{Fr}^d$. Divide: $n = qd + r$ with $0 \leq r < d$. Then $\operatorname{Fr}^r = \operatorname{Fr}^n \circ (\operatorname{Fr}^d)^{-q}$ is the identity too, so all $p^d$ elements of $K$ are roots of $x^{p^r} - x$. If $r \geq 1$, this polynomial has degree $p^r < p^d$, and it has at most $p^r$ roots (@thm:pring-roots). So $r = 0$, and $d \mid n$.

The polynomial $F$ is monic, so it is the product of its monic irreducible factors (@prop:minp-unique-factorization). By the three steps, these are exactly the monic irreducible $g$ of degree dividing $n$, each once.
:::

For $p = 2$ and $n = 3$ the proposition says
$$ x^8 - x = x (x + 1)(x^3 + x + 1)(x^3 + x^2 + 1) , $$
and indeed the degrees add up to $1 + 1 + 3 + 3 = 8$. The irreducible quadratic $x^2 + x + 1$ does not appear, since $2 \nmid 3$.

## Gauss's formula

::: theorem thm:irrt-count (Gauss's count of irreducible polynomials)
For every prime $p$ and every $n \geq 1$,
$$ \sum_{d \mid n} d \, N_p(d) = p^n . $$
:::

::: proof
Compare the degrees of the two sides of @prop:irrt-frobenius-product. The left side has degree $p^n$. On the right, each divisor $d$ of $n$ contributes $N_p(d)$ factors of degree $d$.
:::

The identity determines $N_p(n)$ from the values at the proper divisors of $n$, so it gives a recursion. It is **Gauss's formula**. Some cases:

- $N_p(1) = p$, the polynomials $x - c$;
- $N_p(2) = (p^2 - p)/2$;
- $N_p(\ell) = (p^\ell - p)/\ell$ for a prime $\ell$, since the divisors of $\ell$ are $1$ and $\ell$;
- $N_p(4) = (p^4 - p^2)/4$, since $p^4 = N_p(1) + 2N_p(2) + 4N_p(4)$ and $N_p(1) + 2N_p(2) = p^2$.

The third line contains Fermat's little theorem again: $N_p(\ell)$ is an integer, so $\ell$ divides $p^\ell - p$. Möbius inversion turns the recursion into a closed formula (@exr:irrt-count-formula).

::: corollary cor:irrt-exists (Irreducible polynomials of every degree)
For every prime $p$ and every $n \geq 1$,
$$ \frac{p^n - p^{\lfloor n/2 \rfloor + 1}}{n} < N_p(n) \leq \frac{p^n}{n} . $$
In particular $N_p(n) \geq 1$, and there is a field with $p^n$ elements.
:::

::: proof
The upper bound holds since every term of the sum in @thm:irrt-count is at least $0$. Every proper divisor $d$ of $n$ is at most $m = \lfloor n/2 \rfloor$, and $d N_p(d) \leq p^d$ by the upper bound for $d$. So
$$ p^n - n N_p(n) = \sum_{d \mid n,\, d < n} d \, N_p(d) \leq \sum_{d=1}^{m} p^d = \frac{p^{m+1} - p}{p - 1} < p^{m + 1} . $$
This is the lower bound. Since $m + 1 \leq n$, the lower bound is at least $0$, so $N_p(n) \geq 1$. For an irreducible $g$ of degree $n$, the field $\mathbb{F}_p[x]/(g)$ has $p^n$ elements.
:::

So almost exactly a fraction $1/n$ of the monic polynomials of degree $n$ is irreducible. @fig:irrt-count compares $N_2(n)$ with $2^n/n$. There is a likeness with the prime numbers. A number with $n$ digits is prime with chance about $1/(n \ln 10)$, by the prime number theorem, and a polynomial of degree $n$ is irreducible with chance about $1/n$. For polynomials the error term is small and easy to prove.

::: figure fig:irrt-count {fig=a4-irrt-count width=0.9}
The number $N_2(n)$ of monic irreducible polynomials of degree $n$ over $\mathbb{F}_2$ for $n = 1, \dots, 12$, as dots, beside the curve $2^n/n$, on a logarithmic scale. The values are $2, 1, 2, 3, 6, 9, 18, 30, 56, 99, 186, 335$. From $n = 5$ on, the dots are hard to tell from the curve.
:::

## Counting by search

A program can count the irreducible polynomials by testing each monic polynomial with @alg:irrt-finite-field. This is slow, since it tests $p^n$ polynomials, but it is independent of the theory, and it checks the formula.

::: algorithm alg:irrt-count (Count of the monic irreducibles of degree n)
1. set $N = 0$
2. for each of the $p^n$ monic $f$ of degree $n$ over $\mathbb{F}_p$
3. | if $f$ is irreducible by @alg:irrt-finite-field, add 1 to $N$
4. return $N$
:::

```go file=examples/A4/irreducible/irreducible.go region=count
// CountIrreducible returns the number of monic irreducible polynomials of
// degree n over F_p, by testing each of the p^n monic polynomials.
func CountIrreducible(p, n int) int {
    count := 0
    for _, f := range Monics(p, n) {
        if IsIrreducibleFp(f) {
            count++
        }
    }
    return count
}

// GaussCount returns the same number by Gauss's formula, in the form
// p^n = sum of d N(d) over the divisors d of n: N(n) is p^n minus the
// terms of the proper divisors, divided by n.
func GaussCount(p, n int) int {
    pw := func(k int) int {
        r := 1
        for i := 0; i < k; i++ {
            r *= p
        }
        return r
    }
    s := pw(n)
    for d := 1; d < n; d++ {
        if n%d == 0 {
            s -= d * GaussCount(p, d)
        }
    }
    return s / n
}
```

The tests of the package compare the two functions for $p = 2$ and $n \leq 10$, for $p = 3$ and $n \leq 6$, for $p = 5$ and $n \leq 4$, and for $p = 7$ and $n \leq 3$. They agree in every case. For example, there are $N_3(3) = (27 - 3)/3 = 8$ monic irreducible cubics over $\mathbb{F}_3$.

::: check chk:irrt-finite-fields
1. Compute $N_3(2)$ and $N_5(2)$, and list the monic irreducible quadratics over $\mathbb{F}_3$.
2. Compute $N_2(6)$ from the formula.
3. Factor $x^4 - x$ over $\mathbb{F}_2$, and check @prop:irrt-frobenius-product for $n = 2$.
4. Why is $x^9 - x$ over $\mathbb{F}_3$ not divisible by $x^3 - x + 1$?
:::
