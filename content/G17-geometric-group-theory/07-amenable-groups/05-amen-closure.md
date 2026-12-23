---
title: Which groups are amenable?
---

To test a group with finite sets we need a good picture of the group. With measures we can build new amenable groups from old ones without any picture.

::: theorem thm:amen-closure (Closure properties)
Let $G$ be a group.

1. If $G$ is amenable, then each subgroup $H$ of $G$ is amenable.
2. If $G$ is amenable and $N$ is a normal subgroup, then $G/N$ is amenable.
3. If $N$ is a normal subgroup and $N$ and $G/N$ are amenable, then $G$ is amenable.
4. Let $G$ be a union of amenable subgroups such that any two of them lie in a third one. Then $G$ is amenable.
:::

::: proof
Let $\mu$ be an invariant measure on $G$ in parts 1 and 2.

*1.* Choose a set $R$ with one element in each coset $Hx$, so each element of $G$ is $yr$ with unique $y \in H$ and $r \in R$. For $A \subseteq H$ put $\nu(A) = \mu(AR)$. Disjoint sets $A, A' \subseteq H$ have disjoint sets $AR$ and $A'R$. Also $HR = G$ and $(hA)R = h(AR)$. So $\nu$ is an invariant measure on $H$.

*2.* Let $\pi \colon G \to G/N$ be the projection. Then $\nu(B) = \mu(\pi^{-1}(B))$ is an invariant measure on $G/N$, since $\pi^{-1}(\pi(g)B) = g\pi^{-1}(B)$.

*3.* Let $\nu$ and $\lambda$ be invariant measures on $N$ and $G/N$. For $A \subseteq G$ and $g \in G$ put $f_A(g) = \nu(g^{-1}A \cap N)$, the part of the coset $gN$ that $A$ fills. For $n \in N$ we have $(gn)^{-1}A \cap N = n^{-1}(g^{-1}A \cap N)$, so $f_A(gn) = f_A(g)$. Hence $f_A$ is a bounded function on $G/N$, and we define
$$ \mu(A) = \int_{G/N} f_A \, d\lambda . $$ {#eq:amen-extension}
If $A$ and $A'$ are disjoint, then $f_{A \cup A'} = f_A + f_{A'}$, so $\mu$ is additive, and $f_G = 1$ gives $\mu(G) = 1$. For $u \in G$ we have $f_{uA}(g) = \nu(g^{-1}uA \cap N) = f_A(u^{-1}g)$. By @lem:amen-integral the integral of this function over $G/N$ is the same as that of $f_A$. So $\mu(uA) = \mu(A)$.

*4.* Let $K$ be a finitely generated subgroup of $G$. Each of its generators lies in one of the given subgroups, so all of them lie in a common one. By part 1 the group $K$ is amenable. Now use @prop:amen-local.
:::

::: corollary cor:amen-solvable (Solvable groups)
Each solvable group is amenable. More generally, a group is amenable if it has a solvable subgroup of finite index.
:::

::: proof
A finitely generated abelian group has polynomial growth, so it is amenable (@prop:amen-growth). By @prop:amen-local each abelian group is amenable. A solvable group has a series $G = G_0 \supseteq G_1 \supseteq \dots \supseteq G_n = 1$ in which each $G_{i+1}$ is normal in $G_i$ with an abelian quotient (@def:solv-solvable). Go from $G_n$ up to $G_0$ with part 3 of @thm:amen-closure.

Let $H$ be a solvable subgroup of finite index in $G$. The intersection $N$ of the conjugates $gHg^{-1}$ is normal, and it has finite index since there are finitely many conjugates. It is solvable as a subgroup of $H$ (@thm:solv-closure). The finite group $G/N$ is amenable, so $G$ is.
:::

::: corollary cor:amen-free-subgroup (Free subgroups)
A group with a free subgroup of rank $2$ is not amenable.
:::

::: proof
Otherwise $F_2$ would be amenable by part 1 of @thm:amen-closure, but $h = 2$ for $F_2$ (@ex:amen-first).
:::

::: example ex:amen-list (Groups that we know)
The lamplighter group $L_2$ and $BS(1, 2)$ are solvable, so they are amenable. For $L_2$ we saw the sets, and for $BS(1, 2)$ you find them in @exr:amen-solvable-sets. These groups have exponential growth. The group $SL(2, \mathbb{Z})$ has a free subgroup of rank $2$ (@ex:hypg-sanov), so it is not amenable. The same holds for each hyperbolic group that is infinite and does not contain $\mathbb{Z}$ as a subgroup of finite index (@thm:hypg-free-subgroup). An example is the fundamental group of a closed surface of genus at least $2$.
:::

## The elementary groups

Which groups do we get if we start from the simplest amenable groups and use only the four operations?

::: definition def:amen-elementary (Elementary amenable group)
Call a class of groups closed if it contains, with its members, all isomorphic groups, all subgroups, quotients and extensions of members, and all unions of members as in part 4 of @thm:amen-closure. An **elementary amenable group** is a group that belongs to each closed class that contains all finite groups and all abelian groups.
:::

The amenable groups form such a class, so each elementary amenable group is amenable. Solvable groups are elementary amenable. Is each amenable group elementary amenable? Day noted in 1957 that this was not known [@day1957]. The answer is no: Grigorchuk's group $\mathfrak{G}$ is amenable by its growth. But a finitely generated elementary amenable group in which each element has finite order is finite, and $\mathfrak{G}$ is an infinite group of this kind (@thm:grow-grigorchuk). @exr:amen-chou has the proof. @fig:amen-map puts the classes in order.

::: figure fig:amen-map {fig=g17-amen-map width=1.0}
Classes of finitely generated groups, each inside the next one, with one example that is not in the class before. To the right of the line the groups are not amenable. Most of them that we know have a free subgroup of rank $2$, and Section 7.8 has some that do not. The group $A_5 \wr \mathbb{Z}$ is the lamplighter group with lamps in $A_5$ in place of $\mathbb{Z}/2$, and $B(2, 665)$ is a group of Adian from Section 7.8.
:::

::: check chk:amen-closure
1. Is the group of all permutations of $\mathbb{N}$ that move only finitely many numbers amenable? Is it finitely generated?
2. Let $G$ be the union of an increasing sequence of groups that are all not amenable. Is $G$ always not amenable?
3. In part 3 of the theorem let $G = \mathbb{Z}$ and $N = 2\mathbb{Z}$. Which measure of the set of the multiples of $4$ does @eq:amen-extension give?
:::
