---
title: Exercises
---

::: exercise exr:mstr-named-successor {level=1}
Expand $(\mathbb{Z}, <)$ by the function $S(x) = x + 1$. Show that $(\mathbb{Z}, <, S)$ has the same definable sets as $(\mathbb{Z}, <)$, with and without parameters.
:::

::: exercise exr:mstr-even-group {level=1}
Show that $(2\mathbb{Z}, +)$ is a substructure of $(\mathbb{Z}, +)$ that is elementarily equivalent to it, and that it is not an elementary substructure.
:::

::: exercise exr:mstr-additive-reduct {level=1}
Let $V \neq 0$ be a vector space over $K$. The reduct $(V, +)$ forgets the multiplication by scalars.

1. Let $K = \mathbb{Q}$. Show that for each $\lambda \in \mathbb{Q}$ the map $v \mapsto \lambda v$ is definable in $(V, +)$ without parameters.
2. Let $K = V = \mathbb{C}$. Show that the map $v \mapsto iv$ is not definable in $(\mathbb{C}, +)$ without parameters.
:::

::: exercise exr:mstr-closure-of-one {level=1}
Compute $\operatorname{dcl}(\{1\})$ and $\operatorname{acl}(\{1\})$ in $(\mathbb{N}, S)$ with $S(n) = n + 1$, and in $(\mathbb{Q}, <)$.
:::

::: exercise exr:mstr-uncountable-language {level=2}
Find a language $\mathcal{L}$ and a set of $\mathcal{L}$-sentences that has infinite models and no countable model. Why does this not contradict @cor:mstr-each-size?
:::

::: exercise exr:mstr-union-groups {level=2}
1. Show that the union of a chain of groups, in the language with $\cdot$, is a group.
2. Find a chain of finite groups with an infinite union. Is such a chain ever elementary?
:::

::: exercise exr:mstr-sum-of-orders {level=2}
Let $N$ be the order that consists of a copy of $\mathbb{Q}$ and, above all its points, a copy of $\mathbb{R}$. Show that both copies are elementary substructures of $N$. So $(\mathbb{Q}, <)$ and $(\mathbb{R}, <)$ have a common elementary extension that is larger than both.
:::

::: exercise exr:mstr-same-size {level=2}
Let $\mathfrak{M}$ be an infinite structure in a countable language. Show that $\mathfrak{M}$ has an elementary extension $\mathfrak{N} \neq \mathfrak{M}$ with $\lvert N \rvert = \lvert M \rvert$. Show also that a finite structure has no elementary extension except itself.
:::

::: exercise exr:mstr-one-bijection {level=2}
Let $T$ say about a unary function $f$ that it is a bijection and that $f(f(\cdots f(x) \cdots)) \neq x$ for each $x$ and each number $n \geq 1$ of letters $f$. Find $I(T, \kappa)$ for each infinite $\kappa$. Is $T$ complete?
:::

::: exercise exr:mstr-two-classes {level=2}
Let $T$ say that $E$ is an equivalence relation with exactly two classes and that both classes are infinite. Find $I(T, \aleph_\alpha)$ for each ordinal $\alpha$, and show that $T$ is complete.
:::

::: exercise exr:mstr-finite-dcl {level=2}
Let $\mathfrak{M}$ be a finite structure, $A \subseteq M$ and $b \in M$. Show that $b \in \operatorname{dcl}(A)$ if and only if each automorphism of $\mathfrak{M}$ that fixes each element of $A$ fixes $b$. Use @thm:mstr-extend-map for one direction.
:::

::: exercise exr:mstr-order-acl {level=2}
1. Let a linear order on $M$ be definable in $\mathfrak{M}$ without parameters. Show that $\operatorname{acl}(A) = \operatorname{dcl}(A)$ for each $A \subseteq M$.
2. Conclude that no linear order on $\mathbb{C}$ is definable without parameters in the field $(\mathbb{C}, +, \cdot)$.
:::

::: exercise exr:mstr-finite-models {level=3}
1. Find a set $T$ of sentences in the language without symbols that has an infinite model, is $\kappa$-categorical for each infinite $\kappa$, and is not complete.
2. Let $T$ be $\kappa$-categorical for one $\kappa \geq \lvert \mathcal{L} \rvert$. Show that for each sentence $\sigma$ there is an $n$ such that $\sigma$ has the same truth value in all models of $T$ with at least $n$ elements.
:::

::: exercise exr:mstr-automorphisms-eq {level=3}
Show that each automorphism of $\mathfrak{M}$ extends in exactly one way to an automorphism of $\mathfrak{M}^{\mathrm{eq}}$. Conclude that $\mathfrak{M}$ and $\mathfrak{M}^{\mathrm{eq}}$ have isomorphic automorphism groups.
:::

::: exercise exr:mstr-dense-codes {level=3}
1. Let $\mathfrak{M}$ be a model of $\operatorname{DLO}$, and let $E$ relate two $n$-tuples if they have the same set of entries. Show that each class of $E$ has a code.
2. Let $X \subseteq \mathbb{Q}$ be the set $\varphi(\mathbb{Q}, b)$ for a formula $\varphi(x, w)$ of the order, with one variable $x$. Let $E$ relate $w$ and $w'$ if $\varphi(\mathbb{Q}, w) = \varphi(\mathbb{Q}, w')$. Show that $b / E$ has a code. Use @prop:dfn-dlo-definable and the boundary points of $X$.
:::

::: exercise exr:mstr-sums-of-z {level=4 source=ehrenfeucht1961}
For a nonempty linear order $L$ let $L \times \mathbb{Z}$ have the lexicographic order: each point of $L$ is replaced by a copy of $\mathbb{Z}$. Let $L$ be a suborder of $L'$. We show that $L \times \mathbb{Z} \preccurlyeq L' \times \mathbb{Z}$, with games. Let the distance of two points be the difference of their integers if they lie in one copy, and $\infty$ if not. Let $a$ in $L \times \mathbb{Z}$ and $b$ in $L' \times \mathbb{Z}$ be increasing tuples of the same length. Call them *$n$-close* if for all $i < j$ the distances of $a_i, a_j$ and of $b_i, b_j$ are equal or are both at least $2^n$.

1. Show that it is enough to test the distances of neighbors $a_i, a_{i+1}$.
2. Let $a$ and $b$ be $(n + 1)$-close. Let $c$ be a point on one side. Show that there is a point $c'$ on the other side such that the two longer tuples are $n$-close. Here both are put into increasing order, with $c$ and $c'$ at the same place.
3. Conclude with part 1 of @thm:dfn-ef that $L \times \mathbb{Z} \preccurlyeq L' \times \mathbb{Z}$.
4. Let $\mathbb{Z} + \mathbb{Z}$ be a copy of $\mathbb{Z}$ with a second copy above it. Show that it has the same theory as $(\mathbb{Z}, <)$, and that each of the two copies is an elementary substructure.
:::

::: exercise exr:mstr-many-orders {level=3}
Find a theory in a countable language with exactly one model of size $\aleph_0$ and exactly $2^{\aleph_1}$ models of size $\aleph_1$. Show also that no theory in a countable language has more than $2^{\aleph_1}$ models of size $\aleph_1$.

*Hint.* Let $W = \omega_1 \times \mathbb{Q}$ with the lexicographic order, and let $W^*$ be the reversed order. For $S \subseteq \omega_1$ and $\alpha < \omega_1$ let $D_\alpha$ be $W$, then one point $p_\alpha$, then $W^*$ if $\alpha \in S$ and $\mathbb{Q}$ if $\alpha \notin S$. Put all $D_\alpha$ one after the other. How can you find the points $p_\alpha$ in this order?
:::

::: exercise exr:mstr-lean-chain {level=2 lean=true}
Let $(\mathfrak{N}_i)_{i \in I}$ be a nonempty family of elementary substructures of $\mathfrak{M}$ in which two members always lie in a third one. Prove in Lean that the union is an elementary substructure. Start from this statement.

```lean
theorem union_isElementary {L : Language} {M : Type*} [L.Structure M]
    {ι : Type*} [Nonempty ι] (S : ι → L.ElementarySubstructure M)
    (hS : Directed (· ≤ ·) fun i => (S i).toSubstructure) :
    (⨆ i, (S i).toSubstructure).IsElementary
```

*Hint.* First find on paper one $i$ such that $\mathfrak{N}_i$ contains all parameters. In Mathlib the test of Tarski and Vaught is `Substructure.isElementary_of_exists`, the lemma `Substructure.mem_iSup_of_directed` says that an element of the union lies in a member, and `Directed.finite_le` finds one member above finitely many.
:::

## Talk about it

- Two structures satisfy the same sentences. Explain to a friend, with one example, what can still be different.
- When does a name for an element change a structure, and when does it change only the way to speak about it?
- *Teach it.* Show with the picture of the halved steps why a union needs elementary steps.
- Project: Choose five structures that you know, and find the definable closure of the empty set in each of them.
