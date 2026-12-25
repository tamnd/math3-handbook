---
title: The structure theorem
---

$\mathbb{Z}/12 \cong \mathbb{Z}/4 \times \mathbb{Z}/3$, and each factor has one prime ideal. Every Artinian ring splits in this way. The factors are the local rings of Chapter 2 at the points of the spectrum.

::: theorem thm:nart-structure (Structure theorem for Artinian rings)
Let $A$ be an Artinian ring with maximal ideals $\mathfrak{m}_1, \dots, \mathfrak{m}_r$. Then the natural map
$$ A \longrightarrow A_{\mathfrak{m}_1} \times A_{\mathfrak{m}_2} \times \dots \times A_{\mathfrak{m}_r} $$ {#eq:nart-structure}
is an isomorphism, and each $A_{\mathfrak{m}_i}$ is an Artinian local ring. If $A \cong B_1 \times \dots \times B_s$ with Artinian local rings $B_j$, then $s = r$, and after a renumbering $B_i \cong A_{\mathfrak{m}_i}$.
:::

::: lean thm:nart-structure
:::

This is the **structure theorem for Artinian rings**. Here is the proof of the first part; the uniqueness is @exr:nart-structure-unique.

::: proof
By @cor:nart-artinian-radical, $(\mathfrak{m}_1 \cdots \mathfrak{m}_r)^N = 0$ for some $N$, so $\mathfrak{m}_1^N \mathfrak{m}_2^N \cdots \mathfrak{m}_r^N = 0$. Distinct maximal ideals are coprime, and so are their powers (A4, @lem:rcrt-coprime-product). The Chinese remainder theorem (A4, @thm:rcrt-crt) gives
$$ A \cong A/\mathfrak{m}_1^N \times \dots \times A/\mathfrak{m}_r^N . $$
A prime of $A/\mathfrak{m}_i^N$ comes from a prime of $A$ that contains $\mathfrak{m}_i^N$, hence $\mathfrak{m}_i$. So $A/\mathfrak{m}_i^N$ has the one prime $\mathfrak{m}_i/\mathfrak{m}_i^N$; it is local, and Artinian as a quotient of $A$.

It remains to identify $A/\mathfrak{m}_i^N$ with $A_{\mathfrak{m}_i}$. Localization at $\mathfrak{m}_i$ commutes with finite products. For $j \neq i$ pick $s \in \mathfrak{m}_j^N$ with $s \notin \mathfrak{m}_i$. It acts as $0$ on $A/\mathfrak{m}_j^N$ and becomes a unit at $\mathfrak{m}_i$, so $(A/\mathfrak{m}_j^N)_{\mathfrak{m}_i} = 0$. In the local ring $A/\mathfrak{m}_i^N$ every element outside $\mathfrak{m}_i$ is already a unit, so $(A/\mathfrak{m}_i^N)_{\mathfrak{m}_i} = A/\mathfrak{m}_i^N$. Thus $A_{\mathfrak{m}_i} \cong A/\mathfrak{m}_i^N$. The composite $A \to A_{\mathfrak{m}_i} \cong A/\mathfrak{m}_i^N$ sends $a$ to its class, so it is the quotient map. Hence the map @eq:nart-structure is the isomorphism above.
:::

Conversely, a finite product of Artinian rings is Artinian, by the argument of part 4 of @prop:nart-stability with falling chains. So the Artinian rings are exactly the finite products of Artinian local rings.

## Idempotents

A local ring has only the idempotents $0$ and $1$. If $e^2 = e$, then $e(1 - e) = 0$, and $e$ and $1 - e$ do not both lie in the maximal ideal, as their sum is $1$. One of them is a unit, so the other is $0$. Hence the idempotents of $\prod_{i = 1}^r A_{\mathfrak{m}_i}$ are the $2^r$ tuples of zeros and ones. This matches @prop:prsp-idempotents: the spectrum is discrete with $r$ points, and it has $2^r$ subsets, all open and closed.

::: example ex:nart-z360 (The idempotents of $\mathbb{Z}/360$)
Here $360 = 8 \cdot 9 \cdot 5$ and $\mathbb{Z}/360 \cong \mathbb{Z}/8 \times \mathbb{Z}/9 \times \mathbb{Z}/5$. The idempotent that is $1$ in $\mathbb{Z}/8$ and $0$ in the other factors is $225$. Indeed $225 = 28 \cdot 8 + 1$ and $225 = 45 \cdot 5 = 25 \cdot 9$. In the same way $280$ belongs to $\mathbb{Z}/9$ and $216$ to $\mathbb{Z}/5$. Their sums give the other five idempotents $0$, $145$, $81$, $136$, $1$ (@fig:nart-structure).
:::

::: figure fig:nart-structure {fig=a7-nart-structure width=0.7}
The eight idempotents of $\mathbb{Z}/360$ as the corners of a cube. The three edges at $0$ lead to $225$, $280$ and $216$, the idempotents of the factors $\mathbb{Z}/8$, $\mathbb{Z}/9$ and $\mathbb{Z}/5$. Each corner is the sum of the idempotents of the factors in which it is $1$, taken modulo $360$.
:::

::: algorithm alg:nart-split-zn (The local factors of $\mathbb{Z}/n$)
Input: $n \ge 2$. Output: for each prime $p \mid n$, the prime power $q = p^e$ that exactly divides $n$, and the idempotent of the factor $\mathbb{Z}/q$.

1. Factor $n$ into the prime powers $q_1, \dots, q_r$.
2. For each $q = q_i$, put $m = n/q$ and find $u$ with $mu \equiv 1 \pmod q$, by the Euclidean algorithm.
3. The idempotent is $e = mu \bmod n$. It is $1$ modulo $q$ and $0$ modulo $m$.
4. The $2^r$ idempotents of $\mathbb{Z}/n$ are the sums of the subsets of $\{e_1, \dots, e_r\}$.
:::

```go file=examples/A7/artinian/artinian.go region=split-zn
for i, q := range rings.PrimePowers(n) {
    e := 0
    for r := q; r > 1; r /= ps[i] {
        e++
    }
    m := n / q           // the product of the other prime powers
    u := inverse(m%q, q) // m u = 1 modulo q, by the Euclidean algorithm
    idem := m * u % n    // 1 modulo q and 0 modulo m
    fs = append(fs, Factor{P: ps[i], E: e, Q: q, Idem: idem})
}
```

## Polynomial rings modulo $f$

Let $k$ be a field and $f \in k[x]$ monic of degree $d \ge 1$, with the factorization $f = g_1^{e_1} \cdots g_r^{e_r}$ into distinct monic irreducibles. The maximal ideals of $k[x]/(f)$ are the $(g_i)$, and the Chinese remainder theorem gives
$$ k[x]/(f) \cong k[x]/(g_1^{e_1}) \times \dots \times k[x]/(g_r^{e_r}) . $$ {#eq:nart-split-poly}
The factor $k[x]/(g_i^{e_i})$ is local with residue field $k[x]/(g_i)$. So the shape of $k[x]/(f)$ depends on how $f$ factors over $k$.

::: example ex:nart-x4 (The ring $k[x]/(x^4 - 1)$ over three fields)
Over $\mathbb{Q}$, $x^4 - 1 = (x - 1)(x + 1)(x^2 + 1)$, so $\mathbb{Q}[x]/(x^4 - 1) \cong \mathbb{Q} \times \mathbb{Q} \times \mathbb{Q}(i)$, a product of fields. Over $\mathbb{F}_5$ the polynomial has the four roots $1, 2, 3, 4$, so the ring is $\mathbb{F}_5^4$. Over $\mathbb{F}_2$, $x^4 - 1 = (x + 1)^4$, so $\mathbb{F}_2[x]/(x^4 - 1)$ is local, with maximal ideal $(x + 1)$ and only the idempotents $0$ and $1$.
:::

::: algorithm alg:nart-split-poly (The local factors of $\mathbb{F}_p[x]/(f)$)
Input: a prime $p$ and a monic $f \in \mathbb{F}_p[x]$ of degree at least $1$. Output: the factors $g^e$ of @eq:nart-split-poly, each with its idempotent.

1. For $d = 1, 2, \dots$ while $2d$ is at most the degree of what is left of $f$, divide out every monic $g$ of degree $d$ as often as it divides. Such a $g$ is irreducible, since its factors of lower degree are gone.
2. If a part of degree at least $1$ is left, it is irreducible, with exponent $1$.
3. For each factor $q = g^e$, put $m = f/q$. Then $e_q = m \cdot (m^{-1} \bmod q) \bmod f$ is $1$ modulo $q$ and $0$ modulo $m$.
:::

```go file=examples/A7/artinian/artinian.go region=split-poly
rest := f
for d := 1; 2*d <= len(rest)-1; d++ {
    pd := 1
    for i := 0; i < d; i++ {
        pd *= p
    }
    for c := 0; c < pd; c++ { // every monic g of degree d; one that divides rest is irreducible
        g, e := monic(d, c, p), 0
        for {
            q, r := divmod(rest, g, p)
            if len(r) > 0 {
                break
            }
            rest, e = q, e+1
        }
        if e > 0 {
            fs = append(fs, PolyFactor{G: g, E: e})
        }
    }
}
if len(rest) > 1 { // what is left has no factor of degree at most half its own, so it is irreducible
    fs = append(fs, PolyFactor{G: rest, E: 1})
}
for i := range fs {
    q := Poly{1}
    for j := 0; j < fs[i].E; j++ {
        q = mul(q, fs[i].G, p)
    }
    m, _ := divmod(f, q, p)                                  // f = q m with q and m coprime
    _, fs[i].Idem = divmod(mul(m, invMod(m, q, p), p), f, p) // 1 modulo q and 0 modulo m
}
```

The tests check that $\mathbb{F}_2[x]/(x^4 - 1)$ has one factor $(x + 1)^4$ with idempotent $1$. Over $\mathbb{F}_5$ they find four linear factors whose idempotents add up to $1$. Over $\mathbb{F}_3$ the factors are $x - 1$, $x + 1$ and $x^2 + 1$. Trial division is slow for large degrees. Berlekamp's method of A4, Chapter 6, factors faster, by linear algebra over $\mathbb{F}_p$ (A4, @ex:irrt-berlekamp).

::: check chk:nart-structure
1. Split $\mathbb{Z}/72$ into local rings and list its idempotents.
2. Is $\mathbb{R}[x]/(x^2 + 1)^2$ local? Is $\mathbb{C}[x]/(x^2 + 1)^2$?
3. Find the idempotent of the factor $\mathbb{F}_5[x]/(x - 1)$ of $\mathbb{F}_5[x]/(x^4 - 1)$.
:::
