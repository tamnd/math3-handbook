---
title: Twisted wreath products
---

One shape of the stabilizer is left: $N_x = 1$. Can the socle $T^k$ of a primitive group be regular? By @lem:onan-maximal-invariant we need a group $K = G_x$ that acts on $T^k$ and leaves no subgroup except $1$ and $T^k$ in place. This is much to ask, and the first published lists of the types overlooked that it can happen. The construction is due to B. H. Neumann [@neumann1963].

## The construction

In the usual wreath product a group $K$ only permutes the factors of $T^k$. Now an element of $K$ that maps a factor to itself may also act on this factor by an automorphism. We prescribe these automorphisms for one factor.

::: definition def:onan-twisted (Twisted wreath product) {lean="none: not in Mathlib"}
Let $T$ and $K$ be groups, $L \le K$ and $\varphi \colon L \to \operatorname{Aut}(T)$ a homomorphism. Let $N$ be the set of all functions $f \colon K \to T$ with
$$
f(ab) = \varphi(b)^{-1}(f(a)) \qquad \text{for all } a \in K, \ b \in L .
$$ {#eq:onan-twisted-functions}
It is a group with the product of values. The group $K$ acts on $N$ by $(a \cdot f)(c) = f(a^{-1}c)$. The semidirect product $N \rtimes K$ is the **twisted wreath product** of $T$ and $K$ with respect to $\varphi$. We write $T \wr_\varphi K$ for it. The group $N$ is its *base group*.
:::

The condition @eq:onan-twisted-functions is consistent, because $\varphi(bb')^{-1} = \varphi(b')^{-1}\varphi(b)^{-1}$. If $f \in N$ and $a \in K$, then $a \cdot f$ lies in $N$, since $f(a^{-1}cb) = \varphi(b)^{-1}(f(a^{-1}c))$.

Let $r_1 = 1, r_2, \dots, r_k$ represent the cosets $aL$ of $L$ in $K$. A function $f \in N$ is determined by the values $f(r_1), \dots, f(r_k)$, and they can be chosen freely. So $N \cong T^k$ with $k = |K : L|$. Let $T_i$ be the group of the $f \in N$ that are $1$ outside the coset $r_iL$. Then $N = T_1 \times \dots \times T_k$, and $a \in K$ maps $T_i$ to $T_j$ if $ar_iL = r_jL$. So $K$ permutes the factors as it permutes the cosets of $L$. The map $f \mapsto f(1)$ is an isomorphism from $T_1$ to $T$. For $b \in L$ we have
$$
(b \cdot f)(1) = f(b^{-1}) = \varphi(b)(f(1)) ,
$$ {#eq:onan-twisted-value}
so $L$ acts on $T_1$ by $\varphi$. @fig:onan-twisted shows this.

::: figure fig:onan-twisted {fig=a15-onan-twisted width=0.85}
A function $f$ in the base group. Each column is a coset $r_iL$, and its lowest point is $r_i$. The value at $r_i$ is free, and it determines the other values in the column by $\varphi$. An element $a \in K$ permutes the columns. An element of $L$ maps the first column to itself and changes the value at $1$ by an automorphism of $T$.
:::

If $\varphi$ is trivial, the functions in $N$ are constant on the cosets, and we get the usual wreath product. This case does not lead to primitive groups, see @exr:onan-trivial-twist.

The group $G = T \wr_\varphi K$ acts on the cosets of $K$. Since $N$ is a complement of $K$, we can name the points by the elements of $N$: the element $fa$ with $f \in N$ and $a \in K$ sends $g \in N$ to $f \, (a \cdot g)$. So the degree is $|T|^k$, and $N$ acts by left translations.

## When it is primitive

::: theorem thm:onan-twisted (Primitive twisted wreath products) {lean="none: not in Mathlib"}
Let $T$ be a finite nonabelian simple group.

1. Let $G = T \wr_\varphi K$ with $k = |K : L|$. In the action of $G$ on the cosets of $K$ the base group $N \cong T^k$ is regular. The action is faithful if and only if $\ker \varphi$ contains no normal subgroup of $K$ other than $1$.
2. Suppose in part 1 that $L$ is a maximal subgroup of $K$ and that $\operatorname{Inn}(T) \le \varphi(L)$. Then the action is primitive if and only if $\varphi$ is not the restriction of a homomorphism $K \to \operatorname{Aut}(T)$.
3. Conversely, let $G$ act transitively on $X$ with a regular normal subgroup $N = T_1 \times \dots \times T_k$, where all $T_i$ are isomorphic to $T$ and $G$ permutes them transitively. Let $x \in X$, $K = G_x$ and $L = N_K(T_1)$. Let $\varphi \colon L \to \operatorname{Aut}(T_1)$ be the action by conjugation. Then there is an isomorphism from $G$ to $T_1 \wr_\varphi K$ that maps $N$ to the base group and is the identity on $K$. With this isomorphism the actions on $X$ and on the cosets of $K$ are equivalent.
:::

::: proof
1. We saw that $N$ acts by left translations, so it is regular. The kernel $R$ of the action lies in $K$, and it fixes each $g \in N$. So $R = C_K(N)$. An element $a \in R$ maps $T_1$ to itself, so $a \in L$, and by @eq:onan-twisted-value $a \in \ker \varphi$. So $R$ is a normal subgroup of $K$ in $\ker \varphi$. Conversely, let $R_0 \trianglelefteq K$ with $R_0 \le \ker \varphi$. For $a \in R_0$ and $c \in K$ we have $a^{-1}c = c \cdot c^{-1}a^{-1}c$, and $c^{-1}a^{-1}c \in \ker \varphi$. So $f(a^{-1}c) = f(c)$ for all $f \in N$, and $a$ acts as the identity.

2. By @lem:onan-maximal-invariant we look for $K$-invariant subgroups $J$ of $N$. Let $J \ne 1$ be one, and let $J(1) = \{f(1) : f \in J\}$. By @eq:onan-twisted-value the subgroup $J(1)$ of $T$ is mapped to itself by $\varphi(L)$. As $\varphi(L)$ contains $\operatorname{Inn}(T)$, it is normal in $T$. If $J(1) = 1$, then $f(a) = (a^{-1} \cdot f)(1) = 1$ for all $f \in J$ and $a \in K$, so $J = 1$. Hence $J(1) = T$. As $K$ permutes the factors transitively, $J$ is a subdirect product of $T_1, \dots, T_k$. By @lem:onan-scott it is a product of full diagonal subgroups for a partition of the factors. The partition is unique, so $K$ preserves it. As $L$ is maximal, $K$ is primitive on the $k$ factors, where $k \ge 2$. So there are two cases. If each block is a single factor, then $J = N$. If there is only one block, then $J$ is a full diagonal subgroup. We show that this second case occurs if and only if $\varphi$ extends to $K$.

Let $J$ be a $K$-invariant full diagonal subgroup. Then $f \mapsto f(1)$ is an isomorphism $J \to T$. So for $a \in K$ there is an automorphism $\psi(a)$ of $T$ with $\psi(a)(f(1)) = (a \cdot f)(1)$ for all $f \in J$. The map $\psi \colon K \to \operatorname{Aut}(T)$ is a homomorphism, and $\psi(b) = \varphi(b)$ for $b \in L$ by @eq:onan-twisted-value. Conversely, let $\psi \colon K \to \operatorname{Aut}(T)$ be a homomorphism that extends $\varphi$. For $t \in T$ let $f_t(a) = \psi(a)^{-1}(t)$. Then $f_t(ab) = \varphi(b)^{-1}(f_t(a))$ for $b \in L$, so $f_t \in N$. Moreover
$$
(c \cdot f_t)(a) = \psi(c^{-1}a)^{-1}(t) = \psi(a)^{-1}(\psi(c)(t)) = f_{\psi(c)(t)}(a) .
$$ {#eq:onan-invariant-diagonal}
So the group of all $f_t$ is $K$-invariant. It is isomorphic to $T$, so it is not $1$, and it is not $N$ because $k \ge 2$.

3. As $N$ is regular, $G = NK$ and $N \cap K = 1$. Let $p_1 \colon N \to T_1$ be the projection. For $n \in N$ define $f_n \colon K \to T_1$ by $f_n(a) = p_1(a^{-1}na)$. An element $b \in L$ maps $T_1$ to itself and permutes the other factors, so $p_1(b^{-1}mb) = b^{-1}p_1(m)b$ for $m \in N$. With $m = a^{-1}na$ this gives $f_n(ab) = \varphi(b)^{-1}(f_n(a))$. So $f_n$ lies in the base group $N'$ of $T_1 \wr_\varphi K$. The map $n \mapsto f_n$ is a homomorphism. If $f_n = 1$, then for each $a \in K$ the component of $n$ in $aT_1a^{-1}$ is $1$. Since $G = NK$ and $N$ normalizes each factor, $K$ permutes the factors transitively. So $n = 1$. By the orbit-stabilizer theorem $|K : L| = k$, so $|N'| = |T|^k = |N|$, and $n \mapsto f_n$ is an isomorphism $N \to N'$. For $c \in K$ we have
$$
f_{cnc^{-1}}(a) = p_1(a^{-1}cnc^{-1}a) = f_n(c^{-1}a) = (c \cdot f_n)(a) .
$$
So the map $na \mapsto f_na$ from $G = N \rtimes K$ to $N' \rtimes K$ is an isomorphism. It maps the stabilizer $K$ of $x$ to $K$, and by @prop:prim-cosets the actions are equivalent.
:::

In part 2 the conditions on $L$ and $\varphi(L)$ are hypotheses. We do not claim that each primitive twisted wreath product satisfies the first one. If $L$ is not maximal in $K$, partitions with larger blocks can occur, and one must test more invariant subgroups.

Part 2 also does not say that $N$ is the whole socle. Let $K = T \wr S_k$ with $k \ge 2$, and let $T_1$ be the first factor of the base group of $K$. Let $L = N_K(T_1)$, and let $\varphi$ be the action of $L$ on $T_1$. Then $T \wr_\varphi K$ is primitive by part 2, but one can show that its socle is $T^{2k}$.

::: definition def:onan-twisted-type (Twisted wreath type) {lean="none: not in Mathlib"}
A primitive group is of *twisted wreath type* if its socle is a regular group $N \cong T^k$ with a nonabelian simple group $T$ and $k \ge 2$.
:::

Such a group has only one minimal normal subgroup. If there were two, their product $N$ would have order $|X|^2$ and would not be regular. So $G$ permutes the factors transitively, and part 3 shows that $G$ is a twisted wreath product.

::: example ex:onan-twisted-a6 (The group with $A_6$ and $A_5$)
Let $T = A_5$, let $K = A_6$, and let $L \cong A_5$ be the stabilizer of the point $6$. Let $\varphi(b) = c_b$ be the conjugation by $b \in L$ on $T = L$. We check the hypotheses. The group $L$ is maximal in $K$, because $A_6$ is primitive on 6 points. We have $\varphi(L) = \operatorname{Inn}(T)$ and $\ker \varphi = 1$. A homomorphism $\psi \colon A_6 \to \operatorname{Aut}(A_5)$ has the kernel $1$ or $A_6$. The kernel is not $1$, because $\operatorname{Aut}(A_5)$ has only 120 elements. So $\psi$ is trivial, and it does not extend $\varphi$. Hence $G = A_5 \wr_\varphi A_6$ is primitive. The action is faithful by part 1.

Is the base group $N$ the whole socle? As $K$ permutes the factors transitively, $N$ is a minimal normal subgroup. If there were a second one, then $|G| \ge |N|^2 = 60^{12}$ by @thm:prim-two-minimal. But $|G| = 60^6 \cdot 360$. So $N$ is the socle, and $G$ is of twisted wreath type. Its degree and order are
$$
60^6 = 46656000000 \qquad \text{and} \qquad 60^6 \cdot 360 = 16796160000000 .
$$ {#eq:onan-smallest-twisted}
The program multiplies in this group without its points. The test `TestTwisted` checks the rules of the definition for random elements.
:::

```go file=examples/A15/onan/twisted.go region=twisted
// Value returns f(c) for any c in K. It writes c = rb with b in L.
func (w *TwistedWreath) Value(f []int, c int) int {
    i := w.at[c]
    b := w.K.Mul(w.K.Inv(w.reps[i]), c)
    return w.phi[b].Inv()[f[i]]
}

// Act returns the function c -> f(a^{-1}c).
func (w *TwistedWreath) Act(a int, f []int) []int {
    out := make([]int, len(f))
    for i, r := range w.reps {
        out[i] = w.Value(f, w.K.Mul(w.K.Inv(a), r))
    }
    return out
}

// Mul returns the product (f, a)(g, b) = (f * a(g), ab).
func (w *TwistedWreath) Mul(x, y Elem) Elem {
    g := w.Act(x.A, y.F)
    for i := range g {
        g[i] = w.T.Mul(x.F[i], g[i])
    }
    return Elem{g, w.K.Mul(x.A, y.A)}
}
```

## A regular socle needs six factors

The example has $k = 6$. We now show that fewer factors are impossible, if we may use [[schreier-conjecture|Schreier's conjecture]]. The same argument answers the question of Section 10.4 for one factor.

::: proposition prop:onan-inner (Regular socles) {lean="none: not in Mathlib"}
Assume Schreier's conjecture, that $\operatorname{Out}(T)$ is solvable for each finite simple group $T$. Let $G \le \operatorname{Sym}(X)$ be primitive, and suppose that $N = \operatorname{Soc}(G) = T_1 \times \dots \times T_k$ is nonabelian and regular. Let $K = G_x$, $L = N_K(T_1)$, and let $\varphi \colon L \to \operatorname{Aut}(T_1)$ be the action by conjugation. Then $\operatorname{Inn}(T_1) \le \varphi(L)$ and $k \ge 6$.
:::

If $\varphi(L)$ contains no inner automorphism except $1$, the conjecture makes $\varphi(L)$ solvable. Then coprime action produces an invariant Sylow subgroup, which a primitive group does not allow. After this we count how large a permutation group must be to contain $T$ in a point stabilizer.

::: proof
As we saw after @def:onan-twisted-type, a regular socle is a minimal normal subgroup of $G$, also for $k = 1$. So $K$ permutes the factors transitively.

*Step 1: $1$ and $T_1$ are the only $\varphi(L)$-invariant subgroups of $T_1$.* Let $R$ be another one. For $a \in K$ the group $aRa^{-1}$ depends only on the coset $aL$. The product of these $k$ groups is a $K$-invariant subgroup of $N$, and it is neither $1$ nor $N$. This contradicts part 3 of @lem:onan-maximal-invariant.

*Step 2: $\operatorname{Inn}(T_1) \le \varphi(L)$.* Let $A = \varphi(L)$. The set of all $t \in T_1$ with $c_t \in A$ is an $A$-invariant subgroup, by @eq:gfit-inner-conjugate. So it is $T_1$ or $1$. In the first case we are done. Suppose that it is $1$. Then $A \cap \operatorname{Inn}(T_1) = 1$, so $A$ is isomorphic to a subgroup of $\operatorname{Out}(T_1)$. By Schreier's conjecture $A$ is solvable. We have $A \ne 1$, since for $A = 1$ each subgroup of $T_1$ is invariant.

Let $M$ be a minimal normal subgroup of $A$. It is solvable, so it is an $r$-group for a prime $r$ (@thm:prim-minimal-normal, @lem:solv-simple). The group $C = C_{T_1}(M)$ is $A$-invariant, because $M$ is normal in $A$. It is not $T_1$, since $M \ne 1$. So $C = 1$. The $r$-group $M$ acts on the set $T_1$, and the number of its fixed points is $|C| = 1$. By @prop:act-fixed-points-mod-p $|T_1| \equiv 1 \pmod r$. So $r$ does not divide $|T_1|$, and $M$ acts coprimely on $T_1$.

Let $s$ be a prime divisor of $|T_1|$. By part 1 of @thm:schz-coprime-action there is an $M$-invariant Sylow $s$-subgroup $S$ of $T_1$, and $C$ permutes all such subgroups transitively. As $C = 1$, there is only one. For $a \in A$ the group $a(S)$ is a Sylow $s$-subgroup, and it is invariant under $aMa^{-1} = M$. So $a(S) = S$. Hence $S$ is $A$-invariant. It is not $1$, and it is not $T_1$, since a nonabelian simple group is not an $s$-group. This contradicts Step 1.

*Step 3: the group $B$ of the elements of $K$ that normalize all $T_i$ is solvable.* An element $b \in B$ acts on each $T_i$ by an automorphism. This gives a homomorphism $B \to \operatorname{Out}(T_1) \times \dots \times \operatorname{Out}(T_k)$. Let $b$ lie in its kernel. Then $b$ acts on $T_i$ as the conjugation by some $t_i \in T_i$. With $n = t_1 \cdots t_k$ the element $n^{-1}b$ centralizes $N$, and $C_G(N) = 1$ by @prop:onan-embedding. So $b = n \in N \cap K = 1$. Hence $B$ is isomorphic to a subgroup of a product of groups $\operatorname{Out}(T_i)$, and by the conjecture it is solvable.

*Step 4: $k \ge 6$.* By Step 2 a quotient of $L$ has a subgroup isomorphic to $T_1$, so $L$ is not solvable. Moreover $B \le L$, and $L/B$ is not solvable by Step 3 (@thm:solv-closure). The group $L/B$ acts faithfully on the factors $T_1, \dots, T_k$ and fixes $T_1$. So it is a subgroup of $S_{k-1}$. By @thm:solv-sn the groups $S_m$ with $m \le 4$ are solvable. Hence $k - 1 \ge 5$.
:::

So, under Schreier's conjecture, the degree of a primitive group of twisted wreath type is at least $60^6$, because $60$ is the smallest order of a nonabelian simple group (@prop:syl-not-simple). By @ex:onan-twisted-a6 the bound is attained. The case $k = 1$ is excluded as well: the socle of a primitive group of almost simple type is not regular.

The hypothesis that $N$ is the whole socle is necessary. In $A_5 \times A_5$ on 60 points each of the two factors is a regular minimal normal subgroup, and each is a single simple group.

::: check chk:onan-twisted
1. Take $T = A_5$, $K = S_5$ and $L = A_5$ in @def:onan-twisted, with $\varphi(b) = c_b$. Why is the action on $60^2$ points not primitive?
2. Let $T$ and $L$ be as in @ex:onan-twisted-a6, but $K = A_7$ and $L$ the stabilizer of two points. Is $L$ maximal in $K$?
3. Where does the proof of @prop:onan-inner use that $G$ is primitive?
:::
