---
title: Dualities
---

Some of the most useful equivalences reverse the arrows. A space and its dual, a set and its power set, a group and its characters: in each case a map one way gives a map the other way.

## Dual equivalences

::: definition def:eqv-dual (Dual equivalence)
A **dual equivalence** between $\mathcal{C}$ and $\mathcal{D}$ is an equivalence of categories $\mathcal{C}^{\mathrm{op}} \simeq \mathcal{D}$. Then $\mathcal{C}$ and $\mathcal{D}$ are **dually equivalent**.
:::

::: lean def:eqv-dual
:::

Written out, a dual equivalence is a pair of contravariant functors $F \colon \mathcal{C} \to \mathcal{D}$ and $G \colon \mathcal{D} \to \mathcal{C}$ with natural isomorphisms $1_{\mathcal{C}} \cong G \circ F$ and $1_{\mathcal{D}} \cong F \circ G$. The composite of two contravariant functors is covariant, so both composites are functors in the usual sense. By the criterion, a contravariant functor is part of a dual equivalence exactly when each map $\mathcal{C}(X, Y) \to \mathcal{D}(F(Y), F(X))$ is a bijection and each object of $\mathcal{D}$ is isomorphic to some $F(X)$.

## Spaces of finite dimension

::: theorem thm:eqv-dual-vect (The dual space is a duality)
The functor $V \mapsto V^{*}$, $T \mapsto T'$ is a dual equivalence of $\mathsf{FinVect}_K$ with itself. So $\mathsf{FinVect}_K^{\mathrm{op}} \simeq \mathsf{FinVect}_K$.
:::

::: proof
Let $D \colon \mathsf{FinVect}_K^{\mathrm{op}} \to \mathsf{FinVect}_K$ be the dual space functor, and take $D$ itself, read as a contravariant functor the other way, as the candidate inverse. Both composites send $V$ to $V^{**}$ and $T$ to $T''$. The evaluation maps $E_V \colon V \to V^{**}$ are natural by @thm:fnt-double-dual, and they are isomorphisms in finite dimension (A2, @thm:dual-double-dual). So $E$ is a natural isomorphism $1 \Rightarrow D \circ D^{\mathrm{op}}$ of functors on $\mathsf{FinVect}_K$. Read in the opposite category, the inverses $E_V^{-1}$ give a natural isomorphism $1 \Rightarrow D^{\mathrm{op}} \circ D$ on $\mathsf{FinVect}_K^{\mathrm{op}}$. @fig:eqv-dual-vect shows the naturality square of $E$.
:::

::: lean thm:eqv-dual-vect
:::

The two directions of linear algebra meet here. Chapter 2 showed that over $\mathbb{Q}$ no family of isomorphisms $V \to V^{*}$ is natural (@thm:fnt-no-natural-dual). The theorem says something different: the category is equivalent to its opposite, and the equivalence is the dual. A subspace $U \subseteq V$ goes to a quotient $V^{*} \to U^{*}$, an injective map goes to a surjective one, and the kernel of $T$ corresponds to the cokernel of $T'$.

::: figure fig:eqv-dual-vect {fig=f6-eqv-dual-vect width=0.8}
The dual space reverses the arrows. Top: a linear map $T \colon V \to W$. Middle: its dual $T' \colon W^{*} \to V^{*}$. Bottom: $T'' \colon V^{**} \to W^{**}$, with the evaluation maps in the accent colour. The program works over the field with two elements, with $V = K^2$ and $W = K^3$. It checks that $T \mapsto T'$ is a bijection between the $64$ linear maps $V \to W$ and the $64$ linear maps $W^{*} \to V^{*}$, and that $T'' \circ E_V = E_W \circ T$ for each of them.
:::

## Finite sets and Boolean algebras

A Boolean algebra is a set $B$ with operations $\wedge$ and $\vee$, a complement $b \mapsto b'$ and elements $0$ and $1$. The operations $\wedge$ and $\vee$ are associative and commutative and distribute over each other, and $b \vee 0 = b \wedge 1 = b$, $b \vee b' = 1$ and $b \wedge b' = 0$. The power set $\mathcal{P}(X)$ with $\cap$, $\cup$, the complement, $\varnothing$ and $X$ is the main example. All the laws of the subsets of a set that use only these operations follow from the axioms. The order $b \le c$ means $b \wedge c = b$. A homomorphism of Boolean algebras keeps $\wedge$, $\vee$, the complement, $0$ and $1$. Let $\mathsf{FinBool}$ be the category of the finite Boolean algebras and their homomorphisms.

A map $f \colon X \to Y$ gives the inverse image $f^{-1} \colon \mathcal{P}(Y) \to \mathcal{P}(X)$, and $f^{-1}$ keeps intersections, unions and complements. This is the contravariant power set functor of Chapter 2, now with values in $\mathsf{FinBool}$.

::: theorem thm:eqv-boolean (Finite sets and finite Boolean algebras) {lean="none: this library has the functor, but not the proof that it is an equivalence"}
The contravariant functor $\mathcal{P} \colon \mathsf{FinSet} \to \mathsf{FinBool}$, $X \mapsto \mathcal{P}(X)$, $f \mapsto f^{-1}$, is a dual equivalence. So $\mathsf{FinSet}^{\mathrm{op}} \simeq \mathsf{FinBool}$.
:::

::: proof
*Full and faithful.* Let $X$ and $Y$ be finite sets and $h \colon \mathcal{P}(X) \to \mathcal{P}(Y)$ a homomorphism. The sets $h(\{x\})$, $x \in X$, are pairwise disjoint, since $\{x\} \cap \{x_1\} = \varnothing$ for $x \ne x_1$ and $h(\varnothing) = \varnothing$. Their union is $h(X) = Y$, since $X$ is the finite union of its points. So each $y \in Y$ lies in exactly one set $h(\{x\})$, and we let $f(y) = x$. Then $h(S)$ is the union of the $h(\{x\})$ for $x \in S$, which is $\{y : f(y) \in S\} = f^{-1}(S)$. So $h = f^{-1}$. The map $f$ is fixed by $h$, since $f^{-1}(\{x\}) = h(\{x\})$. So $f \mapsto f^{-1}$ is a bijection from the maps $Y \to X$ to the homomorphisms $\mathcal{P}(X) \to \mathcal{P}(Y)$.

*Each finite Boolean algebra is a power set.* Let $B$ be finite. An atom is a minimal element of $B \setminus \{0\}$. Let $A$ be the set of atoms and $h(b) = \{a \in A : a \le b\}$. For an atom $a$ and any $b$, the element $a \wedge b$ is $0$ or $a$, since $a \wedge b \le a$. If $a \wedge b = 0$, then $a = a \wedge (b \vee b') = a \wedge b'$. So $a$ lies below $b$ or $b'$, and not below both, since $b \wedge b' = 0$. Hence $h(b') = A \setminus h(b)$. Also $a \le b \wedge c$ exactly when $a \le b$ and $a \le c$, so $h(b \wedge c) = h(b) \cap h(c)$. By De Morgan, $h$ keeps $\vee$ too, and $h(0) = \varnothing$, $h(1) = A$. So $h$ is a homomorphism $B \to \mathcal{P}(A)$.

Each element $b \ne 0$ has an atom below it, since $B$ is finite. If $b \ne c$, then $b \wedge c' \ne 0$ or $c \wedge b' \ne 0$, since otherwise $b \le c \le b$. An atom below $b \wedge c'$ lies in $h(b)$ and not in $h(c)$, so $h$ is injective. For $S \subseteq A$, let $s$ be the join of $S$. An atom $a \notin S$ meets each $t \in S$ in $0$, since $a \wedge t$ is $0$ or equal to both $a$ and $t$. So $a \wedge s = 0$ by distributivity, and $h(s) = S$. Thus $h$ is an isomorphism $B \cong \mathcal{P}(A)$, and $\mathcal{P}$ reaches every object up to isomorphism.
:::

So a finite Boolean algebra has $2^n$ elements, and a homomorphism $\mathcal{P}(X) \to \mathcal{P}(Y)$ is the inverse image of exactly one map $Y \to X$. There are $|X|^{|Y|}$ of them. @fig:eqv-boolean shows one.

::: figure fig:eqv-boolean {fig=f6-eqv-boolean width=0.85}
The inverse image of the map $f \colon \{1, 2, 3\} \to \{a, b\}$ with $f(1) = f(2) = a$ and $f(3) = b$. Left: the Boolean algebra $\mathcal{P}(\{a, b\})$ as a square. Right: $\mathcal{P}(\{1, 2, 3\})$ as a cube. The accent arrows send $\{a\}$ to $\{1, 2\}$ and $\{b\}$ to $\{3\}$. The program checks that $f^{-1}$ is a homomorphism, and it counts all the homomorphisms from $\mathcal{P}(\{a, b\})$ to $\mathcal{P}(\{1, 2, 3\})$: there are $2^3 = 8$, one for each map $\{1, 2, 3\} \to \{a, b\}$.
:::

With subsets written as bit masks, the inverse image is a short loop. Bit $i$ of the mask of $f^{-1}(S)$ is set when bit $f(i)$ of the mask of $S$ is set.

::: algorithm alg:eqv-boolean (Inverse image on bit masks)
1. for each subset $S$ of $\{0, \dots, n - 1\}$, as a mask from $0$ to $2^n - 1$
2. | for each $i$ from $0$ to $m - 1$
3. | | if $f(i) \in S$, put $i$ in $f^{-1}(S)$
:::

::: lean alg:eqv-boolean
:::

```go file=examples/F6/equiv/equiv.go region=boolean
out := make([]int, 1<<n)
for S := range out {
    for i, v := range f {
        if S&(1<<v) != 0 {
            out[S] |= 1 << i // i is in f^{-1}(S) when f(i) is in S
        }
    }
}
```

The test `TestInverseImageIsABooleanMap` takes $f = (0, 0, 1)$ from three points to two. It checks that the table keeps complements, unions and intersections, and sends $\varnothing$ to $\varnothing$ and the whole set to the whole set.

## Finite abelian groups

For a finite abelian group $A$, the character group is $\widehat{A} = \operatorname{Hom}(A, \mathbb{Q}/\mathbb{Z})$, as in @exr:fnt-character-dual.

::: proposition prop:eqv-finite-abelian (Finite abelian groups are dual to themselves) {lean="none: Mathlib gives the double dual bijection for one finite abelian group but has no category of finite abelian groups, no dual functor and no natural double dual isomorphism, and building these is long"}
The contravariant functor $A \mapsto \widehat{A}$ is a dual equivalence of the category of finite abelian groups with itself.
:::

::: proof
By @exr:fnt-character-dual, $A \mapsto \widehat{A}$ is a contravariant functor from the finite abelian groups to themselves, and the maps $A \to \widehat{\widehat{A}}$ form a natural isomorphism from the identity functor to the composite. This is the proof of @thm:eqv-dual-vect with $\mathbb{Q}/\mathbb{Z}$ in place of $K$.
:::

As for spaces, $A \cong \widehat{A}$ for each finite abelian group, through its invariant factors, but no such isomorphism is natural (@exr:fnt-character-dual).

## Three famous dualities

The dualities of this section have large versions, each a main theorem of its field. They are named here and are not proved.

1. *Stone.* Every Boolean algebra is isomorphic to the algebra of the closed and open subsets of a compact Hausdorff space with a base of such sets. The Boolean algebras are dually equivalent to these spaces [@stone1936; @stone1937]. For a finite Boolean algebra the space is the finite discrete space of its atoms, which is @thm:eqv-boolean.
2. *Gelfand.* The commutative $C^{*}$-algebras with a unit are dually equivalent to the compact Hausdorff spaces, by $X \mapsto C(X, \mathbb{C})$.
3. *Pontryagin.* The locally compact abelian groups are dually equivalent to themselves, by the characters with values in the circle. For a finite group these are the characters of @prop:eqv-finite-abelian, since the elements of finite order of the circle $\mathbb{R}/\mathbb{Z}$ form $\mathbb{Q}/\mathbb{Z}$, and a character of a finite group takes its values among them.

In each case a space is described by an algebra of functions on it, and a map of spaces by the map of algebras that it induces, which goes the other way.

::: check chk:eqv-duality
1. Under the duality of @thm:eqv-dual-vect, what does an injective linear map become? What does the zero space become?
2. How many homomorphisms of Boolean algebras are there from $\mathcal{P}(\{1, 2\})$ to $\mathcal{P}(\{1, 2, 3\})$? From $\mathcal{P}(\{1, 2, 3\})$ to $\mathcal{P}(\{1, 2\})$?
3. Which finite set corresponds to the Boolean algebra with $2$ elements? To the one with $1$ element?
:::
