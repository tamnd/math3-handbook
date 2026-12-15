---
title: Some cubic and higher equations
---

The equation $y^2 = x^3 + k$ asks when a square and a cube differ by $k$. For each $k \neq 0$ it has finitely many integer solutions, a theorem of Mordell that is beyond this book. We solve two cases by hand.

## The equation $y^2 = x^3 - 2$

Fermat claimed that $25 + 2 = 27$ is the only case where a square plus 2 is a cube. Euler gave an argument in his Algebra of 1770 [@euler1770]. He factored $y^2 + 2 = (y + \sqrt{-2})(y - \sqrt{-2})$ and treated the factors as if they obeyed unique factorization. They do, but this needs a proof.

The ring $\mathbb{Z}[\sqrt{-2}]$ consists of the numbers $\alpha = a + b\sqrt{-2}$ with integers $a$ and $b$, with the norm $N(\alpha) = a^2 + 2b^2$. The norm is multiplicative, and the units are $\pm 1$, the elements of norm 1. As in $\mathbb{Z}[i]$, there is division with remainder. Write $\alpha / \beta = s + t\sqrt{-2}$ with rational $s, t$, and round both to the nearest integers $m, n$. With $\kappa = m + n\sqrt{-2}$ the remainder $\rho = \alpha - \kappa\beta$ has
$$
N(\rho) \leq \left( \tfrac14 + 2 \cdot \tfrac14 \right) N(\beta) = \tfrac34 N(\beta) .
$$
So the argument of @sec:sqs-gaussian carries over word for word: Euclid's algorithm, Bézout's identity, Euclid's lemma, and unique factorization into primes up to units (@exr:dio-sqrt-minus-two).

::: proposition prop:dio-mordell-minus-two (Fermat, Euler)
The only integer solutions of $y^2 = x^3 - 2$ are $(3, 5)$ and $(3, -5)$.
:::

::: proof
If $y$ is even, then $x$ is even, and $y^2 + 2 \equiv 2 \pmod 4$ while $x^3 \equiv 0 \pmod 8$. So $y$ and $x$ are odd. In $\mathbb{Z}[\sqrt{-2}]$,
$$
(y + \sqrt{-2})(y - \sqrt{-2}) = x^3 .
$$
A common divisor $\delta$ of the two factors divides their difference $2\sqrt{-2} = -(\sqrt{-2})^3$. The element $\sqrt{-2}$ has norm 2, so it is prime. If $\delta$ is not a unit, then $\sqrt{-2}$ divides $y + \sqrt{-2}$, and 2 divides $N(y + \sqrt{-2}) = y^2 + 2$, which is odd. So the factors are coprime. Their product is a cube, so by unique factorization each is a unit times a cube. The units $\pm 1$ are cubes themselves, so
$$
y + \sqrt{-2} = (a + b\sqrt{-2})^3 = (a^3 - 6ab^2) + (3a^2 b - 2b^3)\sqrt{-2} .
$$
Comparing the coefficients of $\sqrt{-2}$ gives $b(3a^2 - 2b^2) = 1$. So $b = \pm 1$ and $3a^2 - 2 = \pm 1$, which forces $b = 1$ and $a = \pm 1$. Then $y = a^3 - 6a = \mp 5$ and $x = 3$.
:::

@fig:dio-mordell shows the curve. Between $x = 2^{1/3}$ and $x = 4$ it passes close to many lattice points but through only two.

::: figure fig:dio-mordell {fig=t1-dio-mordell width=0.45}
The curve $y^2 = x^3 - 2$ with the lattice points nearby. Of these, only $(3, 5)$ and $(3, -5)$ lie on the curve.
:::

## The equation $y^2 = x^3 + 7$

Some cases need only a congruence and a quadratic residue. V. A. Lebesgue proved in 1850, with Gaussian integers, that $x^m = y^2 + 1$ has no solution with $y \neq 0$ [@lebesgue1850]. The next proof uses $y^2 + 1$ in a similar way.

::: proposition prop:dio-lebesgue
The equation $y^2 = x^3 + 7$ has no solution in integers.
:::

::: proof
If $x$ is even, then $y^2 \equiv 7 \pmod 8$, which is impossible. So $x$ is odd. Add 1 to both sides:
$$
y^2 + 1 = x^3 + 8 = (x + 2)(x^2 - 2x + 4) .
$$
The second factor is $(x - 1)^2 + 3$. Since $x$ is odd, $(x - 1)^2 \equiv 0 \pmod 4$, so this factor is positive and $\equiv 3 \pmod 4$. A positive integer that is $3 \pmod 4$ has a prime factor $q \equiv 3 \pmod 4$, since a product of primes that are $1 \pmod 4$ is $1 \pmod 4$. Then $q$ divides $y^2 + 1$, so $-1$ is a square modulo $q$. This contradicts @thm:qres-supplements.
:::

## Searching for points

A computer search finds the small solutions of $y^2 = x^3 + k$, though it cannot prove that there are no more. A cheap filter speeds it up: $x^3 + k$ can only be a square if it is a square modulo small moduli.

::: algorithm alg:dio-search (Integer points of $y^2 = x^3 + k$)
1. given $k$ and a bound $B$
2. for $x = -B, \dots, B$
3. | let $n = x^3 + k$; if $n < 0$, go to the next $x$
4. | if $n$ is not a square modulo 64, 63, 65 or 11, go to the next $x$
5. | if $n = y^2$ with $y = \lfloor \sqrt n \rfloor$, output $(x, \pm y)$
:::

A random integer passes the four tests with probability about $1/120$, so the square root is rarely computed. The Go function `Search` follows the algorithm, and its tests confirm that $y^2 = x^3 - 2$ has only $(3, \pm 5)$ for $|x| \leq 10^4$:

```go file=examples/T1/dio/dio.go region=search
// Search returns the integer points (x, y) of y^2 = x^3 + k with
// |x| <= bound, ordered by x and then by y. A value n = x^3 + k is
// tested for being a square only if it is a square modulo 64, 63, 65
// and 11; most values fail one of these tests and cost no square root.
func Search(k, bound int64) []Point {
    var out []Point
    for x := -bound; x <= bound; x++ {
        n := x*x*x + k
        if n < 0 {
            continue
        }
        ok := true
        for _, m := range filterMods {
            if !squareMod[m][n%m] {
                ok = false
                break
            }
        }
        if !ok {
            continue
        }
        if y := isqrt(n); y*y == n {
            if y > 0 {
                out = append(out, Point{x, -y})
            }
            out = append(out, Point{x, y})
        }
    }
    return out
}
```

Search finds surprises. For $k = 17$ there are eight solutions with $y > 0$, the largest $5234^3 + 17 = 378661^2$.

## Catalan's conjecture

The numbers 8 and 9 are consecutive, and both are powers. In 1844 Catalan stated, without proof, that this happens nowhere else [@catalan1844]. In other words, $x^p - y^q = 1$ has the single solution $3^2 - 2^3 = 1$ in integers $x, y, p, q \geq 2$. Lebesgue's theorem is the case $q = 2$. Preda Mihăilescu proved the conjecture in 2002, using the arithmetic of cyclotomic fields, and the proof appeared in 2004 [@mihailescu2004].

::: check chk:dio-cubic
1. Compute $(1 + \sqrt{-2})^3$ and read off a solution of $y^2 = x^3 - 2$.
2. Show by working modulo 4 that $y^2 = x^3 + 7$ has no solution with $x$ even.
3. Why does a positive integer $\equiv 3 \pmod 4$ have a prime factor $\equiv 3 \pmod 4$?
:::
