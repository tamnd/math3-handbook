---
title: Computing at several places
---

## A number near given numbers

The proof of @thm:labs-weak-approximation is an algorithm, but it gives long fractions. For $\mathbb{Q}$ the method of @ex:labs-2657 is better. We are given different primes $p_i$, rational numbers $a_i$, integers $k_i \geq 1$, a rational number $a$ and $\varepsilon > 0$. We want $x \in \mathbb{Q}$ with
$$ \lvert x - a_i \rvert_{p_i} \leq p_i^{-k_i} \quad \text{for all } i , \qquad \lvert x - a \rvert_\infty \leq \varepsilon . $$ {#eq:labs-task}

1. *Clear the denominators.* Let $d$ be the product of the powers of the $p_i$ in the denominators of the $a_i$. Then $da_i$ is integral at $p_i$. We look for $y = dx$ with $\lvert y - da_i \rvert_{p_i} \leq p_i^{-e_i}$, where $e_i = k_i + v_{p_i}(d)$.
2. *Solve the congruences.* Let $M = \prod_i p_i^{e_i}$. The Chinese remainder theorem gives $n$ with $n \equiv da_i \pmod{p_i^{e_i}}$ for all $i$.
3. *Choose a denominator.* Let $e = 1 + jM$ with $j \geq \frac{1}{2\varepsilon d}$. If $l \equiv n \pmod M$, then $y = \frac le$ satisfies all conditions at the primes, because $e \equiv 1 \pmod M$.
4. *Go near $a$.* These fractions have the distance $\frac Me < 2\varepsilon d$ from one to the next. The one nearest to $da$ is at most $\varepsilon d$ away, and $x = \frac yd$ is at most $\varepsilon$ away from $a$.

::: algorithm alg:labs-approximate (Approximation at several places of $\mathbb{Q}$)
Input: conditions $(p_i, a_i, k_i)$ with different primes $p_i$ and $k_i \geq 1$, a target $a$ and $\varepsilon > 0$. Output: a rational number $x$ with @eq:labs-task.

```go file=examples/T5/places/places.go region=approximate
// Cond asks for |x - A|_P <= P^-K with a prime P and K >= 1.
type Cond struct {
    P int64
    A *big.Rat
    K int
}

// Approximate returns a rational number x that satisfies all conditions, for
// different primes, and |x - a| <= eps on the real line, for eps > 0.
func Approximate(conds []Cond, a, eps *big.Rat) *big.Rat {
    d := big.NewInt(1) // d times each c.A has no c.P in the denominator
    for _, c := range conds {
        d.Mul(d, pow(c.P, order(c.A.Denom(), c.P)))
    }
    dr := new(big.Rat).SetInt(d)
    n, m := big.NewInt(0), big.NewInt(1) // d*x = n mod m is the congruence so far
    for _, c := range conds {
        q := pow(c.P, c.K+order(d, c.P))
        y := new(big.Rat).Mul(dr, c.A)
        u := new(big.Int).Sub(new(big.Int).Mul(y.Num(), inverse(y.Denom(), q)), n)
        u.Mod(u.Mul(u, inverse(m, q)), q)
        n.Add(n, u.Mul(u, m))
        m.Mul(m, q)
    }
    // the fractions l/e with l = n mod m have the distance m/e <= 2*eps*d
    half := new(big.Rat).Quo(big.NewRat(1, 2), new(big.Rat).Mul(eps, dr))
    e := ceil(half)
    e.Add(e.Mul(e, m), big.NewInt(1)) // e = 1 mod m
    w := new(big.Rat).Mul(new(big.Rat).Mul(a, dr), new(big.Rat).SetInt(e))
    w.Quo(w.Sub(w, new(big.Rat).SetInt(n)), new(big.Rat).SetInt(m))
    l := nearest(w)
    l.Add(l.Mul(l, m), n)
    return new(big.Rat).SetFrac(l, e.Mul(e, d))
}
```
:::

The function `order` returns the exponent of a prime in an integer, `inverse` an inverse modulo $q$, and `nearest` the nearest integer.

::: example ex:labs-approximate (A smaller denominator)
For the conditions in @eq:labs-three-wishes we have $d = 1$, $M = 72$, $n = 65$ and $\varepsilon = \frac{1}{100}$. So $j = 50$ and $e = 1 + 50 \cdot 72 = 3601$. We need $l \equiv 65 \pmod{72}$ near $1800.5$, and $l = 65 + 24 \cdot 72 = 1793$. The answer is $\frac{1793}{3601} = 0.4979\dots$, and it is shorter than $\frac{2657}{5329}$.
:::

The denominator is about $\frac{M}{2\varepsilon}$. So each digit of accuracy costs one digit in the answer, at each place. T8 asks for the smallest possible solution.

## The orders of a function

For $\frac gh \in \mathbb{F}_p(t)$ we divide $g$ and $h$ by all monic polynomials of degree $1$, then of degree $2$, and so on, as often as possible. If a polynomial $q$ divides, it is irreducible, because all its factors of smaller degree have been taken out before. When $2d$ is larger than the degree of the rest, the rest is constant or irreducible.

::: algorithm alg:labs-orders (Orders of a rational function)
Input: nonzero polynomials $g, h$ over $\mathbb{F}_p$. Output: the places where $\frac gh$ has an order different from $0$, with their degrees and the orders. The program below factors one polynomial. We use it for $g$ and for $h$. The order at $P$ is the exponent of $P$ in $g$ minus its exponent in $h$, and the order at $\infty$ is $\deg h - \deg g$.

```go file=examples/T5/places/places.go region=orders
// Place is a place of F_p(t) with the order of a function there. The place at
// infinity has P = nil and the degree 1.
type Place struct {
    P        Poly
    Deg, Ord int
}

// Factor returns the monic irreducible factors of g != 0 with their exponents.
func Factor(g Poly, p int) []Place {
    var places []Place
    for d := 1; 2*d < len(g); d++ { // while 2d <= deg g
        for k := 0; ; k++ {
            q := monic(d, k, p)
            if q == nil {
                break
            }
            n := 0
            for quo, r := divmod(g, q, p); len(r) == 0; quo, r = divmod(g, q, p) {
                g, n = quo, n+1
            }
            if n > 0 {
                places = append(places, Place{q, d, n})
            }
        }
    }
    if len(g) > 1 { // no factor of degree <= deg(g)/2 is left
        c := inverseMod(g[len(g)-1], p)
        places = append(places, Place{Mul(g, Poly{c}, p), len(g) - 1, 1})
    }
    return places
}
```
:::

The function `monic` lists the monic polynomials of degree $d$, and `divmod` divides with remainder. The time grows like $p^{n/2}$ for degree $n$, so this is a method for small examples. The test takes $200$ random functions over $\mathbb{F}_2$, $\mathbb{F}_3$, $\mathbb{F}_5$ and $\mathbb{F}_7$ and checks that the orders, with the degrees as weights, add up to $0$.

::: check chk:labs-computing
1. Why does the third step fail if $e$ is only prime to $M$, and not $1$ modulo $M$?
2. Use the four steps for $\lvert x - 1 \rvert_3 \leq \frac13$ and $\lvert x - 10 \rvert_\infty \leq \frac12$.
3. Why does @alg:labs-orders not test whether the polynomial $q$ is irreducible?
:::
