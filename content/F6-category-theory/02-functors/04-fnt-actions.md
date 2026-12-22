---
title: Group actions as functors
---

A functor out of a small category is a picture of that category drawn in another one. When the small category is a group, the picture is a group action. When it is a poset, the picture is a family of sets with maps between them. This section reads both as functors.

## Actions

Let $G$ be a group and $\mathsf{B}G$ its category with one object $\ast$ (@ex:cat-monoid-category). A functor $F \colon \mathsf{B}G \to \mathsf{Set}$ gives a set $X = F(\ast)$ and, for each $g \in G$, a map $F(g) \colon X \to X$.

::: proposition prop:fnt-actions (Actions are functors)
Let $G$ be a group. A functor $F \colon \mathsf{B}G \to \mathsf{Set}$ is the same as an action of $G$ on the set $X = F(\ast)$ (A3, @def:act-action): the action is $g \cdot x = F(g)(x)$, and the functor is $F(g) = (x \mapsto g \cdot x)$.
:::

::: proof
The laws of a functor are $F(1) = 1_X$ and $F(gh) = F(g) \circ F(h)$. Applied to $x$, they read $1 \cdot x = x$ and $(gh) \cdot x = g \cdot (h \cdot x)$, the two axioms of an action. Each $F(g)$ is a bijection, with inverse $F(g^{-1})$, by @prop:fnt-preserves-iso.
:::

::: lean prop:fnt-actions
:::

@fig:fnt-action draws the action of $S_3$ on $\{1, 2, 3\}$ in this way. The functor sends the one object to the set of three points, and each element to the permutation that it is.

::: figure fig:fnt-action {fig=f6-fnt-action width=0.85}
The action of $S_3$ on three points as a functor $\mathsf{B}S_3 \to \mathsf{Set}$. Left: the one object $\ast$ and two of its six morphisms, $s = (1\,2)$ and $t = (1\,2\,3)$. Right: the image of $\ast$, the set $\{1, 2, 3\}$, with $s$ drawn in black and $t$ in the accent colour as maps of the points. The program checks $F(gh) = F(g) \circ F(h)$ for all $36$ pairs.
:::

The same reading works with other targets.

::: example ex:fnt-actions (Functors out of a group)
1. A functor $\mathsf{B}G \to \mathsf{Vect}_K$ gives a space $V$ and a linear isomorphism $\rho(g)$ of $V$ for each $g$, with $\rho(gh) = \rho(g)\rho(h)$. This is a linear representation of $G$, a homomorphism $G \to \mathrm{GL}(V)$. For $V = K^n$ it is a homomorphism $G \to \mathrm{GL}_n(K)$.
2. A functor $\mathsf{B}G \to \mathsf{Top}$ is an action of $G$ on a space by homeomorphisms, as when $\mathbb{Z}$ acts on $\mathbb{R}$ by translations.
3. A functor $\mathsf{B}\mathbb{Z} \to \mathsf{Set}$ is fixed by the bijection $F(1)$, since $F(n) = F(1)^n$. So it is a set with one bijection of it. A functor $\mathsf{B}(\mathbb{N}, +) \to \mathsf{Set}$ is a set with one map of it to itself, which need not be a bijection.
4. A functor $\mathsf{B}G \to \mathsf{B}H$ is a homomorphism $G \to H$, by part 4 of @ex:fnt-functors. A functor $\mathsf{B}G \to \mathsf{Grp}$ is an action of $G$ on a group $N$ by automorphisms, the data of a semidirect product $N \rtimes G$.
:::

## Diagrams of sets

Let $P$ be a poset, seen as a category. A functor $F \colon P \to \mathsf{Set}$ gives a set $F(p)$ for each $p \in P$, and a map $F(p) \to F(q)$ whenever $p \le q$. The laws say that the map for $p \le p$ is the identity, and that the map for $p \le r$ is the composite of the maps for $p \le q$ and $q \le r$. So all the paths of maps from $F(p)$ to $F(r)$ agree.

::: example ex:fnt-diagrams (Functors out of a poset)
1. The poset $\mathbb{N}$ with its usual order. A functor $\mathbb{N} \to \mathsf{Set}$ is a sequence of sets and maps
$$ X_0 \xrightarrow{f_0} X_1 \xrightarrow{f_1} X_2 \xrightarrow{f_2} \cdots , $$
since the map for $m \le n$ must be the composite $f_{n-1} \circ \dots \circ f_m$. Any sequence of maps gives a functor in this way.
2. The category $\mathsf{2}$. A functor $\mathsf{2} \to \mathsf{Set}$ is one map $X_0 \to X_1$.
3. The poset of the open sets of a space $X$, ordered by inclusion. The rule that sends $U$ to the set of continuous functions $U \to \mathbb{R}$, and $V \subseteq U$ to the restriction from $U$ to $V$, reverses the order. So it is a functor from the opposite of this poset to $\mathsf{Set}$. Chapter 12 calls such a functor a presheaf.
:::

In each case a functor out of a small category $\mathcal{I}$ is a diagram of the shape $\mathcal{I}$ in the target. Chapter 5 takes limits of such diagrams.

::: check chk:fnt-actions
1. Which functor $\mathsf{B}G \to \mathsf{Set}$ gives the action of $G$ on itself by left multiplication? On itself by conjugation?
2. A functor $\mathsf{B}(\mathbb{Z}/2) \to \mathsf{Set}$ is a set with what extra structure?
3. Let $F \colon \mathbb{N} \to \mathsf{Set}$ have $F(n) = \{0, 1, \dots, n\}$ and the inclusions as maps. What is the map for $2 \le 5$?
:::
