---
title: The theory of a limit
---

The limit of a class is defined by its finite pieces and by a property of extension. In a finite language of relations both can be written as first-order sentences. The result is a complete theory with one countable model and with elimination of quantifiers.

## The axioms

In this section $\mathcal{L}$ is a finite language of relations: it has finitely many predicate symbols, and no constants and no functions. Then each finitely generated structure is finite, and for each $n$ there are finitely many $\mathcal{L}$-structures with the universe $\{1, \dots, n\}$. So each class of finite $\mathcal{L}$-structures has countably many isomorphism types.

For a finite structure $\mathfrak{D}$ with universe $\{1, \dots, n\}$, let $\delta_{\mathfrak{D}}(x_1, \dots, x_n)$ be the conjunction of these formulas. The first are the atomic formulas $R(x_{i_1}, \dots, x_{i_r})$ that are true of $(i_1, \dots, i_r)$ in $\mathfrak{D}$; then come the negations of the other atomic formulas, and $x_i \neq x_j$ for $i < j$. This is a finite conjunction. A tuple $c_1, \dots, c_n$ of a structure $\mathfrak{N}$ satisfies $\delta_{\mathfrak{D}}$ exactly when $i \mapsto c_i$ is an embedding of $\mathfrak{D}$ into $\mathfrak{N}$.

Let $\mathcal{K}$ be a Fraïssé class of finite $\mathcal{L}$-structures, and let $\mathcal{K}_n$ be its members with the universe $\{1, \dots, n\}$. Let $T_{\mathcal{K}}$ consist of the following sentences.

1. For each $n \geq 1$, the sentence $\forall x_1 \cdots \forall x_n \, \big( \bigwedge_{i < j} x_i \neq x_j \to \bigvee_{\mathfrak{D} \in \mathcal{K}_n} \delta^{-}_{\mathfrak{D}} \big)$, where $\delta^{-}_{\mathfrak{D}}$ is $\delta_{\mathfrak{D}}$ without the inequalities. It says that each substructure with $n$ elements is in $\mathcal{K}$. If $\mathcal{K}_n$ is empty, the disjunction is $\bot$, and the sentence says that there are fewer than $n$ elements.
2. For each $\mathfrak{A} \in \mathcal{K}_n$ and $\mathfrak{B} \in \mathcal{K}_{n+1}$ with $n \geq 1$ and $\mathfrak{A} \subseteq \mathfrak{B}$, the *extension axiom* $\forall x_1 \cdots \forall x_n \, \big( \delta_{\mathfrak{A}}(x) \to \exists y \, \delta_{\mathfrak{B}}(x, y) \big)$.

For the finite graphs, the axioms of the first kind say that $E$ is symmetric and irreflexive. The extension axioms say that for each tuple of $n$ different vertices and each choice of neighbors among them there is a new vertex with exactly these neighbors among them. This is property (*) of Section 9.1.

## The theorem

::: theorem thm:frai-theory (The theory of a limit)
Let $\mathcal{L}$ be a finite language of relations, let $\mathcal{K}$ be a Fraïssé class of finite $\mathcal{L}$-structures, and let $\mathfrak{M}$ be its limit.

1. A structure $\mathfrak{N}$ is a model of $T_{\mathcal{K}}$ if and only if $\operatorname{Age}(\mathfrak{N}) = \mathcal{K}$ and $\mathfrak{N}$ has the extension property for $\mathcal{K}$.
2. Each countable model of $T_{\mathcal{K}}$ is isomorphic to $\mathfrak{M}$.
3. $T_{\mathcal{K}}$ is complete, and it is the theory of $\mathfrak{M}$.
4. $T_{\mathcal{K}}$ eliminates quantifiers.

:::

::: proof
*Part 1.* The axioms of the first kind say exactly that $\operatorname{Age}(\mathfrak{N}) \subseteq \mathcal{K}$. Suppose that they hold. Let $\mathfrak{A} \subseteq \mathfrak{B}$ be in $\mathcal{K}$ with one more element in $B$, and let $f \colon \mathfrak{A} \to \mathfrak{N}$ be an embedding. The extension axiom for the pair, after a renaming of both to $\{1, \dots, n\}$ and $\{1, \dots, n+1\}$, gives an element $y$ such that $f$ together with the new element mapped to $y$ is an embedding. So the extension axioms say the extension property for one new element. Repeat this for each element of $B \setminus A$, with the hereditary property for the structures in between, to get the full extension property.

It remains to see that the extension property gives $\mathcal{K} \subseteq \operatorname{Age}(\mathfrak{N})$. Let $\mathfrak{B} \in \mathcal{K}$, and take any $c \in N$. The substructure $\{c\}$ is in $\mathcal{K}$. Joint embedding and a renaming give $\mathfrak{D} \in \mathcal{K}$ with $\{c\} \subseteq \mathfrak{D}$ and an embedding of $\mathfrak{B}$ into $\mathfrak{D}$. The extension property for $\{c\} \subseteq \mathfrak{D}$ embeds $\mathfrak{D}$ into $\mathfrak{N}$, and so it embeds $\mathfrak{B}$. Conversely, the limit $\mathfrak{M}$ has the age $\mathcal{K}$ and the extension property, so $\mathfrak{M} \models T_{\mathcal{K}}$.

*Part 2.* A countable model has the age $\mathcal{K}$ and the extension property by part 1, so it is isomorphic to $\mathfrak{M}$ by part 3 of @lem:frai-extension-homogeneous and @thm:frai-fraisse.

*Part 3.* Let $\varphi$ be a sentence. If neither $\varphi$ nor $\neg \varphi$ followed from $T_{\mathcal{K}}$, there would be models $\mathfrak{N}_1 \models \varphi$ and $\mathfrak{N}_2 \models \neg \varphi$. The language is countable, so by @thm:lsk-downward both have countable elementary substructures, which are models of $T_{\mathcal{K}}$. By part 2 both are isomorphic to $\mathfrak{M}$, and they cannot disagree on $\varphi$. As $\mathfrak{M} \models T_{\mathcal{K}}$, the complete theory $T_{\mathcal{K}}$ is the theory of $\mathfrak{M}$. This argument works also when $\mathfrak{M}$ is finite.

*Part 4.* We check condition 2 of @thm:qelm-test. Let $\mathfrak{N}_1$ and $\mathfrak{N}_2$ be models of $T_{\mathcal{K}}$ with a common substructure $\mathfrak{A}$; as $\mathcal{L}$ has no constants, $A$ may be empty. Let $\varphi(x, a)$ be a conjunction of literals with a solution $b$ in $\mathfrak{N}_1$, and let $A_0$ be the finite set of the entries of $a$. If $b \in A_0$, then $\varphi(b, a)$ is quantifier-free and true in $\mathfrak{A}$, so it is true in $\mathfrak{N}_2$. If $A_0$ is empty, the structure $\{b\}$ is in $\mathcal{K}$, so it embeds into $\mathfrak{N}_2$, and the image of $b$ is a solution there. Otherwise $A_0 \subseteq A_0 \cup \{b\}$ are substructures of $\mathfrak{N}_1$, so they are in $\mathcal{K}$. The extension property of $\mathfrak{N}_2$ extends the inclusion of $A_0$ to an embedding that sends $b$ to some $b'$. Then $b'$ satisfies the same literals over $a$ as $b$, so $\mathfrak{N}_2 \models \varphi(b', a)$.
:::

If $\mathfrak{M}$ is infinite, part 2 says that $T_{\mathcal{K}}$ is $\aleph_0$-categorical (@def:dfn-categorical). By the theorem of Ryll-Nardzewski (@thm:omty-ryll-nardzewski) such a theory has finitely many $n$-types for each $n$. Here we can count them.

::: example ex:frai-types (The types of the random graph)
Let $\mathcal{K}$ be the class of finite graphs, so that $T_{\mathcal{K}}$ is the theory of $\mathfrak{R}$. By elimination of quantifiers a complete $n$-type is fixed by its quantifier-free formulas. These say which of the variables $x_1, \dots, x_n$ are equal, which is a partition of $\{1, \dots, n\}$ into $p$ blocks, and which blocks are joined, which is a graph on the $p$ blocks. Each such choice is realized in $\mathfrak{R}$, since each finite graph embeds. With $S(n, p)$ partitions into $p$ blocks, the number of $n$-types is
$$ \sum_{p=1}^{n} S(n, p) \, 2^{\binom{p}{2}} . $$
For $n = 1, 2, 3, 4, 5$ this gives $1$, $3$, $15$, $127$ and $1895$. For $n = 3$: one partition with one block, three with two blocks and $2$ graphs each, and one with three blocks and $8$ graphs, so $1 + 6 + 8 = 15$.
:::

## A finite language is needed

::: example ex:frai-infinite-language (Infinitely many unary predicates)
Let $\mathcal{L}$ have unary predicates $P_0, P_1, P_2, \dots$, and let $\mathcal{K}$ be the class of finite structures in which each element lies in exactly one $P_i$. Its members are finite sets with a label in $\mathbb{N}$ on each element. There are countably many types, the hereditary property holds, the disjoint union gives joint embedding, and the disjoint union over a common part gives amalgamation. In the limit $\mathfrak{M}$ each element has one label, and by the extension property each label occurs infinitely often.

The set $\{\neg P_i(x) : i \in \mathbb{N}\}$ is finitely satisfiable in $\mathfrak{M}$: finitely many of its formulas hold for an element with a large label. By compactness and @thm:lsk-downward some countable $\mathfrak{N} \equiv \mathfrak{M}$ has an element without a label. Then $\mathfrak{N}$ is not isomorphic to $\mathfrak{M}$. So the theory of this limit has a countable model that is not isomorphic to the limit, and part 2 of @thm:frai-theory fails for it.
:::

::: check chk:frai-theory

1. Write the extension axioms with $n = 1$ for the finite linear orders.
2. How many $2$-types has the theory of $(\mathbb{Q}, <)$?
3. Where does the proof of part 4 use that $\mathcal{L}$ has no functions?

:::
