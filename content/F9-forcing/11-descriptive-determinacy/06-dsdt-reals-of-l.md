---
title: The reals of L
---

If $\mathbf{V} = \mathbf{L}$, then the real numbers have a well-order that we can write down. How complicated is it? In this section we count its quantifiers. Then we use it to build a simple set that is not measurable. The section works in ZF.

## A real that codes a stage

Two reals $x, y \in \mathbf{L}$ appear at some stage $L_\delta$, and the stage knows which of them is smaller. The stage is a large set, but a countable stage can be coded by one real.

Let $\sigma$ be the sentence of @thm:cstr-recognition, and let $\sigma^+$ be the conjunction of $\sigma$ and the finite list of axioms of @prop:gchl-order-absolute, which belongs to the formula $\vartheta$ for the order $<_{\mathbf{L}}$. A real $z$ codes a relation on $\omega$: let $m \mathrel{E_z} n$ if $z(\langle m, n \rangle) = 1$. A fixed formula of set theory in the structure $(\omega, E_z)$ has only quantifiers over $\omega$. So "$(\omega, E_z) \models \varphi[i, j]$" is an arithmetical statement about $z$.

::: theorem thm:dsdt-l-wellorder (A simple well-order)
1. The set $\mathcal{N} \cap \mathbf{L}$ is $\Sigma^1_2$. The relation $x <_{\mathbf{L}} y$ on $\mathcal{N} \cap \mathbf{L}$ is $\Sigma^1_2$.
2. If $\mathbf{V} = \mathbf{L}$, then $<_{\mathbf{L}}$ is a $\Delta^1_2$ well-order of $\mathcal{N}$ of the order type $\omega_1$.
:::

::: proof
1. We claim that $x <_{\mathbf{L}} y$ holds exactly if there are reals $z$ and $r$ and numbers $i$ and $j$ with these properties:

   - (a) the relation $E_z$ on $\omega$ is well-founded and extensional, and $\sigma^+$ is true in $(\omega, E_z)$;
   - (b) $r(0)$ is the element without $E_z$-elements, and for each $k$ the $E_z$-elements of $r(k + 1)$ are $r(k)$ and those of $r(k)$;
   - (c) in $(\omega, E_z)$, the elements $i$ and $j$ are functions from $\omega$ to $\omega$, and the pair of $r(k)$ and $r(l)$ is in $i$ exactly if $x(k) = l$, and in $j$ exactly if $y(k) = l$;
   - (d) $(\omega, E_z) \models \vartheta[i, j]$.

   *The level.* Only "well-founded" needs a quantifier over reals: for all $w \in \mathcal{N}$ there is an $n$ such that $w(n + 1) \mathrel{E_z} w(n)$ is false. So the conditions together are $\Pi^1_1$, and with the quantifier over $z$ and $r$ we get $\Sigma^1_2$. For $\mathcal{N} \cap \mathbf{L}$ we leave out $j$ and (d).

   *The conditions are sufficient.* Let $\pi$ be the collapse of $(\omega, E_z)$ to a transitive set (@thm:tfr-mostowski). By @thm:cstr-recognition this set is $L_\delta$ for some $\delta$. By (b) we have $\pi(r(k)) = k$, and by (c) $\pi(i) = x$ and $\pi(j) = y$. So $x, y \in L_\delta$, and $\vartheta^{L_\delta}(x, y)$ holds. By @prop:gchl-order-absolute $x <_{\mathbf{L}} y$.

   *The conditions are necessary.* Let $x <_{\mathbf{L}} y$. We work in $\mathbf{L}$, where the axiom of choice holds. Let $\kappa$ be a regular uncountable cardinal with $x, y \in L_\kappa$. By part 2 of @prop:cstr-l-kappa the sentence $\sigma^+$ is true in $L_\kappa$. Let $X$ be a countable elementary submodel of $L_\kappa$ that contains $x$, $y$ and all elements of their transitive closures. By @thm:gchl-condensation the collapse of $X$ is some $L_\delta$, and it does not move $x$ and $y$. The stage $L_\delta$ is countable and infinite. A bijection from $\omega$ to $L_\delta$ carries $\in$ back to a relation $E_z$ on $\omega$. This gives $z$, $r$, $i$ and $j$. For (d) we use @prop:gchl-order-absolute in $L_\delta$, where $\sigma^+$ is true.

2. By @prop:gchl-order-basic it is a well-order. As it is linear, $x <_{\mathbf{L}} y$ is false exactly if $x = y$ or $y <_{\mathbf{L}} x$. So the complement is also $\Sigma^1_2$, and the relation is $\Delta^1_2$. By the proof of part 1 each real $x$ is in a countable stage $L_\delta$. All reals before $x$ are in $L_\delta$ too, so there are only countably many. An uncountable well-order with countable initial segments has the type $\omega_1$.
:::

Why does this not give $\Sigma^1_1$? The word "well-founded" costs a quantifier over reals. Without it, $(\omega, E_z)$ could be a false stage with an infinite decreasing sequence of "ordinals", and such a structure can say wrong things about its reals.

## A set that is too simple to be so bad

::: proposition prop:dsdt-l-bad-set (A simple set that is not measurable)
Assume $\mathbf{V} = \mathbf{L}$. Then there is a $\Delta^1_2$ set $A \subseteq \mathcal{C}$ that is not measurable and does not have the property of Baire.
:::

::: proof
For $x \in \mathcal{C}$ and a finite set $F \subseteq \omega$ let $x + F$ be the sequence that we get from $x$ if we change the bits at the places in $F$. Two sequences are *equivalent* if they differ at only finitely many places, so the class of $x$ is $\{x + F : F \subseteq \omega \text{ finite}\}$. Let $A$ be the set of the $<_{\mathbf{L}}$-least elements of the classes.

*The level.* Let $F_0, F_1, \dots$ be a computable list of the finite subsets of $\omega$. Then
$$ x \in A \iff \text{for all } m \in \omega : \ \neg \, (x + F_m <_{\mathbf{L}} x) . $$ {#eq:dsdt-bad-set}
This is a quantifier over numbers in front of a $\Delta^1_2$ relation. By @prop:dsdt-closure $A$ is $\Delta^1_2$.

*Copies.* For finite $F$ let $A + F = \{x + F : x \in A\}$. These countably many sets cover $\mathcal{C}$, since each class has a least element. They are disjoint: if $x + F = x' + F'$ with $x, x' \in A$, then $x$ and $x'$ are equivalent, so $x = x'$ and $F = F'$.

*Measure.* The map $x \mapsto x + F$ permutes the basic sets $[s]$ of each large enough length. So it preserves $\mu$. If $A$ were measurable, all sets $A + F$ would have the same measure $c$, and their sum would be $1$. But the sum of infinitely many equal numbers $c$ is $0$ or infinite.

*Category.* Suppose that $A$ has the property of Baire. If $A$ were meagre, then all copies would be meagre, and so would be $\mathcal{C}$. So $A$ is not meagre, and there is an $s$ such that $[s] \setminus A$ is meagre. Let $k \ge \operatorname{len}(s)$ and $F = \{k\}$. The map $x \mapsto x + F$ maps $[s]$ onto itself. So $[s] \setminus (A + F)$ is meagre too. As $A$ and $A + F$ are disjoint, $[s]$ is the union of these two meagre sets. This contradicts @thm:baire-category.
:::

We know such sets from the axiom of choice: choose one point from each class. New is that nobody has to choose, and that the set is only one level above the analytic sets.

So @thm:dsdt-baire-property is the best possible result in ZFC. If ZF is consistent, then so is ZFC with $\mathbf{V} = \mathbf{L}$ (@cor:cstr-v-equals-l). So if ZF is consistent, ZFC does not prove that all $\Delta^1_2$ sets are measurable, or that they have the property of Baire.

The perfect set property fails one level earlier.

::: proposition prop:dsdt-l-thin-set (Gödel)
Assume $\mathbf{V} = \mathbf{L}$. Then there is an uncountable $\Pi^1_1$ set without a perfect subset.
:::

The idea: a stage $L_\delta$ in which each element is definable can be coded by one real, namely by the set of the sentences that are true in it. This real is the *only* code of this kind, so we need no quantifier to choose one. The codes form an uncountable $\Pi^1_1$ set. A perfect set of codes would make the set $\mathrm{WO}$ of @prop:dsdt-wo analytic. @exr:dsdt-coanalytic-thin gives the proof in steps.

::: check chk:dsdt-reals-of-l
1. Which part of the proof of @thm:dsdt-l-wellorder fails for a real $x \notin \mathbf{L}$?
2. The set $A$ of @prop:dsdt-l-bad-set contains exactly one point of each class. Is it countable?
3. Is there a perfect set $P \subseteq \mathcal{C}$ in which no two points are equivalent? Do not use $\mathbf{V} = \mathbf{L}$.
4. Let $M$ be a countable transitive model of ZFC and $\mathbf{V} = \mathbf{L}$, and let $c$ be a Cohen real over $M$. Take the $\Sigma^1_2$ formula for $x <_{\mathbf{L}} y$ in $M[c]$. Is it there a well-order of all reals?
:::
