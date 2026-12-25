---
title: Gluing fractions by machine
---

## One element from many fractions

The proof of @thm:aff-exact is an algorithm. It needs a ring in which we can compute, decide whether an element is $0$, and write $1$ as a combination of given elements. The rings $R$ and $R/(m)$ are of this kind if $R$ is $\mathbb{Z}$ or $\mathbb{F}_p[x]$, since the Euclidean algorithm gives the combination.

::: algorithm alg:aff-glue (One element from fractions that agree)
Input: $A = R/(m)$ as above, and $a_i, f_i \in A$ for $i = 1, \dots, n$. Output: the element $b \in A$ with $b = a_i/f_i$ in $A_{f_i}$ for all $i$, or the answer that two fractions differ on an overlap, or that the sets $D(f_i)$ do not cover $\operatorname{Spec} A$.

1. Find the smallest $N \ge 0$ with $(f_if_j)^N(a_if_j - a_jf_i) = 0$ in $A$ for all $i, j$. If there is none, two fractions differ.
2. Find $c_1, \dots, c_n$ with $c_1f_1^{N + 1} + \dots + c_nf_n^{N + 1} = 1$ in $A$. If there are none, the sets do not cover.
3. Return $b = \sum_i c_ia_if_i^N$.
:::

This is @eq:aff-glued with $r = 1$. In step 1 the search is finite. For $m = 0$ the ring is a domain, so $N \le 1$ is enough, and $N = 1$ is needed only if some $f_i$ is $0$. For $m \ne 0$ let $e$ be the largest exponent in the factorization of $m$. For each prime power $q^s$ in $m$, the element $f^e$ is $0$ modulo $q^s$ if $q$ divides $f$, and a unit if not. So if some power of $f$ kills an element of $A$, then $f^e$ kills it, and $N \le e$ is enough. The program does not factor $m$. It stops at a fixed bound `limit`, which is $1$ for $m = 0$ and $62$ for $m \ne 0$. We have $e \le 62$ for integers below $2^{63}$ and for polynomials of degree at most $62$. In the program $d$ is the greatest common divisor of $m$ and the powers $f_i^{N + 1}$.

```go file=examples/G13/spec/spec.go region=glue
for N = 0; !A.agree(a, f, N); N++ { // (f_i f_j)^N (a_i f_j - a_j f_i) = 0 for all i, j
    if N == limit {
        return b, N, ErrAgree
    }
}
d, c := m, make([]E, len(f)) // d = c_0 f_0^(N+1) + ... in A
for i := range f {
    var s, t E
    d, s, t = Gcd(R, d, A.pow(f[i], N+1))
    for j := range i {
        c[j] = A.mul(s, c[j])
    }
    c[i] = A.mod(t)
}
if R.IsZero(d) {
    return b, N, ErrCover
}
u, r := R.DivMod(R.Const(1), d)
if !R.IsZero(r) {
    return b, N, ErrCover // d is not a unit
}
b = R.Const(0)
for i := range f { // b is the sum of the c_i a_i f_i^N
    b = A.mod(R.Add(b, A.mul(A.mul(u, c[i]), A.mul(a[i], A.pow(f[i], N)))))
}
return b, N, nil
```

::: example ex:aff-glue-z12 (Gluing on two points)
On $\operatorname{Spec}\mathbb{Z}/12$ take $1/2$ on $D(2)$ and $1/3$ on $D(3)$. The overlap is $D(6) = \varnothing$, so the fractions agree there. But $a_1f_2 - a_2f_1 = 3 - 2 = 1$ is not $0$ in $\mathbb{Z}/12$. It is killed by $6^2 = 0$ and not by $6$, so $N = 2$. A relation for the third powers is $2 \cdot 2^3 + 7 \cdot 3^3 = 205 = 1$. So
$$ b = 2 \cdot 1 \cdot 2^2 + 7 \cdot 1 \cdot 3^2 = 71 = 11 . $$
Check: $11 \cdot 2 = 22 = 1$ in $\mathbb{Z}/3 = A_2$, and $11 \cdot 3 = 33 = 1$ in $\mathbb{Z}/4 = A_3$. On a finite discrete spectrum gluing is the Chinese remainder theorem.
:::

## The points of a curve in the fibres

The second program finds the points of $V(I) \subseteq \operatorname{Spec}\mathbb{Z}[x]$ over a prime $p$. A7 did this for one polynomial, by trial division (@alg:prsp-fibre-zx). With several polynomials we intersect curves.

::: algorithm alg:aff-arithmetic-plane (Points of a curve over $\mathbb{Z}$)
Input: polynomials $F_1, \dots, F_n \in \mathbb{Z}[x]$ and a prime $p$. Output: the points $(p, g)$ of $V(F_1, \dots, F_n)$ over $p$, each with its degree $\deg g$ and its multiplicity, or the answer that the whole fibre is in this set.

1. Compute the greatest common divisor $h$ of $\bar F_1, \dots, \bar F_n$ in $\mathbb{F}_p[x]$. If $h = 0$, the whole fibre is in the set.
2. Factor $h$. Each irreducible factor $\bar g$ gives one point, and its exponent in $h$ is the multiplicity.
:::

```go file=examples/G13/spec/spec.go region=fibre
R := Poly{p}
var h []int // a generator of the image of I in F_p[x]
for _, f := range eqs {
    h, _, _ = Gcd(R, h, R.Reduce(f))
}
factors, ok := zx.FibreZx(h, p) // the irreducible factors of h, by trial division
var out []Point
for _, g := range factors {
    out = append(out, Point{P: p, G: g.G, Deg: g.G.Deg(), Mult: g.Mult})
}
return out, ok
```

For $x^2 + 1$ and the primes up to $29$ the output has three forms.

| $p$ | points of $V(x^2 + 1)$ over $p$ | degree | multiplicity |
| --- | --- | --- | --- |
| $2$ | one: $(2, x + 1)$ | $1$ | $2$ |
| $5$, $13$, $17$, $29$ | two, for $p = 13$: $(13, x + 5)$ and $(13, x + 8)$ | $1$ | $1$ |
| $3$, $7$, $11$, $19$, $23$ | one: $(p, x^2 + 1)$ | $2$ | $1$ |

For all $p < 100$ the sum of degree times multiplicity is $2$, as @prop:aff-fibre-degree says, and the cases are those that the Gaussian primes give in @sec:aff-fibres.

With $x^2 + 1$ and $2x - 1$ together, the program finds the point $(5, x - 3)$ and no point over another $p < 200$. This agrees with the ring $\mathbb{Z}/5$ in @sec:aff-nilpotents. For $x^2 + 1$ and $x - 7$ it finds points over $2$ and $5$, both with multiplicity $1$. Here the ring is $\mathbb{Z}[x]/(x^2 + 1, x - 7) = \mathbb{Z}/50$, since $7^2 + 1 = 50$. The stalk at the point over $5$ is $\mathbb{Z}/25$. So the curves touch there, and the program does not see it: the thickening goes in the direction of $\mathbb{Z}$ and not in the direction of the fibre.

::: check chk:aff-computing
1. On $\operatorname{Spec}\mathbb{Z}/6$ glue $1/2$ on $D(2)$ and $1/3$ on $D(3)$. Which $N$ does the algorithm use?
2. Why does @alg:aff-glue refuse $a_1/4$ and $a_2/6$ on $\operatorname{Spec}\mathbb{Z}$, also when they are equal?
3. Find the points of $V(x^2 - 2)$ over $2$, $3$ and $7$, with degree and multiplicity.
4. Find the ring of the intersection of $x^2 + 1 = 0$ with $x = 3$. Over which primes do the curves meet?
:::
