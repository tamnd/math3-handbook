---
title: The algebraic closure of a finite field
---

Chapter 5 built one field $\mathbb{F}_{p^n}$ for each $n$, and found its subfields. This section puts all of them in one field, the union of a tower. Its automorphisms form the first infinite Galois group of the chapter.

## A tower of finite fields

By @thm:ffld-subfields, $\mathbb{F}_{p^m}$ sits inside $\mathbb{F}_{p^n}$ exactly when $m$ divides $n$. The numbers $1!, 2!, 3!, \dots$ each divide the next, and every $d$ divides $n!$ once $n \geq d$. So a chain of fields of sizes $p^{n!}$ reaches every degree.

Let $K_1 = \mathbb{F}_p$, and for $n \geq 2$ let $K_n$ be a splitting field of $x^{p^{n!}} - x$ over $K_{n-1}$. Each element of $K_{n-1}$ satisfies $a^{p^{(n-1)!}} = a$. Applying this $n$ times gives $a^{p^{n!}} = a$, so $K_{n-1}$ lies among the roots. Then $K_n$ is generated over $\mathbb{F}_p$ by the roots, and @thm:ffld-existence says that $K_n$ has exactly $p^{n!}$ elements.

The fields $K_1 \subseteq K_2 \subseteq \cdots$ form a chain. Their union $\Omega$ is a field: two elements lie in a common $K_n$, and their sum, product and quotient are computed there.

::: proposition prop:igal-closure-fp (The algebraic closure of a finite field) {lean="none: the statement is about the union of a chosen tower of finite fields, which is left to a later pass"}
Let $\Omega = \bigcup_n K_n$ as above.

1. For each $d \geq 1$, $\Omega$ has exactly one subfield with $p^d$ elements, the set $\{a \in \Omega : a^{p^d} = a\}$. Call it $\mathbb{F}_{p^d}$.
2. Each element of $\Omega$ lies in some $\mathbb{F}_{p^d}$, and $\mathbb{F}_{p^m} \subseteq \mathbb{F}_{p^d}$ exactly when $m \mid d$.
3. Each polynomial of degree at least 1 with coefficients in $\Omega$ has a root in $\Omega$.
:::

::: proof
1. Take $n \geq d$, so that $d \mid n!$. By @thm:ffld-subfields, $K_n$ has a subfield with $p^d$ elements, namely the roots of $x^{p^d} - x$ in $K_n$. Each element $a$ of a subfield with $p^d$ elements satisfies $a^{p^d} = a$, by Lagrange's theorem in its unit group. That polynomial has at most $p^d$ roots in $\Omega$, so every subfield of $\Omega$ with $p^d$ elements is this set of roots.

2. An element of $\Omega$ lies in some $K_n = \mathbb{F}_{p^{n!}}$. If $\mathbb{F}_{p^m} \subseteq \mathbb{F}_{p^d}$, then $m \mid d$ by @thm:ffld-subfields. If $m \mid d$, each root of $x^{p^m} - x$ is a root of $x^{p^d} - x$.

3. The coefficients of $f$ lie in some $K_n$. Let $g$ be an irreducible factor of $f$ over $K_n$, of degree $e$, and let $\alpha$ be a root of $g$ in an extension of $K_n$. Then $K_n(\alpha)$ has $p^N$ elements with $N = n!\,e$. So it is a splitting field of $x^{p^N} - x$ over $K_n$, by the argument above. The subfield $\mathbb{F}_{p^N}$ of $\Omega$ contains $K_n$, since $n! \mid N$, and it is also such a splitting field. By @thm:splf-uniqueness there is an isomorphism $K_n(\alpha) \to \mathbb{F}_{p^N}$ that fixes $K_n$. It sends $\alpha$ to a root of $g$, and so of $f$, in $\Omega$.
:::

Part 3 says that $\Omega$ is algebraically closed, and every element of $\Omega$ is algebraic over $\mathbb{F}_p$. Such a field is an [[algebraic-closure|algebraic closure]] of $\mathbb{F}_p$, and any two are isomorphic over $\mathbb{F}_p$ (@thm:aclo-uniqueness). Here we built one by hand, and we write $\overline{\mathbb{F}}_p$ for $\Omega$ from now on. @fig:igal-opening draws a finite piece of its lattice of subfields.

Counting gives a check on part 2. Let $N_d$ be the number of monic irreducible polynomials of degree $d$ over $\mathbb{F}_p$. By @thm:ffld-factor-xq, $x^{p^n} - x$ is the product of those with $d \mid n$. Comparing degrees,
$$ \sum_{d \mid n} d\, N_d = p^n . $$
For $p = 2$ the numbers $N_1, \dots, N_6$ are $2, 1, 2, 3, 6, 9$. For $n = 6$ the sum is $1 \cdot 2 + 2 \cdot 1 + 3 \cdot 2 + 6 \cdot 9 = 64 = 2^6$. Each irreducible of degree $d$ has its $d$ roots in $\mathbb{F}_{p^d}$ and in no smaller field. The function `CountIrreducible` computes $N_d$ by Möbius inversion, and the test checks it against a direct count.

```go file=examples/A5/profinite/profinite.go region=count
// Mobius returns the Mobius function of n >= 1.
func Mobius(n int) int {
    mu := 1
    for l := 2; l*l <= n; l++ {
        if n%l == 0 {
            n /= l
            if n%l == 0 {
                return 0
            }
            mu = -mu
        }
    }
    if n > 1 {
        mu = -mu
    }
    return mu
}

func ipow(b, e int) int {
    r := 1
    for ; e > 0; e-- {
        r *= b
    }
    return r
}

// CountIrreducible returns the number of monic irreducible polynomials of
// degree n over F_p, (1/n) sum over d | n of mu(d) p^(n/d).
func CountIrreducible(p, n int) int {
    s := 0
    for d := 1; d <= n; d++ {
        if n%d == 0 {
            s += Mobius(d) * ipow(p, n/d)
        }
    }
    return s / n
}

// BruteIrreducible counts the monic irreducible polynomials of degree n over
// F_p by striking out every product of two monic polynomials of lower degree.
// A monic polynomial of degree d is coded as the integer p^d + sum c_i p^i.
func BruteIrreducible(p, n int) int {
    reducible := map[int]bool{}
    for d := 1; 2*d <= n; d++ {
        for f := ipow(p, d); f < 2*ipow(p, d) && f < ipow(p, d+1); f++ {
            for g := ipow(p, n-d); g < ipow(p, n-d+1); g++ {
                if g/ipow(p, n-d) != 1 {
                    continue
                }
                reducible[code(mul(poly(f, p), poly(g, p), p), p)] = true
            }
        }
    }
    return ipow(p, n) - len(reducible)
}

// poly decodes an integer into its coefficients, the constant term first.
func poly(c, p int) []int {
    var f []int
    for ; c > 0; c /= p {
        f = append(f, c%p)
    }
    return f
}

func code(f []int, p int) int {
    c := 0
    for i := len(f) - 1; i >= 0; i-- {
        c = c*p + f[i]
    }
    return c
}
```

## Automorphisms as compatible families

Let $G = \operatorname{Aut}(\overline{\mathbb{F}}_p/\mathbb{F}_p)$. The Frobenius map $\operatorname{Fr}(a) = a^p$ is an automorphism of $\overline{\mathbb{F}}_p$. It is one to one, and it maps each $\mathbb{F}_{p^n}$ onto itself by @thm:ffld-galois-cyclic, so it is onto. Each $\sigma \in G$ maps the roots of $x^{p^n} - x$ to roots, so it maps $\mathbb{F}_{p^n}$ onto itself. By @thm:ffld-galois-cyclic, the restriction of $\sigma$ to $\mathbb{F}_{p^n}$ is $\operatorname{Fr}^{a}$ for exactly one $a \in \mathbb{Z}/n$. Call it $a_n(\sigma)$.

::: definition def:igal-zhat (Profinite integers)
A compatible family is a sequence $(a_n)_{n \geq 1}$ with $a_n \in \mathbb{Z}/n$ and $a_n \equiv a_m \pmod m$ whenever $m \mid n$. The **profinite integers** $\widehat{\mathbb{Z}}$ are the compatible families, added and multiplied level by level.
:::

::: lean def:igal-zhat
:::

The integer $k$ gives the family $(k \bmod n)_n$, and different integers give different families, so $\mathbb{Z} \subseteq \widehat{\mathbb{Z}}$. @sec:igal-limits shows that $\widehat{\mathbb{Z}}$ has many more elements.

::: theorem thm:igal-galois-fp (The Galois group of the algebraic closure of a finite field) {lean="none: Mathlib has no isomorphism from the Galois group of the algebraic closure of a finite field to the profinite integers"}
The map $\sigma \mapsto (a_n(\sigma))_{n \geq 1}$ is an isomorphism of groups
$$ \operatorname{Aut}(\overline{\mathbb{F}}_p/\mathbb{F}_p) \to \widehat{\mathbb{Z}} , $$
with addition on the right. It sends $\operatorname{Fr}^k$ to the family of the integer $k$.
:::

::: proof
Compatible: let $m \mid n$, so $\mathbb{F}_{p^m} \subseteq \mathbb{F}_{p^n}$. On $\mathbb{F}_{p^m}$ the map $\operatorname{Fr}^m$ is the identity, so $\operatorname{Fr}^{a_n}$ restricts to $\operatorname{Fr}^{a_n \bmod m}$. Thus $a_m = a_n \bmod m$.

Homomorphism: on $\mathbb{F}_{p^n}$, $\sigma\tau$ is $\operatorname{Fr}^{a_n(\sigma)}\operatorname{Fr}^{a_n(\tau)} = \operatorname{Fr}^{a_n(\sigma) + a_n(\tau)}$. One to one: if every $a_n(\sigma)$ is 0, then $\sigma$ fixes every $\mathbb{F}_{p^n}$, and these cover $\overline{\mathbb{F}}_p$.

Onto: let $(a_n)$ be compatible. For $x \in \mathbb{F}_{p^n}$ put $\sigma(x) = \operatorname{Fr}^{a_n}(x)$. If also $x \in \mathbb{F}_{p^{n'}}$, then both values equal $\operatorname{Fr}^{a_{nn'}}(x)$, since $a_{nn'} \equiv a_n \pmod n$ and $\operatorname{Fr}^n$ fixes $\mathbb{F}_{p^n}$. So $\sigma$ is well defined. Any two elements lie in a common $\mathbb{F}_{p^n}$, where $\sigma$ is a field automorphism. So $\sigma$ is a homomorphism, and the family $(-a_n)$ gives its inverse.

Finally $\operatorname{Fr}^k$ is $\operatorname{Fr}^{k \bmod n}$ on $\mathbb{F}_{p^n}$.
:::

So $\operatorname{Aut}(\overline{\mathbb{F}}_p/\mathbb{F}_p) \cong \widehat{\mathbb{Z}}$, with the Frobenius as the family $(1, 1, 1, \dots)$. In Chapter 5 every automorphism of $\mathbb{F}_{p^n}$ was a power of the Frobenius. On the whole tower this fails.

```go file=examples/A5/profinite/profinite.go region=compat
// A Family gives one residue a(n) in 0..n-1 for each level n >= 1.
type Family func(n int) int

// Compatible reports whether a(n) = a(m) mod m for all m | n <= N, the
// condition for the levels 1..N of a family to come from the inverse limit.
func Compatible(a Family, N int) bool {
    for n := 1; n <= N; n++ {
        for m := 1; m <= n; m++ {
            if n%m == 0 && Mod(a(n), m) != a(m) {
                return false
            }
        }
    }
    return true
}

// Power returns the family of the integer k, the residues k mod n. It is the
// family of the k-th power of the Frobenius in the Galois group of the
// algebraic closure of F_p.
func Power(k int) Family {
    return func(n int) int { return Mod(k, n) }
}

// TwoPart splits n = 2^e m with m odd, and returns 2^e and m.
func TwoPart(n int) (int, int) {
    t := 1
    for n%2 == 0 {
        n /= 2
        t *= 2
    }
    return t, n
}

// CRT returns the x in 0..m1*m2-1 with x = r1 mod m1 and x = r2 mod m2,
// for coprime m1 and m2.
func CRT(r1, m1, r2, m2 int) int {
    for x := Mod(r1, m1); x < m1*m2; x += m1 {
        if Mod(x, m2) == Mod(r2, m2) {
            return x
        }
    }
    panic("profinite: moduli not coprime")
}

// Odd is the family e with e(n) = 0 modulo the 2-part of n and e(n) = 1
// modulo the odd part. It is compatible, and it is not the family of any
// integer k: k would be divisible by every power of 2 and also 1 mod 3.
func Odd(n int) int {
    t, m := TwoPart(n)
    return CRT(0, t, 1, m)
}
```

::: example ex:igal-not-power (An automorphism that is not a power of the Frobenius)
Write $n = 2^j m$ with $m$ odd. By the Chinese remainder theorem (@cor:rcrt-f1) there is one $e_n \in \mathbb{Z}/n$ with
$$ e_n \equiv 0 \pmod{2^j}, \qquad e_n \equiv 1 \pmod m . $$
For $n = 1, \dots, 12$ the values are $0, 0, 1, 0, 1, 4, 1, 0, 1, 6, 1, 4$. For example $e_{12} = 4$, since $4 \equiv 0 \pmod 4$ and $4 \equiv 1 \pmod 3$.

The family is compatible. If $m' \mid n$, then the 2-part of $m'$ divides $2^j$ and its odd part divides $m$, so $e_n$ reduces to $e_{m'}$. For instance $e_{12} = 4$ reduces to $e_6 = 4$, $e_4 = 0$ and $e_3 = 1$.

It is not the family of an integer $k$. Such a $k$ would be divisible by $2^j$ for every $j$, so $k = 0$, and also $k \equiv 1 \pmod 3$. Let $\sigma_e$ be the automorphism with family $e$ (@thm:igal-galois-fp). It is the identity on each $\mathbb{F}_{p^{2^j}}$, and it is $\operatorname{Fr}$ on each $\mathbb{F}_{p^m}$ with $m$ odd.
:::

On finitely many levels $\sigma_e$ does agree with a power of the Frobenius. The power $k$ must satisfy $k \equiv e_n \pmod n$ at each chosen level $n$, and the Chinese remainder theorem finds one. On the levels 4 and 3 the least such $k$ is 4. On the levels 4, 3 and 5 it is 16, and on 16, 9, 5 and 7 it is 4096. On all the levels from 1 to 15 at once it is 135136, unique modulo their lcm 360360. Each new power of 2 forces $k$ to grow, so no single $k$ serves all levels (@fig:igal-match).

::: figure fig:igal-match {fig=a5-igal-match width=0.95}
The integers $k$ from 0 to 80 that agree with the family $e$ of @ex:igal-not-power at one level: $k \equiv 0 \pmod 4$, $k \equiv 1 \pmod 3$ and $k \equiv 1 \pmod 5$. The powers $\operatorname{Fr}^k$ that agree with $\sigma_e$ on $\mathbb{F}_{p^4}$, $\mathbb{F}_{p^3}$ and $\mathbb{F}_{p^5}$ at once are those with $k = 16$ and $k = 16 + 60 = 76$, and so on.
:::

```go file=examples/A5/profinite/profinite.go region=match
// Match returns the least k >= 0 with k = a(n) mod n for each n in levels,
// and the lcm L of the levels: the integers that agree with a on the levels
// are the k + jL. A power of the Frobenius agrees with a on any finite set
// of levels, and this is why the powers are dense.
func Match(a Family, levels []int) (int, int) {
    k, L := 0, 1
    for _, n := range levels {
        g := Gcd(L, n)
        l := L / g * n
        x := k
        for Mod(x, n) != a(n) {
            x += L
            if x >= l {
                panic("profinite: levels not compatible")
            }
        }
        k, L = x, l
    }
    return k, L
}
```

::: check chk:igal-closure-fp
1. Which of $\mathbb{F}_{p^4}$, $\mathbb{F}_{p^6}$ and $\mathbb{F}_{p^{9}}$ lie inside $\mathbb{F}_{p^{12}}$? Which subfield of $\overline{\mathbb{F}}_p$ is the smallest one that contains both $\mathbb{F}_{p^4}$ and $\mathbb{F}_{p^6}$?
2. Find $e_{20}$ and $e_{24}$ for the family $e$ of @ex:igal-not-power, and check that both reduce to $e_4$.
3. What is the family of $\operatorname{Fr}^{-1}$? Give its terms for $n = 1, \dots, 6$.
:::
