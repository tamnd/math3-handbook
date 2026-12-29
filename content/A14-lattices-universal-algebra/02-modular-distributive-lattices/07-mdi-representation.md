---
title: Representation by sets
---

Each sublattice of a power set is distributive, since unions and intersections satisfy @eq:mdi-d1. This section proves the converse: each distributive lattice is isomorphic to a lattice of sets. The points of the sets are the prime filters. For Boolean algebras this is Stone's theorem of F2 (@thm:bool-stone), with ultrafilters as points.

::: proposition prop:mdi-two-element (Prime filters and maps onto 2) {lean="none: Mathlib at commit fc4f59e577f has no statement in this form; planned for Math3/A14/Ch02ModularDistributive.lean"}
Let $L$ be a lattice, and let $\mathbf{2}$ be the lattice $\{0, 1\}$ with $0 < 1$. For a prime filter $F$ of $L$, the map $\chi_F$ with $\chi_F(a) = 1$ for $a \in F$ and $\chi_F(a) = 0$ otherwise is a homomorphism of $L$ onto $\mathbf{2}$. Each homomorphism $f$ of $L$ onto $\mathbf{2}$ is $\chi_F$ for exactly one prime filter, $F = f^{-1}(1)$.
:::

::: proof
Let $F$ be a prime filter. Since $F$ is an up-set closed under meets, $a \wedge b \in F$ exactly when $a \in F$ and $b \in F$; so $\chi_F(a \wedge b) = \chi_F(a) \wedge \chi_F(b)$. Since $F$ is an up-set and prime, $a \vee b \in F$ exactly when $a \in F$ or $b \in F$; so $\chi_F(a \vee b) = \chi_F(a) \vee \chi_F(b)$. The map is onto, since $F$ is nonempty and proper.

Let $f$ be a homomorphism onto $\mathbf{2}$, and put $F = f^{-1}(1)$. It is nonempty and proper, since $f$ is onto. It is an up-set, since $f$ preserves order, and $f(a \wedge b) = f(a) \wedge f(b)$ shows that it is closed under meets. If $f(a \vee b) = 1$, then $f(a) \vee f(b) = 1$, so $f(a) = 1$ or $f(b) = 1$. So $F$ is a prime filter, and $f = \chi_F$. Different prime filters give different maps.
:::

Stone states this correspondence with pairs of a prime ideal and a prime filter [@stone1938, Theorem 5]. Let $\operatorname{PF}(L)$ be the set of the prime filters of $L$, and for $a \in L$ put
$$ \sigma(a) = \{F \in \operatorname{PF}(L) : a \in F\} . $$ {#eq:mdi-sigma}

::: theorem thm:mdi-representation (Representation of distributive lattices) {lean="none: Mathlib at commit fc4f59e577f has the finite case as exists_birkhoff_representation and LatticeHom.birkhoffSet; the tie waits for Math3/A14/Ch02ModularDistributive.lean"}
Let $L$ be a distributive lattice. Then $\sigma$ of @eq:mdi-sigma is an injective lattice homomorphism of $L$ into the power set $\mathcal{P}(\operatorname{PF}(L))$. So a lattice is distributive exactly when it is isomorphic to a sublattice of a power set.
:::

The proof has four steps.

1. A filter contains $a \wedge b$ exactly when it contains $a$ and $b$, so $\sigma$ turns meets into intersections.
2. A prime filter contains $a \vee b$ exactly when it contains $a$ or $b$, so $\sigma$ turns joins into unions.
3. For $a \ne b$, the prime ideal theorem gives a prime filter that contains one of them and not the other.
4. A sublattice of a power set is distributive, which gives the converse.

::: proof
Steps 1 and 2 are the two computations in the proof of @prop:mdi-two-element, applied to each $F \in \operatorname{PF}(L)$: they give $\sigma(a \wedge b) = \sigma(a) \cap \sigma(b)$ and $\sigma(a \vee b) = \sigma(a) \cup \sigma(b)$. For step 3, let $a \ne b$, and say $a \not\le b$. By the remark after @thm:mdi-prime-ideal there is a prime filter $F$ with $a \in F$ and $b \notin F$. Then $F \in \sigma(a) \setminus \sigma(b)$, so $\sigma$ is injective. So $L$ is isomorphic to the sublattice $\sigma(L)$ of $\mathcal{P}(\operatorname{PF}(L))$. If $L$ has one element, it has no prime filter, and $\sigma$ maps it onto the one-element lattice $\mathcal{P}(\varnothing)$. For step 4, the union and the intersection of sets satisfy @eq:mdi-d1, and so does each sublattice of a power set.
:::

This is the **representation of distributive lattices** by sets. Stone proves it as his Theorem 13, and he says that Birkhoff had found and published it before him [@stone1938, pp. 1-2 and Theorem 13].

::: example ex:mdi-sixty-represent (The divisors of 60 as sets)
The divisors of $60$ form a distributive lattice (@exr:mdi-divisors). Its prime filters are the multiples of $2$, of $4$, of $3$ and of $5$; we name them by these four numbers. Then $\sigma(n)$ is the set of the numbers among $2, 4, 3, 5$ that divide $n$. For example $\sigma(12) = \{2, 4, 3\}$, $\sigma(10) = \{2, 5\}$, and $\sigma(60) = \sigma(12) \cup \sigma(10)$, while $\sigma(2) = \sigma(12) \cap \sigma(10)$. @fig:mdi-representation shows the image.
:::

::: figure fig:mdi-representation {fig=a14-mdi-representation width=0.83}
Left: the divisors of $60$. Right: the image of each divisor under $\sigma$, a set of the four prime filters named $2$, $4$, $3$, $5$. The image consists of the twelve subsets that contain $2$ whenever they contain $4$.
:::

The package finds the prime filters of a finite lattice by a test of all subsets. A subset passes when it is an up-set, closed under meets and prime; the empty set and the whole lattice are left out.

```go file=examples/A14/lattices/primes.go region=prime-filters
full := uint(1)<<t.N - 1
var out []uint
for f := uint(1); f < full; f++ {
    in := func(a int) bool { return f>>a&1 == 1 }
    ok := true
    for a := 0; a < t.N && ok; a++ {
        for b := 0; b < t.N && ok; b++ {
            switch {
            case in(a) && t.leq(a, b) && !in(b): // not closed upward
                ok = false
            case in(a) && in(b) && !in(t.Meet[a][b]): // not closed under meets
                ok = false
            case in(t.Join[a][b]) && !in(a) && !in(b): // not prime
                ok = false
            }
        }
    }
    if ok {
        out = append(out, f)
    }
}
return out
```

For the divisors of $60$ it finds the four prime filters of @ex:mdi-sixty-represent, and the test checks that $\sigma$ is an injective homomorphism.

## Finite distributive lattices

An element $j$ of a lattice is *join-irreducible* when it is not a least element and $j = a \vee b$ gives $j = a$ or $j = b$. Let $J(L)$ be the set of the join-irreducible elements of $L$, with the order of $L$. For a partially ordered set $P$, let $\mathcal{O}(P)$ be the set of its down-sets, ordered by inclusion; it is a sublattice of $\mathcal{P}(P)$. The following result is Birkhoff's representation theorem for finite distributive lattices. Stanley calls it the structure theorem of Birkhoff, and he cites it from Birkhoff's book *Lattice Theory*. In his words, each finite distributive lattice is "isomorphic to the set of order ideals of some finite partially ordered set $P$" [@stanley1972, p. 198].

::: proposition prop:mdi-finite-birkhoff (Finite distributive lattices) {lean="none: Mathlib has OrderIso.lowerSetSupIrred at commit fc4f59e577f; the tie waits for Math3/A14/Ch02ModularDistributive.lean"}
Let $L$ be a finite distributive lattice. Then $a \mapsto \{j \in J(L) : j \le a\}$ is an isomorphism of $L$ onto $\mathcal{O}(J(L))$.
:::

::: proof
In a finite lattice each ideal is principal (@sec:ltc-maps-ideals). Dually, each filter of $L$ is $\mathord{\uparrow} m$ for an element $m$, and it is proper when $m$ is not the least element. Let $j$ be join-irreducible, and let $j \le a \vee b$. Then $j = j \wedge (a \vee b) = (j \wedge a) \vee (j \wedge b)$. So $j = j \wedge a$ or $j = j \wedge b$, that is, $j \le a$ or $j \le b$. So $\mathord{\uparrow} j$ is prime. Conversely, let $\mathord{\uparrow} j$ be a prime filter, and let $j = a \vee b$. Then $j$ is not the least element, since the filter is proper. Also $j \le a$ or $j \le b$, so $j = a$ or $j = b$. So $j \mapsto \mathord{\uparrow} j$ is a bijection from $J(L)$ onto $\operatorname{PF}(L)$. Under it, $\sigma(a)$ becomes the set $\{j \in J(L) : j \le a\}$, a down-set of $J(L)$. By @thm:mdi-representation the map of the proposition is an injective homomorphism into $\mathcal{O}(J(L))$.

The map is onto. Let $D$ be a down-set, and let $a$ be the join of $D$, with $a$ the least element when $D = \varnothing$. Each element of $D$ lies below $a$. Let $j \in J(L)$ with $j \le a$. Then $D \ne \varnothing$, since $j$ is not a least element. By the distributive law, $j = j \wedge a = \bigvee_{d \in D} (j \wedge d)$. Since $j$ is join-irreducible, induction on the number of terms gives $j = j \wedge d$ for some $d \in D$. So $j \le d$, and $j \in D$.
:::

In @ex:mdi-sixty-represent, $J(L) = \{2, 4, 3, 5\}$ with $2 < 4$ as its only relation, and its down-sets are the twelve sets of @fig:mdi-representation.

::: example ex:mdi-seventy-two (The divisors of 72)
Let $L$ be the lattice of the divisors of $72 = 2^3 \cdot 3^2$. A divisor $n > 1$ is join-irreducible exactly when it is a prime power. Indeed, let $n = p^k$ with $p$ prime. The power of $p$ in $\operatorname{lcm}(a, b)$ is the larger of its powers in $a$ and $b$, so $n = \operatorname{lcm}(a, b)$ gives $n = a$ or $n = b$. If $n$ has two different prime factors, let $p^k$ be the full power of one of them in $n$. Then $n = \operatorname{lcm}(p^k, n/p^k)$, and both terms are less than $n$.

So $J(L) = \{2, 4, 8, 3, 9\}$. It consists of the two chains $2 < 4 < 8$ and $3 < 9$, with no relation between them. A down-set of $J(L)$ takes an initial part of each chain. From the first chain it takes $\varnothing$, $\{2\}$, $\{2, 4\}$ or $\{2, 4, 8\}$, and from the second $\varnothing$, $\{3\}$ or $\{3, 9\}$. So there are $4 \cdot 3 = 12$ down-sets, one for each divisor of $72$.

The map of @prop:mdi-finite-birkhoff sends $n = 2^\alpha 3^\beta$ to the set of the prime powers that divide $n$. This set holds the first $\alpha$ elements of $2 < 4 < 8$ and the first $\beta$ elements of $3 < 9$. For example, $12 \mapsto \{2, 4, 3\}$ and $18 \mapsto \{2, 3, 9\}$. The least common multiple $36$ goes to the union $\{2, 4, 3, 9\}$, and the greatest common divisor $6$ goes to the intersection $\{2, 3\}$.
:::

::: check chk:mdi-representation

1. List the join-irreducible elements of the divisors of $100$, and count the down-sets of $J(L)$.
2. Which homomorphisms of $N_5$ onto $\mathbf{2}$ are there?
:::
