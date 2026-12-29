---
title: Birkhoff's theorem
---

@sec:brk-down-sets went from a poset $P$ to the distributive lattice $J(P)$, and back from $J(P)$ to $P$ through the principal down-sets. This section starts from a finite distributive lattice $L$, finds the poset, and proves that $L$ is its lattice of down-sets.

For a finite lattice $L$, the set $\operatorname{Irr}(L)$ of the join-irreducible elements of $L$ carries the order of $L$. So it is a poset, and it is empty when $L$ has one element. With this name, @prop:brk-principal says that $\operatorname{Irr}(J(P)) \cong P$.

## The theorem

In a distributive lattice each join-irreducible element $j$ is *join-prime*: if $j \le y \vee z$, then $j \le y$ or $j \le z$. This is Step 5 of the proof of @thm:dml-kurosh-ore. The reason is short. From $j \le y \vee z$ and the distributive law we get $j = j \wedge (y \vee z) = (j \wedge y) \vee (j \wedge z)$. Since $j$ is join-irreducible, $j = j \wedge y$ or $j = j \wedge z$, that is, $j \le y$ or $j \le z$. By induction on the number of terms, $j \le y_1 \vee \dots \vee y_k$ with $k \ge 1$ gives $j \le y_i$ for some $i$.

::: theorem thm:brk-birkhoff (Birkhoff) {lean="none: Mathlib has the isomorphism as `OrderIso.lowerSetSupIrred` and the copy of a poset in its down-sets as `OrderIso.supIrredLowerSet`; planned for Math3/D13/Ch05Birkhoff.lean, which is not written yet"}
Let $L$ be a finite distributive lattice. The map
$$ \varphi : L \to J(\operatorname{Irr}(L)) , \qquad \varphi(x) = \{ j \in \operatorname{Irr}(L) : j \le x \} $$
is an isomorphism of lattices. If $Q$ is a finite poset with $J(Q) \cong L$, then $Q \cong \operatorname{Irr}(L)$. So $L$ is the lattice of down-sets of exactly one finite poset, up to isomorphism.
:::

::: proof
The set $\varphi(x)$ is a down-set of $\operatorname{Irr}(L)$: if $j' \le j$ and $j \le x$, then $j' \le x$.

The map $\varphi$ keeps the order in both directions. If $x \le y$, then each $j \le x$ satisfies $j \le y$, so $\varphi(x) \subseteq \varphi(y)$. Conversely, by Part 2 of @prop:dml-irreducible-join, $x$ is the join of $\varphi(x)$, where the join of the empty set is $\hat{0}$. So $\varphi(x) \subseteq \varphi(y)$ gives $x = \bigvee \varphi(x) \le \bigvee \varphi(y) = y$. In particular $\varphi$ is injective.

The map $\varphi$ is onto. Let $D$ be a down-set of $\operatorname{Irr}(L)$. If $D = \varnothing$, then $\varphi(\hat{0}) = \varnothing = D$, since a join-irreducible element is not $\hat{0}$. Let $D \ne \varnothing$, and put $x = \bigvee D$. Each element of $D$ lies below $x$, so $D \subseteq \varphi(x)$. Let $j \in \varphi(x)$. Then $j \le \bigvee D$, and $j$ is join-prime, so $j \le d$ for some $d \in D$. Since $D$ is a down-set, $j \in D$. So $\varphi(x) = D$.

A bijection between lattices that keeps the order in both directions is an isomorphism of lattices (@sec:dml-operations). This proves the first claim.

For the second claim, let $\psi : J(Q) \to L$ be an isomorphism. The definition of a join-irreducible element uses only the order and the joins, and $\psi$ keeps both. So $\psi$ maps $\operatorname{Irr}(J(Q))$ onto $\operatorname{Irr}(L)$, and it keeps the order in both directions on this set. By @prop:brk-principal, $Q \cong \operatorname{Irr}(J(Q))$. So $Q \cong \operatorname{Irr}(L)$. The first claim gives one poset, $\operatorname{Irr}(L)$, and the second claim shows that each finite poset $Q$ with $J(Q) \cong L$ is isomorphic to it.
:::

The theorem also holds in the smallest cases. If $L$ has one element, then $\operatorname{Irr}(L) = \varnothing$, and $J(\varnothing) = \{\varnothing\}$ has one element. If $L$ is a chain with two elements, then $\operatorname{Irr}(L)$ has one element. A lattice has at least one element in this chapter, so these are all the small cases.

We call @thm:brk-birkhoff **Birkhoff's representation theorem**. Stanley calls it the fundamental theorem for finite distributive lattices. He gives it to Birkhoff [@stanley2012, Theorem 3.4.1 and the notes to Chapter 3], with the reference [@birkhoff1933, Theorem 17.3].

Together with @prop:brk-principal, the theorem gives two maps that undo each other up to isomorphism:
$$ P \mapsto J(P) , \qquad L \mapsto \operatorname{Irr}(L) . $$
So the finite posets, up to isomorphism, and the finite distributive lattices, up to isomorphism, are in bijection. The poset $\operatorname{Irr}(L)$ is often much smaller than $L$: the $24$ divisors of $360$ need only the $6$ prime powers.

::: example ex:brk-zigzag-back (The zigzag, from the lattice)
Take the lattice $L$ of @fig:brk-irreducible, with eight elements, and forget that its elements are sets. It is distributive, since it is $J(Z)$. Its join-irreducible elements are the four elements that cover exactly one element. In the figure these are the marked points $\{a\}$, $\{c\}$, $\{c, d\}$ and $\{a, b, c\}$. Among them, $\{a\} < \{a, b, c\}$, $\{c\} < \{a, b, c\}$ and $\{c\} < \{c, d\}$, and there are no other relations. So $\operatorname{Irr}(L)$ is again the zigzag, as the theorem says. The map $\varphi$ sends the top element to all four, and the element $\{a, c\}$ to $\{\{a\}, \{c\}\}$.
:::

::: pitfall pit:brk-not-distributive (The map exists for each lattice)
The formula for $\varphi$ makes sense in each finite lattice, but the theorem needs the distributive law. In the diamond $M_3$, with $\hat{0} < a, b, c < \hat{1}$, the join-irreducible elements are $a$, $b$ and $c$, and they form an antichain. So $J(\operatorname{Irr}(M_3))$ has $8$ elements, and $\varphi$ is not onto. It does not keep joins: $\varphi(a \vee b) = \varphi(\hat{1}) = \{a, b, c\}$, but $\varphi(a) \cup \varphi(b) = \{a, b\}$. The step that fails is the join-prime step, since $a \le b \vee c$, but $a \not\le b$ and $a \not\le c$.
:::

The function `Birkhoff` of `examples/D13/downsets` computes $\varphi$. The list `irr` holds the join-irreducible elements, and `phi[x]` has the bit $i$ set when the element `irr[i]` lies below $x$:

```go file=examples/D13/downsets/lattice.go region=birkhoff
_, irr := l.Irr()
phi := make([]uint64, l.N)
for x := range l.N {
    for i, j := range irr {
        if l.Leq[j][x] {
            phi[x] |= 1 << uint(i)
        }
    }
}
```

The tests build $J(P)$ for each poset $P$ with at most $6$ elements, take $\operatorname{Irr}(J(P))$, and check that it is isomorphic to $P$. They also check that $\varphi$ is an isomorphism onto $J(\operatorname{Irr}(J(P)))$.

## Length and maximal chains

A finite distributive lattice $L$ inherits the rank and the maximal chains of $J(\operatorname{Irr}(L))$. We name the join-irreducible elements of $L$ with the numbers $1, \dots, n$, so that $J(\operatorname{Irr}(L))$ becomes a family of subsets of $\{1, \dots, n\}$.

::: corollary cor:brk-length (Length and maximal chains) {lean="none: Mathlib has the embedding into finite sets as `LatticeHom.birkhoffFinset` and the existence of such an embedding as `exists_birkhoff_representation`; planned for Math3/D13/Ch05Birkhoff.lean, which is not written yet"}
Let $L$ be a finite distributive lattice, and let $n = \lvert \operatorname{Irr}(L) \rvert$.

1. The lattice $L$ is isomorphic to a sublattice of $B_n$ that contains $\varnothing$ and $\{1, \dots, n\}$.
2. The lattice $L$ is graded of rank $n$. The rank of $x$ is the number of join-irreducible elements below or equal to $x$.
3. The number of maximal chains of $L$ is $e(\operatorname{Irr}(L))$.
:::

::: proof
By @thm:brk-birkhoff, $L \cong J(\operatorname{Irr}(L))$. By the text after @def:brk-down-sets, $J(\operatorname{Irr}(L))$ is a sublattice of the lattice of all subsets of $\operatorname{Irr}(L)$, and it contains $\varnothing$ and $\operatorname{Irr}(L)$. It is graded of rank $n$, with the size of a down-set as its rank. Under $\varphi$ the rank of $x$ is $\lvert \varphi(x) \rvert$. Part 3 is @prop:brk-maximal-chains for the poset $\operatorname{Irr}(L)$. An isomorphism maps maximal chains to maximal chains, so the count is the same in $L$.
:::

For a lattice with one element, $n = 0$: the sublattice is $\{\varnothing\}$, the rank is $0$, and there is one maximal chain, since $e(\varnothing) = 1$.

For $B_n$ the length and the number of join-irreducible elements are both $n$. For a chain with $k + 1$ elements, both are $k$.

::: example ex:brk-360 (The divisors of $360$, again)
In @fig:brk-divisors, $\operatorname{Irr}(D_{360})$ is the union of three chains with $3$, $2$ and $1$ elements, with no relations between them. By @cor:brk-length, $D_{360}$ is graded of rank $6$, and the rank of a divisor is the number of prime powers that divide it. For $60 = 2^2 \cdot 3 \cdot 5$ the rank is $4$. A linear extension of $\operatorname{Irr}(D_{360})$ is a word with three letters $2$, two letters $3$ and one letter $5$: the $k$-th letter $2$ stands for $2^k$. So $D_{360}$ has
$$ e(\operatorname{Irr}(D_{360})) = \frac{6!}{3! \, 2! \, 1!} = 60 $$
maximal chains. A maximal chain multiplies by one prime at each step, from $1$ to $360$, and the word lists these primes. The tests of `examples/D13/downsets` count the chains from $1$ to $360$ in the lattice of divisors and find $60$ chains of length $6$, and none longer.
:::

::: check chk:brk-theorem

1. Find $\operatorname{Irr}(D_{12})$ for the divisor lattice $D_{12}$, and list the down-sets of this poset. Match them with the six divisors of $12$.
2. Use @cor:brk-length to find the rank and the number of maximal chains of the square with a new top from @sec:brk-opening.
3. Compute $\varphi$ for the pentagon $N_5$ with $\hat{0} < a < c < \hat{1}$ and $\hat{0} < b < \hat{1}$. Is $\varphi$ injective? Is it onto $J(\operatorname{Irr}(N_5))$?
:::
