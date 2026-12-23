---
title: Factoring by computer
---

The proof of @thm:lhen-factorization fixes one digit in each step. A computer can double the number of digits in each step, if it lifts the relation $ag + bh = 1$ too.

::: algorithm alg:lhen-lift (Lifting a factorization with doubled precision)
Input: $f \in \mathbb{Z}[x]$, a prime $p$, polynomials $g, h$ that are coprime modulo $p$ with $g$ monic, $f \equiv gh \pmod p$ and $\deg h \leq \deg f - \deg g$, and $n \geq 1$. Output: the lifts $g, h$ of @thm:lhen-factorization modulo $p^n$.

1. Find $a, b$ with $ag + bh \equiv 1 \pmod p$ by Euclid's algorithm. Put $c = p$.
2. If $p^n$ divides $c$, go to step 4. Otherwise work modulo $c^2$: put $r = f - gh$ and divide $br = sg + u$ with $\deg u < \deg g$. Replace $g$ by $g + u$ and $h$ by $h + ar + sh$.
3. With the new $g, h$ put $\varepsilon = ag + bh - 1$ and divide $b\varepsilon = sg + u$. Replace $b$ by $b - u$ and $a$ by $a - a\varepsilon - sh$. Replace $c$ by $c^2$ and go to step 2.
4. Return $g, h$ modulo $p^n$.

```go file=examples/T5/hensel/hensel.go region=lift
// Lift takes f = g h modulo the prime p with g monic and g, h coprime, and
// returns the lifted factors modulo p^n.
func Lift(f, g, h Poly, p int64, n int) (Poly, Poly) {
    q := big.NewInt(p)
    _, a, b := GCD(g, h, q) // a g + b h = 1 modulo p
    for e := 1; e < n; e *= 2 {
        q = new(big.Int).Mul(q, q)
        r := f.Add(g.Mul(h), -1)
        s, u := b.Mul(r).DivMod(g, q)
        g, h = g.Add(u, 1).Mod(q), h.Add(a.Mul(r), 1).Add(s.Mul(h), 1).Mod(q)
        d := a.Mul(g).Add(b.Mul(h), 1).Add(New(1), -1)
        s, u = b.Mul(d).DivMod(g, q)
        a, b = a.Add(a.Mul(d), -1).Add(s.Mul(h), -1).Mod(q), b.Add(u, -1).Mod(q)
    }
    q = new(big.Int).Exp(big.NewInt(p), big.NewInt(int64(n)), nil)
    return g.Mod(q), h.Mod(q)
}
```
:::

Why is step 2 right modulo $c^2$? The polynomial $r$ is divisible by $c$, and so are $u$ and $s$, because $g$ is monic. By @eq:lhen-step the new product is
$$ (g + u)(h + ar + sh) = gh + (ag + bh)r + u(ar + sh) \equiv gh + r = f \pmod{c^2} . $$
In step 3 the new relation is
$$ (a - a\varepsilon - sh)g + (b - u)h = (1 + \varepsilon) - \varepsilon(ag + bh) = 1 - \varepsilon^2 \equiv 1 \pmod{c^2} . $$ {#eq:lhen-bezout-step}
Here we used $sg + u = b\varepsilon$. So $n$ digits need about $\log_2 n$ steps.

## From the p-adic integers to the integers

Let $f \in \mathbb{Z}[x]$ be monic without a multiple factor. We want its factors over $\mathbb{Z}$. By Gauss's lemma (@thm:pring-gauss-lemma) they are the monic factors over $\mathbb{Q}$. Choose a prime $p$ such that $\bar f \in \mathbb{F}_p[x]$ has no multiple factor, factor $\bar f$, and lift. Every prime that does not divide the discriminant of $f$ is good. This gives
$$ f = g_1g_2 \cdots g_r \qquad \text{in } \mathbb{Z}_p[x] , $$ {#eq:lhen-local-factors}
where each $g_i$ is irreducible. By unique factorization in $\mathbb{Q}_p[x]$, each monic factor over $\mathbb{Z}$ is the product of some of the $g_i$. We know the $g_i$ modulo $p^n$. When is this enough to know an integer coefficient?

::: lemma lem:lhen-coefficient-bound (Size of the coefficients of a factor) {lean="none: the proof needs bounds for the roots of a polynomial, which this library has not stated yet"}
Let $f(x) = x^d + a_{d - 1}x^{d - 1} + \dots + a_0 \in \mathbb{Z}[x]$ and $M = \max \lvert a_i \rvert$. Then each coefficient of each monic factor of $f$ over $\mathbb{Z}$ has absolute value less than $(M + 2)^d$, if the factor has degree at least $1$.
:::

::: proof
Let $z \in \mathbb{C}$ be a root of $f$. Then $\lvert z \rvert < M + 1$. For $\lvert z \rvert \leq 1$ and $M \geq 1$ this holds, and for $M = 0$ the only root is $0$. If $\lvert z \rvert > 1$, then
$$ \lvert z \rvert^d \leq M(1 + \lvert z \rvert + \dots + \lvert z \rvert^{d - 1}) = M\,\frac{\lvert z \rvert^d - 1}{\lvert z \rvert - 1} < \frac{M\lvert z \rvert^d}{\lvert z \rvert - 1} , $$
so $\lvert z \rvert - 1 < M$. A monic factor $\prod_{i = 1}^m(x - z_i)$ has the coefficients $\pm s_j$, with the elementary symmetric functions $s_j$ of the $z_i$. We have $\lvert s_j \rvert \leq \binom mj(M + 1)^j$. The sum of these numbers over $j$ is $(M + 2)^m$, and for $m \geq 1$ it has more than one positive term.
:::

If $p^n > 2(M + 2)^d$, then an integer coefficient is the only representative of its class between $-p^n/2$ and $p^n/2$. So we try the products of the lifted factors, first of one, then of two, and so on. We reduce each product to this range and test if it divides $f$ over $\mathbb{Z}$.

::: algorithm alg:lhen-factor (Factors over $\mathbb{Z}$)
Input: a monic $f \in \mathbb{Z}[x]$ whose reduction modulo $p$ has no multiple factor, and the lifts of its irreducible factors modulo $p$ to factors modulo $q = p^n > 2(M + 2)^d$. Output: the irreducible factors of $f$ over $\mathbb{Z}$.

```go file=examples/T5/hensel/hensel.go region=recombine
// Recombine returns the irreducible monic factors over Z of the monic f. The
// list fs holds its factors modulo q, and q is larger than twice each
// coefficient of a factor over Z.
func Recombine(f Poly, fs []Poly, q *big.Int) (out []Poly) {
    for size := 1; 2*size <= len(fs); {
        g, rest := pick(f, fs, size, New(1), nil, q)
        if g == nil {
            size++
            continue
        }
        out, fs = append(out, g), rest
        f, _ = f.DivMod(g, nil)
    }
    return append(out, f)
}

// pick looks for size factors from fs whose product with g divides f over Z.
func pick(f Poly, fs []Poly, size int, g Poly, skipped []Poly, q *big.Int) (Poly, []Poly) {
    if size == 0 {
        g = g.Centered(q)
        if _, r := f.DivMod(g, nil); len(r) > 0 {
            return nil, nil
        }
        return g, append(append([]Poly{}, skipped...), fs...)
    }
    for i := 0; i+size <= len(fs); i++ {
        left := append(append([]Poly{}, skipped...), fs[:i]...)
        if d, rest := pick(f, fs[i+1:], size-1, g.Mul(fs[i]).Mod(q), left, q); d != nil {
            return d, rest
        }
    }
    return nil, nil
}
```
:::

::: example ex:lhen-recombine (Three factors modulo 5, two over $\mathbb{Z}$)
Let $f(x) = x^6 - x^5 + 2x^4 + x^2 - x + 2$. Modulo $5$ it is the product of $x^2 + 2$, $x^2 + 3$ and $x^2 - x + 2$, and all three are irreducible. Here $M = 2$ and $2 \cdot 4^6 = 8192$, so we lift to $5^6 = 15625$ and get
$$ x^2 - 1068 , \qquad x^2 + 1068 , \qquad x^2 - x + 2 . $$
The first two do not divide $f$, since $1068$ does not divide the constant term $2$. The third does. For the rest $x^4 + 1$ the two other factors have been tried, so $x^4 + 1$ is irreducible over $\mathbb{Z}$, and $f(x) = (x^4 + 1)(x^2 - x + 2)$. The number $1068$ is a square root of $-1$ modulo $5^6$ (@fig:lhen-recombine).
:::

::: figure fig:lhen-recombine {fig=t5-lhen-recombine width=0.95}
The factors of $x^6 - x^5 + 2x^4 + x^2 - x + 2$. Top: the irreducible factors modulo $5$. Middle: their lifts modulo $5^6$ with coefficients of least size. Bottom: the irreducible factors over $\mathbb{Z}$, each a product of lifted factors.
:::

The number of products to test can grow like $2^r$. The polynomial $x^4 + 1$ is irreducible over $\mathbb{Z}$, but it has at least two factors modulo every prime (@exr:lhen-quartic-every-prime). For each $s \geq 2$ there are irreducible polynomials of degree $2^s$ whose factors modulo every prime have degree at most $2$. An example is the minimal polynomial of a sum of the square roots of $s$ different primes. For them the search is slow. The method of Lenstra, Lenstra and Lovász finds the right products with short vectors of a lattice in polynomial time [@lenstralenstralovasz1982].

::: pitfall pit:lhen-precision (Enough digits for a proof)
A product that divides $f$ over $\mathbb{Z}$ is a factor, with any precision. But the claim that $f$ is irreducible rests on the bound. With $5^1$ instead of $5^6$ the candidate for a factor $x^2 - 6$ would be $x^2 - 1$, and we would miss a true factor.
:::

::: check chk:lhen-computing
1. How many steps does @alg:lhen-lift need for $n = 1000$? How many does the proof of @thm:lhen-factorization need with $c = p$?
2. A monic polynomial of degree $5$ over $\mathbb{Z}$ is the product of irreducible factors of degrees $2$ and $3$ modulo $3$, and of irreducible factors of degrees $1$ and $4$ modulo $7$. Both reductions have no multiple factor. What follows over $\mathbb{Z}$?
3. Find the factors of $x^4 + 4$ modulo $5$, and combine them to the factors over $\mathbb{Z}$.
:::
