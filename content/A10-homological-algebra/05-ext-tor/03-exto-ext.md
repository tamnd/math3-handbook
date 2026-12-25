---
title: Ext
---

## The derived functors of Hom

Let $\mathcal{A}$ be an abelian category with enough injectives, for example the left modules over a ring $R$. For an object $M$ the functor $\operatorname{Hom}(M, -)$ is left exact (@thm:abc-hom-left-exact).

::: definition def:exto-ext (Ext functor)
The **Ext functor** of degree $i$ is the right derived functor of $\operatorname{Hom}(M, -)$:
$$ \operatorname{Ext}_{\mathcal{A}}^i(M, N) = R^i\operatorname{Hom}(M, -)(N) = H^i(\operatorname{Hom}(M, I)) , $$ {#eq:exto-ext}
where $N \to I$ is an injective resolution. For $R$-modules we write $\operatorname{Ext}_R^i(M, N)$.
:::

::: lean def:exto-ext
:::

So $\operatorname{Ext}^0(M, N) = \operatorname{Hom}(M, N)$. By @thm:drvf-long-exact a short exact sequence $0 \to N' \to N \to N'' \to 0$ gives
$$ 0 \to \operatorname{Hom}(M, N') \to \operatorname{Hom}(M, N) \to \operatorname{Hom}(M, N'') \xrightarrow{\ \delta\ } \operatorname{Ext}^1(M, N') \to \operatorname{Ext}^1(M, N) \to \cdots . $$ {#eq:exto-ext-long}
A morphism $M' \to M$ gives $\operatorname{Hom}(M, I) \to \operatorname{Hom}(M', I)$, so $\operatorname{Ext}^i$ is a contravariant functor of $M$. Let $0 \to M' \to M \to M'' \to 0$ be exact. Each $\operatorname{Hom}(-, I^n)$ is exact, so $0 \to \operatorname{Hom}(M'', I) \to \operatorname{Hom}(M, I) \to \operatorname{Hom}(M', I) \to 0$ is an exact sequence of complexes. It gives the second long exact sequence
$$ 0 \to \operatorname{Hom}(M'', N) \to \operatorname{Hom}(M, N) \to \operatorname{Hom}(M', N) \xrightarrow{\ \delta\ } \operatorname{Ext}^1(M'', N) \to \operatorname{Ext}^1(M, N) \to \cdots . $$ {#eq:exto-ext-long-first}

## Balance and the sign

::: theorem thm:exto-ext-balance (Balance of Ext) {lean="none: the proof is long and is left to a later pass"}
Let $N \to I$ be an injective resolution, and let $P \to M$ be a projective resolution. Then
$$ \operatorname{Hom}(M, I) \to \operatorname{Hom}^\bullet(P, I) \leftarrow \operatorname{Hom}^\bullet(P, N) $$ {#eq:exto-ext-balance}
are quasi-isomorphisms. So $\operatorname{Ext}^i(M, N) \cong H^i(\operatorname{Hom}^\bullet(P, N)) = \operatorname{Hom}_{\mathsf{K}(\mathcal{A})}(P, N[i])$ for all $i$, naturally in $M$ and $N$, and the isomorphisms commute with both morphisms $\delta$.
:::

::: proof
By @thm:chcx-hom-cohomology the cohomology groups in degree $i$ are the groups of homotopy classes
$$ \operatorname{Hom}_{\mathsf{K}}(M, I[i]) \to \operatorname{Hom}_{\mathsf{K}}(P, I[i]) \leftarrow \operatorname{Hom}_{\mathsf{K}}(P, N[i]) . $$
The complex $I[i]$ consists of injective objects and is bounded below, and $P \to M$ is a quasi-isomorphism. So the first map is bijective (@prop:resl-qis-hom). The morphism $N[i] \to I[i]$ is a quasi-isomorphism, and $P$ consists of projective objects and is bounded above. So the second map is bijective (@cor:resl-complex-projective).

Lifts of morphisms of $M$ and $N$ act on all three complexes, so the maps are natural. For the first $\delta$ choose injective resolutions of $N'$, $N$, $N''$ that form an exact sequence of complexes (@thm:resl-horseshoe). For the second choose projective resolutions in this way. Then @eq:exto-ext-balance becomes a pair of morphisms of short exact sequences of complexes, and @prop:lexh-natural applies.
:::

The complex $\operatorname{Hom}^\bullet(P, N)$ has the terms $\operatorname{Hom}(P_n, N)$, and by @eq:chcx-hom-complex its differential is
$$ d(f) = (-1)^{n+1} f d \qquad \text{for } f \in \operatorname{Hom}(P_n, N) . $$ {#eq:exto-ext-sign}
Many books drop the sign and use $f \mapsto fd$. The cocycles and the coboundaries are the same, so the groups are the same. But the morphisms $\delta$ change. An isomorphism from the complex without signs to the one with signs is
$$ f \mapsto \varepsilon_n f, \qquad \varepsilon_n = (-1)^{n(n+1)/2} , $$ {#eq:exto-epsilon}
since $\varepsilon_{n+1} = (-1)^{n+1}\varepsilon_n$. The signs $\varepsilon_0, \varepsilon_1, \dots$ are $+, -, -, +, +, -, -, \dots$.

If $\mathcal{A}$ has enough projectives and not enough injectives, we define $\operatorname{Ext}^i(M, N)$ as $H^i(\operatorname{Hom}^\bullet(P, N))$. If it has both, the theorem says that the two definitions agree.

::: example ex:exto-opening (The opening question)
The resolution $\mathbb{Z} \xrightarrow{n} \mathbb{Z}$ of $\mathbb{Z}/n$ gives for every abelian group $B$
$$ \operatorname{Hom}(\mathbb{Z}/n, B) = {}_nB, \qquad \operatorname{Ext}^1(\mathbb{Z}/n, B) = B/nB, \qquad \operatorname{Ext}^i(\mathbb{Z}/n, B) = 0 \ \text{ for } i \geq 2 . $$ {#eq:exto-ext-cyclic}
So $\operatorname{Ext}^1(\mathbb{Z}/4, \mathbb{Z}) = \mathbb{Z}/4$. In @eq:exto-ext-long for $M = \mathbb{Z}/4$ and the sequence @eq:exto-opening the cokernel of $\operatorname{Hom}(\mathbb{Z}/4, \mathbb{Z}) \to \operatorname{Hom}(\mathbb{Z}/4, \mathbb{Z}/6)$ is the kernel of $6$ on $\operatorname{Ext}^1(\mathbb{Z}/4, \mathbb{Z})$. This is the set $\{0, 2\}$ in $\mathbb{Z}/4$.
:::

For $m, n \geq 1$ put $d = \gcd(m, n)$. By @prop:exto-tor-z and @eq:exto-ext-cyclic all four groups of $\mathbb{Z}/m$ and $\mathbb{Z}/n$ are isomorphic to $\mathbb{Z}/d$: the tensor product, $\operatorname{Tor}_1$, $\operatorname{Hom}$ and $\operatorname{Ext}^1$. The same is true for all finite abelian groups, since all four functors commute with finite direct sums. It fails for $\mathbb{Z}$.

::: algorithm alg:exto-abelian (Tor and Ext of finitely generated abelian groups)
Input: integer matrices whose columns are the relations of $A$ and of $B$. Output: $A \otimes B$, $\operatorname{Tor}_1(A, B)$, $\operatorname{Hom}(A, B)$ and $\operatorname{Ext}^1(A, B)$.

1. Find the free ranks $a$, $b$ and the invariant factors $m_i$ of $A$ and $n_j$ of $B$ from the Smith normal forms.
2. Let $T$ be the list of all $\gcd(m_i, n_j)$, $S_A$ the list of $b$ copies of each $m_i$, and $S_B$ the list of $a$ copies of each $n_j$.
3. Return the pairs of a rank and a list: $(ab,\ T \cup S_A \cup S_B)$, $(0, T)$, $(ab,\ T \cup S_B)$ and $(0,\ T \cup S_A)$.
:::

```go file=examples/A10/exto/abelian.go region=abelian
// Functors returns A tensor B, Tor_1(A, B), Hom(A, B) and Ext^1(A, B).
func Functors(a, b Group) (tensor, tor, hom, ext Group) {
    var t []int64
    for _, m := range a.Torsion {
        for _, n := range b.Torsion {
            if d := gcd(m, n); d > 1 {
                t = append(t, d)
            }
        }
    }
    sa := slices.Repeat(a.Torsion, b.Rank)
    sb := slices.Repeat(b.Torsion, a.Rank)
    free := a.Rank * b.Rank
    return Group{free, slices.Concat(t, sa, sb)}, Group{0, t},
        Group{free, slices.Concat(t, sb)}, Group{0, slices.Concat(t, sa)}
}
```

All four functors are additive in both variables, so the cyclic groups prove the algorithm.

## Ext and the projective dimension

::: proposition prop:exto-dimension (Dimension and the vanishing of Ext) {lean="none: this library has not stated the test with one degree yet"}
Let $M$ and $N$ be modules, and $n \geq 0$.

1. $\operatorname{pd} M \leq n$ exactly when $\operatorname{Ext}_R^{n+1}(M, X) = 0$ for all modules $X$. Then $\operatorname{Ext}_R^i(M, X) = 0$ for all $i > n$.
2. $\operatorname{id} N \leq n$ exactly when $\operatorname{Ext}_R^{n+1}(X, N) = 0$ for all modules $X$. Then $\operatorname{Ext}_R^i(X, N) = 0$ for all $i > n$.
:::

::: proof
A projective resolution of $M$ of length at most $n$ gives $\operatorname{Ext}_R^i(M, X) = 0$ for $i > n$, by @thm:exto-ext-balance. Conversely, let $\operatorname{Ext}_R^{n+1}(M, X) = 0$ for all $X$, and let $\Omega_n$ and $\Omega_{n+1}$ be syzygies of $M$ in a projective resolution $P$. Dimension shifting (@prop:drvf-shifting) for the functor $\operatorname{Hom}(-, X)$ gives $\operatorname{Ext}_R^1(\Omega_n, X) \cong \operatorname{Ext}_R^{n+1}(M, X) = 0$. Take $X = \Omega_{n+1}$. By @eq:exto-ext-long-first the map $\operatorname{Hom}(P_n, \Omega_{n+1}) \to \operatorname{Hom}(\Omega_{n+1}, \Omega_{n+1})$ is onto. So the identity of $\Omega_{n+1}$ extends to $P_n$, and $0 \to \Omega_{n+1} \to P_n \to \Omega_n \to 0$ splits. Hence $\Omega_n$ is projective, and $\operatorname{pd} M \leq n$ by @thm:resl-syzygy.

Part 2 is the dual statement, with an injective resolution of $N$.
:::

::: corollary cor:exto-pid (Ext over a principal ideal domain) {lean="none: the proof is long and is left to a later pass"}
Let $R$ be a principal ideal domain. Then $\operatorname{Ext}_R^i(M, N) = 0$ for all $i \geq 2$ and all modules, and every submodule of a projective module is projective.
:::

::: proof
Embed $N$ in an injective module $I^0$. This module is divisible, so its quotient $I^0/N$ is divisible, and it is injective by @thm:injf-pid-divisible. So $\operatorname{id} N \leq 1$, which gives the first claim. Let $K$ be a submodule of a projective module $P$. By @eq:exto-ext-long-first, $\operatorname{Ext}_R^1(K, X) \cong \operatorname{Ext}_R^2(P/K, X) = 0$ for all $X$. So $\operatorname{pd} K \leq 0$.
:::

## A large Ext group

For a finitely generated group $A$ the group $\operatorname{Ext}^1(A, \mathbb{Z})$ is finite. For $\mathbb{Q}$ it is huge.

::: proposition prop:exto-ext-q-z (Ext of the rationals by the integers) {lean="none: the proof is long and is left to a later pass"}
There is an exact sequence $0 \to \mathbb{Q} \to \operatorname{Hom}(\mathbb{Q}, \mathbb{Q}/\mathbb{Z}) \to \operatorname{Ext}_{\mathbb{Z}}^1(\mathbb{Q}, \mathbb{Z}) \to 0$. The group $\operatorname{Ext}_{\mathbb{Z}}^1(\mathbb{Q}, \mathbb{Z})$ is a vector space over $\mathbb{Q}$ with the cardinality of the continuum. So it is isomorphic to the group $\mathbb{R}$.
:::

::: proof
The sequence is @eq:exto-ext-long for the injective resolution $\mathbb{Q} \to \mathbb{Q}/\mathbb{Z}$ of $\mathbb{Z}$, since $\operatorname{Hom}(\mathbb{Q}, \mathbb{Z}) = 0$ and $\operatorname{Hom}(\mathbb{Q}, \mathbb{Q}) = \mathbb{Q}$. Each nonzero integer acts on $\mathbb{Q}$ as an isomorphism, so it acts as an isomorphism on all three groups, and they are vector spaces over $\mathbb{Q}$.

The group $\mathbb{Q}$ is the union of the groups $\frac{1}{n!}\mathbb{Z}$. So a homomorphism $f\colon \mathbb{Q} \to \mathbb{Q}/\mathbb{Z}$ is a sequence $x_n = f(1/n!)$ with $(n+1)x_{n+1} = x_n$. For given $x_n$ there are $n + 1$ choices of $x_{n+1}$. So the sequences with $x_1 = 0$ form a set of the cardinality of the continuum, and so do all sequences, since $\mathbb{Q}/\mathbb{Z}$ is countable. The quotient by the countable group $\mathbb{Q}$ has the same cardinality.

A vector space over $\mathbb{Q}$ with a basis of an infinite cardinality $\kappa$ has $\kappa$ elements. So $\operatorname{Ext}_{\mathbb{Z}}^1(\mathbb{Q}, \mathbb{Z})$ and $\mathbb{R}$ have bases of the same cardinality.
:::

::: check chk:exto-ext
1. Find $\operatorname{Ext}_{\mathbb{Z}}^1(\mathbb{Z}/12 \oplus \mathbb{Z}, \mathbb{Z}/18)$ and $\operatorname{Ext}_{\mathbb{Z}}^1(\mathbb{Z}/18, \mathbb{Z}/12 \oplus \mathbb{Z})$.
2. Find $\operatorname{Ext}_{\mathbb{Z}/4}^i(\mathbb{Z}/2, \mathbb{Z}/2)$ and $\operatorname{Ext}_{\mathbb{Z}/4}^i(\mathbb{Z}/2, \mathbb{Z}/4)$ for all $i$.
3. Why is $\operatorname{Ext}_{\mathbb{Z}}^1(A, D) = 0$ for a divisible group $D$?
:::
