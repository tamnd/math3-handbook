---
title: Localization at an element and at a prime
---

Two kinds of multiplicative sets come up again and again: the powers of one element, and the complement of a prime.

::: definition def:lclz-away (Localization at an element)
Let $f \in A$ and $S = \{1, f, f^2, \dots\}$. The ring $A_f = S^{-1}A$ is the localization of $A$ at the element $f$. Its elements are the fractions $a/f^n$.
:::

::: lean def:lclz-away
:::

If $f$ is nilpotent, with $f^n = 0$, then $0 \in S$ and $A_f = 0$. @exr:lclz-nilpotent proves the converse. The ring $A_f$ also has a presentation by one more variable.

::: proposition prop:lclz-away-quotient (Inverting one element)
For $f \in A$ there is an isomorphism $A[x]/(fx - 1) \to A_f$ that is the canonical map on $A$ and sends $x$ to $1/f$.
:::

::: lean prop:lclz-away-quotient
:::

The proof is @exr:lclz-away-quotient. In $B = A[x]/(fx - 1)$ the class of $f$ is a unit with inverse $x$, so @thm:lclz-universal gives a map back. So $k[x]_x \cong k[x, y]/(xy - 1)$, the ring of the hyperbola, and $k[x, y]_x \cong k[x, y, z]/(xz - 1)$, a surface in space. The spectrum of $k[x, y]_x$ is $D(x)$, the plane without a line (@fig:lclz-away), as @sec:lclz-ideals proves.

::: figure fig:lclz-away {fig=a7-lclz-away width=0.55}
The basic open set $D(x)$ in the real points of the plane. The line $V(x)$ is removed. The ring of functions on what is left is $k[x, y]_x$, in which $x$ has the inverse $1/x$.
:::

For a prime $\mathfrak{p}$ the set $A \setminus \mathfrak{p}$ is multiplicative. It contains $1$, and if $s, t \notin \mathfrak{p}$ then $st \notin \mathfrak{p}$, since $\mathfrak{p}$ is prime.

::: definition def:lclz-at-prime (Localization at a prime ideal)
Let $\mathfrak{p}$ be a prime of $A$ and $S = A \setminus \mathfrak{p}$. The ring $A_{\mathfrak{p}} = S^{-1}A$ is the localization of $A$ at the prime $\mathfrak{p}$. Its elements are the fractions $a/s$ with $s \notin \mathfrak{p}$.
:::

::: lean def:lclz-at-prime
:::

The elements outside $\mathfrak{p}$ are the functions that do not vanish at the point $\mathfrak{p}$. So $A_{\mathfrak{p}}$ admits as denominators all functions that are nonzero at $\mathfrak{p}$. For $A = \mathbb{Z}$ and $\mathfrak{p} = (p)$ this gives $\mathbb{Z}_{(p)}$, the fractions $a/b$ with $p \nmid b$ of A4 (@prop:idom-local). For a domain and $\mathfrak{p} = (0)$ it gives the field of fractions. In $k[x, y]_{(x, y)}$ the denominators are the polynomials $h$ with $h(0, 0) \neq 0$. Its elements are the rational functions that are defined at the origin. @sec:lclz-ideals finds the primes of $A_{\mathfrak{p}}$: they are the primes inside $\mathfrak{p}$. For $\mathbb{Z}_{(5)}$ these are $(0)$ and $(5)$ (@fig:lclz-z-p).

::: pitfall
The two notations differ by a pair of brackets. $\mathbb{Z}_2$ is $\mathbb{Z}$ with $2$ inverted, the fractions $a/2^n$. $\mathbb{Z}_{(2)}$ is $\mathbb{Z}$ with every odd number inverted, the fractions $a/b$ with $b$ odd. They meet only in $\mathbb{Z}$, and their only common prime is $(0)$. Number theory also writes $\mathbb{Z}_2$ for the $2$-adic integers, a third ring, which Chapter 8 builds.
:::

::: figure fig:lclz-z-p {fig=a7-lclz-z-p width=0.9}
The spectrum of $\mathbb{Z}_{(5)}$ under the spectrum of $\mathbb{Z}$. Of all the points of $\operatorname{Spec}\mathbb{Z}$, the localization keeps the closed point $(5)$ and the generic point $(0)$.
:::

The set of the non-zero-divisors of $A$ is multiplicative too. The **total ring of fractions** $Q(A)$ is $S^{-1}A$ for this set $S$. By @eq:lclz-kernel the canonical map $A \to Q(A)$ is injective, and $S$ is the largest multiplicative set with this property. For a domain $Q(A) = \operatorname{Frac} A$. In a finite ring each non-zero-divisor $s$ is a unit, since $a \mapsto sa$ is injective and hence onto. So $Q(\mathbb{Z}/12) = \mathbb{Z}/12$.

The ring $\mathbb{Z}/12$ has two primes, $(2)$ and $(3)$, and its local rings are small.

::: proposition prop:lclz-z12 (The local rings of $\mathbb{Z}/12$)
$(\mathbb{Z}/12)_{(2)} \cong \mathbb{Z}/4$ and $(\mathbb{Z}/12)_{(3)} \cong \mathbb{Z}/3$.
:::

::: proof
At $(2)$ the set $S$ is the odd classes. The map $\mathbb{Z}/12 \to \mathbb{Z}/4$ sends odd classes to units, so @thm:lclz-universal gives $\psi(a/s) = as^{-1}$, which is onto. If $as^{-1} = 0$ in $\mathbb{Z}/4$, then $4 \mid a$, so $3a = 0$ in $\mathbb{Z}/12$. Since $3 \in S$, $a/s = 0$, and $\psi$ is injective. At $(3)$, the same argument works with $\mathbb{Z}/3$, using that $4 \notin (3)$ kills every multiple of $3$.
:::

::: lean prop:lclz-z12
:::

The kernel of $\mathbb{Z}/12 \to (\mathbb{Z}/12)_{(2)}$ is $(4)$: the factor $3$ of $12$ becomes a unit, and only the factor $4$ is left. In the same way $(\mathbb{Z}/n)_{(p)} \cong \mathbb{Z}/p^e$, where $p^e$ is the largest power of $p$ that divides $n$ (@exr:lclz-z12).

::: algorithm alg:lclz-zn-local (The local rings of $\mathbb{Z}/n$)
Input: $n \ge 2$. Output: for each prime $p \mid n$, the ring $(\mathbb{Z}/n)_{(p)} \cong \mathbb{Z}/p^e$.

1. Factor $n$, and for each prime $p \mid n$ find the exponent $e$ with $p^e \mid n$ and $p^{e + 1} \nmid n$.
2. Report $\mathbb{Z}/p^e$. The map $\mathbb{Z}/n \to (\mathbb{Z}/n)_{(p)}$ is $a \mapsto a \bmod p^e$.
:::

```go file=examples/A7/localize/localize.go region=zn-local
var out []Local
for _, p := range rings.PrimeFactors(n) {
    e, q := 0, 1
    for m := n; m%p == 0; m /= p {
        e, q = e+1, q*p // q = p^e is the largest power of p that divides n
    }
    out = append(out, Local{p, e, q}) // the other factors of n are units at p, so (Z/n)_(p) = Z/q
}
return out
```

The tests compare these rings with the rings of fractions that @alg:lclz-fraction builds. For $n = 360$ both give $\mathbb{Z}/8$, $\mathbb{Z}/9$ and $\mathbb{Z}/5$. They also check that $a \mapsto (a \bmod 8, a \bmod 9, a \bmod 5)$ is injective on $\mathbb{Z}/360$. @sec:lclz-local explains why a ring always embeds in the product of its local rings.

::: check chk:lclz-examples
1. Find $\mathbb{Z}_6$, the localization of $\mathbb{Z}$ at the element $6$, as a subring of $\mathbb{Q}$.
2. Find $(\mathbb{Z}/12)_4$.
3. Which polynomials are units in $k[x, y]_{(x, y)}$?
:::
