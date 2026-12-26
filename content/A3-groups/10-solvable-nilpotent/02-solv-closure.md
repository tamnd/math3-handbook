---
title: Subgroups, quotients and extensions
---

The group $S_4$ is solvable, and so is each of its subgroups: $D_4$ has the derived series $8, 2, 1$, and $A_4$ has $12, 4, 1$. Its quotient $S_4/V \cong S_3$ is solvable too. In the other direction, $S_4$ is built from the solvable normal subgroup $A_4$ and the solvable quotient $S_4/A_4 \cong \mathbb{Z}/2$. This section shows that solvability always passes down to subgroups and quotients, and up from a normal subgroup and its quotient to the whole group.

## The closure theorem

::: theorem thm:solv-closure (Closure properties)
Let $G$ be a group, $H$ a subgroup of $G$ and $N$ a normal subgroup of $G$.

1. If $G$ is solvable, then $H$ is solvable.
2. If $G$ is solvable, then $G/N$ is solvable.
3. If $N$ and $G/N$ are solvable, then $G$ is solvable.
:::

::: proof
We use @prop:solv-derived-criterion in each part.

1. Each commutator of two elements of $H$ is a commutator in $G$, so $H' \subseteq G'$. By induction on $i$, $H^{(i)} \subseteq G^{(i)}$: if $H^{(i)} \subseteq G^{(i)}$, then $H^{(i+1)} = (H^{(i)})' \subseteq (G^{(i)})' = G^{(i+1)}$. If $G^{(n)} = \{e\}$, then $H^{(n)} = \{e\}$.
2. Let $\pi \colon G \to G/N$ be the quotient map. It maps commutators to commutators, $\pi([a, b]) = [\pi(a), \pi(b)]$, and every commutator of $G/N$ is of this form since $\pi$ is onto. So $\pi(G') = (G/N)'$. By induction, $\pi(G^{(i)}) = (G/N)^{(i)}$ for every $i$. If $G^{(n)} = \{e\}$, then $(G/N)^{(n)} = \pi(\{e\})$ is trivial.
3. Let $(G/N)^{(m)}$ be trivial and $N^{(k)} = \{e\}$. As in part 2, $\pi(G^{(m)}) = (G/N)^{(m)}$ is trivial, so $G^{(m)} \subseteq N$. As in part 1, $G^{(m+k)} = (G^{(m)})^{(k)} \subseteq N^{(k)} = \{e\}$.
:::

::: lean thm:solv-closure
:::

Part 3 says that solvable groups are closed under extensions: if a group is built from a solvable normal subgroup and a solvable quotient, it is solvable. The proof also bounds the derived length of $G$ by the sum of the derived lengths of $N$ and $G/N$.

::: corollary cor:solv-product (Products)
Let $H$ and $K$ be groups. The direct product $H \times K$ is solvable exactly when $H$ and $K$ are solvable. Every semidirect product $N \rtimes_\varphi H$ of two solvable groups $N$ and $H$ is solvable.
:::

::: proof
The subgroup $H \times \{e\}$ is normal in $H \times K$, it is isomorphic to $H$, and the quotient is isomorphic to $K$. If $H$ and $K$ are solvable, so is $H \times K$ by part 3 of @thm:solv-closure. If $H \times K$ is solvable, then its subgroups $H \times \{e\}$ and $\{e\} \times K$ are solvable by part 1. In $N \rtimes_\varphi H$ the pairs $(n, e)$ form a normal subgroup isomorphic to $N$, the quotient by it is isomorphic to $H$, and part 3 applies again.
:::

::: lean cor:solv-product
:::

So $S_4 \times D_5$ is solvable, and $S_5 \times \mathbb{Z}/2$ is not, since it has the subgroup $S_5 \times \{0\}$. A group that contains $A_5$ is never solvable, since $A_5$ is not.

## Groups of small order

The Sylow theorems of Chapter 5 often find a normal subgroup, and then @thm:solv-closure does the rest.

::: corollary cor:solv-pq (Orders pq and p squared q)
Let $p$ and $q$ be distinct primes. Every group of order $pq$, and every group of order $p^2 q$, is solvable.
:::

::: proof
Let $|G| = pq$, and say $p > q$. By the third Sylow theorem (@thm:syl-third), the number $n_p$ of Sylow $p$-subgroups divides $q$ and satisfies $n_p \equiv 1 \pmod p$. Since $q < p$, the only choice is $n_p = 1$. So the Sylow $p$-subgroup $P$ is normal (@cor:syl-normal-iff-unique). It has order $p$, and $G/P$ has order $q$. Both are cyclic, hence solvable, and $G$ is solvable by part 3 of @thm:solv-closure.

Let $|G| = p^2 q$. A group of order $p^2$ is abelian (@cor:act-order-p-squared), and a group of order $p$ or $q$ is cyclic. So it is enough to find a normal Sylow subgroup $P$ or $Q$, since then $G$ is an extension of an abelian group by an abelian group.

If $p > q$, then $n_p$ divides $q$ and $n_p \equiv 1 \pmod p$, so $n_p = 1$. Let $p < q$. Then $n_q$ divides $p^2$ and $n_q \equiv 1 \pmod q$, so $n_q$ is $1$, $p$ or $p^2$. The value $p$ is not possible, since $1 < p < q$. If $n_q = 1$ we are done. Suppose that $n_q = p^2$. Two distinct subgroups of prime order $q$ meet only in $e$, so $G$ has $p^2(q - 1)$ elements of order $q$. That leaves $p^2 q - p^2(q - 1) = p^2$ other elements. A Sylow $p$-subgroup has $p^2$ elements, none of order $q$, so it consists of exactly these $p^2$ elements. There is only one Sylow $p$-subgroup, and it is normal.
:::

The case $n_q = p^2$ does happen. In $A_4$, of order $12 = 2^2 \cdot 3$, there are four Sylow 3-subgroups, and the eight 3-cycles leave the four elements of $V$, the normal Sylow 2-subgroup.

The corollary covers many orders below 60: for example 6, 10, 12, 14, 15, 18, 20, 21, 22, 28, 33, 44, 45, 50 and 52. Groups of prime power order are solvable too. Burnside's theorem of @sec:solv-outlook covers every order with two prime factors, and then below 60 only the orders $30$ and $42$ remain; @exr:solv-below-sixty treats them. The order 60 is the first with three prime factors and a simple group, $A_5$.

::: check chk:solv-closure
1. Use @thm:solv-closure to show that every subgroup of $S_4$ is solvable, without listing the subgroups.
2. Why is $S_n$ not solvable for $n \geq 5$, using only that $A_5$ is not solvable?
3. Show that every group of order 75 is solvable.
:::
