---
title: Algebras
---

An algebra is a set with operations. The language of F2 says which operations and how many arguments each takes.

::: definition def:alc-algebra (Algebra) {lean="none: Mathlib has FirstOrder.Language.Structure at commit fc4f59e577f; the tie waits for Math3/A14/Ch06Congruences.lean"}
An *algebraic language* is a [[first-order-language|first-order language]] $\mathcal{L}$ without relation symbols (@def:fol-language). A **general algebra** of $\mathcal{L}$, or an *algebra* for short, is a [[first-order-structure|structure]] $A$ of $\mathcal{L}$ (@def:fol-structure). So $A$ is a nonempty set with an operation $F^A \colon A^n \to A$ for each function symbol $F$ of arity $n$. It also has an element $c^A$ for each constant symbol $c$.
:::

We treat a constant as an operation with $0$ arguments, and we say "an $n$-ary operation symbol $F$" for both kinds. We use one letter $A$ for the algebra and for its set, and we drop the superscript in $F^A$ when one algebra is in view. The empty language is allowed, and its algebras are nonempty sets.

::: example ex:alc-algebras (Algebras)
1. A group is an algebra $(G, \cdot, {}^{-1}, 1)$ that satisfies the group axioms. A ring is an algebra $(R, +, \cdot, -, 0, 1)$.
2. A lattice is an algebra $(L, \vee, \wedge)$, and a Boolean algebra is an algebra $(B, \vee, \wedge, {}', 0, 1)$ (@def:bool-algebra). F2 asks for $0 \ne 1$, but as in @sec:stn-recall, the algebra with one element also counts.
3. A module $M$ over a ring $R$ is an algebra $(M, +, -, 0, (r \cdot)_{r \in R})$, with one unary operation $x \mapsto rx$ for each scalar $r$. The language is infinite when $R$ is.
4. A quasigroup is an algebra $(Q, \cdot, \backslash, /)$ with three binary operations and the laws $x \backslash (x y) = y$, $x (x \backslash y) = y$, $(x y)/y = x$ and $(x/y) y = x$. Each group is one, with $x \backslash y = x^{-1} y$ and $x/y = x y^{-1}$.
:::

The choice of language matters. A group with only the multiplication is an algebra too. Its subalgebras, defined next, need not contain the identity element: in $(\mathbb{Z}, +)$ the set $\{1, 2, 3, \dots\}$ is closed under the operation, and it does not contain $0$.

::: definition def:alc-subalgebra (Subalgebra) {lean="none: Mathlib has FirstOrder.Language.Substructure, which may be empty, at commit fc4f59e577f; the tie waits for Math3/A14/Ch06Congruences.lean"}
Let $A$ be an algebra. A *subuniverse* of $A$ is a subset $B \subseteq A$ with $F(b_1, \dots, b_n) \in B$ for each $n$-ary operation symbol $F$ and all $b_1, \dots, b_n \in B$. A *subalgebra* is a nonempty subuniverse with the restricted operations, that is, a [[first-order-substructure|substructure]] (@def:fol-substructure). For $X \subseteq A$, the subuniverse *generated* by $X$ is the intersection $\operatorname{Sg}^A(X)$ of all subuniverses that contain $X$.
:::

A subuniverse contains each constant, since a constant is a value with no arguments. So the empty set is a subuniverse exactly when the language has no constant symbols. An intersection of subuniverses is a subuniverse, so $\operatorname{Sg}^A(X)$ is the least subuniverse that contains $X$.

::: proposition prop:alc-sg-algebraic (Subuniverses form an algebraic lattice) {lean="none: Mathlib has FirstOrder.Language.Substructure.closure and a complete lattice of substructures at commit fc4f59e577f; the tie waits for Math3/A14/Ch06Congruences.lean"}
Let $A$ be an algebra. Then $\operatorname{Sg}^A$ is an algebraic closure operator on $A$ (@def:ltc-algebraic-closure). The subuniverses of $A$, ordered by inclusion, form an algebraic lattice. Its compact elements are the $\operatorname{Sg}^A(X)$ with $X$ finite.
:::

::: proof
The subuniverses form a closure system on $A$ (@def:ltc-closure-system), and $\operatorname{Sg}^A$ is its closure operator (@thm:ltc-closure-correspondence). For $Y \subseteq A$ let $E(Y)$ be the union of $Y$ and the set of all values $F(y_1, \dots, y_n)$ with $F$ an operation symbol and $y_1, \dots, y_n \in Y$. Fix $X$ and put $X_0 = X$ and $X_{k+1} = E(X_k)$. Then $X_0 \subseteq X_1 \subseteq \cdots$. Let $U$ be the union of the $X_k$.

First, $U = \operatorname{Sg}^A(X)$. Each $X_k$ lies in each subuniverse that contains $X$, by induction on $k$. So $U \subseteq \operatorname{Sg}^A(X)$. Let $y_1, \dots, y_n \in U$. The sets $X_k$ increase, so all $y_i$ lie in one $X_k$, and $F(y_1, \dots, y_n) \in X_{k+1} \subseteq U$. So $U$ is a subuniverse that contains $X$, and $\operatorname{Sg}^A(X) \subseteq U$.

Next, for each $Y \subseteq A$ put $Y_0 = Y$ and $Y_{k+1} = E(Y_k)$. Then $Y_k \subseteq Y_{k+1}$, since $Z \subseteq E(Z)$ for each $Z$. Also $E$ keeps inclusion, so $Y \subseteq Z$ gives $Y_k \subseteq Z_k$ by induction on $k$. The first part, with $Y$ in place of $X$, gives $Y_k \subseteq \operatorname{Sg}^A(Y)$.

We show that each element $z$ of $X_k$ lies in $Y_k$ for some finite $Y \subseteq X$. For $k = 0$ take $Y = \{z\}$. Let $z \in X_{k+1}$. If $z \in X_k$, the claim for $k$ and $Y_k \subseteq Y_{k+1}$ give a set $Y$. Otherwise $z = F(y_1, \dots, y_n)$ with all $y_i \in X_k$. If $n = 0$, then $z$ is a constant, and $Y = \varnothing$ works, since $z \in E(Y_0) = Y_1 \subseteq Y_{k+1}$. If $n \ge 1$, the claim for $k$ gives finite sets $Y^i \subseteq X$ with $y_i \in (Y^i)_k$. Put $Y = Y^1 \cup \dots \cup Y^n$. Then $(Y^i)_k \subseteq Y_k$, since $Y^i \subseteq Y$, and so $z \in E(Y_k) = Y_{k+1}$.

So each element of $\operatorname{Sg}^A(X)$ lies in $\operatorname{Sg}^A(Y)$ for a finite $Y \subseteq X$. Each such $\operatorname{Sg}^A(Y)$ lies in $\operatorname{Sg}^A(X)$. So $\operatorname{Sg}^A(X)$ is the union of the $\operatorname{Sg}^A(Y)$ with $Y \subseteq X$ finite. This is @eq:ltc-algebraic, and @thm:ltc-algebraic-lattice gives the rest.
:::

In $N_5$, with $0 < a < b < 1$ and the side element $c$, the set $\{a, c\}$ generates $\{0, a, c, 1\}$. Indeed $a \wedge c = 0$ and $a \vee c = 1$, and these four elements are closed under both operations.

::: check chk:alc-algebras

1. Find $\operatorname{Sg}(\{2\})$ in $(\mathbb{Z}, +)$ and in $(\mathbb{Z}, +, -, 0)$.
2. Is $\{0, c, 1\}$ a subuniverse of $N_5$? Is $\{a, c\}$?
:::
