---
title: Diagrams
---

The addition table of a finite group is a finite list of equations, one for each field of the table. With names for its elements, every structure has such a list. This section compares two lists, a short one and a complete one, and finds out what a model of each list looks like.

## Two lists of sentences

An *atomic sentence* is an atomic formula without variables, such as $c_1 + c_2 = c_0$ or $c_1 < c_2$.

::: definition def:mstr-diagrams (Diagrams)
Let $\mathfrak{M}$ be an $\mathcal{L}$-structure.

1. The **atomic diagram** $\operatorname{Diag}(\mathfrak{M})$ of $\mathfrak{M}$ is the set of all atomic sentences and all negations of atomic sentences of $\mathcal{L}(M)$ that are true in $\mathfrak{M}_M$.
2. The **elementary diagram** $\operatorname{Diag}_{\mathrm{el}}(\mathfrak{M})$ of $\mathfrak{M}$ is the set $\operatorname{Th}(\mathfrak{M}_M)$ of all sentences of $\mathcal{L}(M)$ that are true in $\mathfrak{M}_M$.
:::

::: lean def:mstr-diagrams
:::

Equality is a logical symbol, so $c_a = c_b$ is an atomic sentence. For $a \neq b$ the atomic diagram contains $\neg (c_a = c_b)$.

::: example ex:mstr-cyclic-three (The group with three elements)
Let $\mathfrak{M} = (\mathbb{Z}/3, +)$, with the elements $0, 1, 2$. @fig:mstr-diagram shows the table and the sentences. The nine fields give nine equations, for example $c_1 + c_2 = c_0$. The three pairs of different elements give the inequalities $c_0 \neq c_1$, $c_0 \neq c_2$ and $c_1 \neq c_2$. These twelve sentences decide all other sentences in the atomic diagram. Indeed, with the nine equations each term without variables is equal to one of $c_0, c_1, c_2$. Then an equation between two terms is true or false by the inequalities. For example, $(c_1 + c_1) + c_2 = c_1$ follows from $c_1 + c_1 = c_2$ and $c_2 + c_2 = c_1$.
:::

::: figure fig:mstr-diagram {fig=f8-mstr-diagram width=0.95}
Left: the addition table of the group with three elements. Right: the nine equations that the table gives, and the three inequalities between different elements. The atomic diagram contains infinitely many more sentences with longer terms, and all of them follow from these twelve.
:::

What are the models of these twelve sentences? Each group that contains an element of order 3 gives one. But the sentences speak only about three elements. A structure with a universe of ten elements and an operation that follows the table on three of them, and that has any other values elsewhere, is a model too. It need not be a group. The elementary diagram is much stronger. It contains the group axioms, and it contains the sentence "there are exactly three elements". So its models have three elements, and they are copies of $\mathbb{Z}/3$.

## Models of a diagram

An *embedding* of $\mathfrak{M}$ into $\mathfrak{N}$ is an isomorphism of $\mathfrak{M}$ onto a substructure of $\mathfrak{N}$. An elementary embedding is an embedding: apply the definition to the formulas $x = y$, $R(x)$, $f(x) = y$ and $c = y$.

::: proposition prop:mstr-diagram (Models of the diagrams)
Let $\mathfrak{M}$ be an $\mathcal{L}$-structure. Let $\mathfrak{N}'$ be an $\mathcal{L}(M)$-structure, let $\mathfrak{N}$ be its reduct to $\mathcal{L}$, and let $h \colon M \to N$ map $a$ to the value of $c_a$ in $\mathfrak{N}'$.

1. $\mathfrak{N}'$ is a model of $\operatorname{Diag}(\mathfrak{M})$ if and only if $h$ is an embedding of $\mathfrak{M}$ into $\mathfrak{N}$.
2. $\mathfrak{N}'$ is a model of $\operatorname{Diag}_{\mathrm{el}}(\mathfrak{M})$ if and only if $h$ is an elementary embedding of $\mathfrak{M}$ into $\mathfrak{N}$.
3. Let $h$ be an embedding. Then there are an extension $\mathfrak{N}^*$ of $\mathfrak{M}$ and an isomorphism $k \colon \mathfrak{N} \to \mathfrak{N}^*$ with $k(h(a)) = a$ for all $a \in M$. If $h$ is elementary, then $\mathfrak{M} \preccurlyeq \mathfrak{N}^*$.
:::

::: proof
For each $\mathcal{L}$-formula $\varphi(x)$ and each tuple $a$ in $M$, @thm:fol-substitution gives
$$ \mathfrak{N}' \models \varphi(c_a) \iff \mathfrak{N} \models \varphi(h(a)) . $$

We call this the rule for names.

*Part 2.* Each sentence of $\mathcal{L}(M)$ has the form $\varphi(c_a)$ for an $\mathcal{L}$-formula $\varphi$. The elementary diagram contains $\varphi(c_a)$ if $\mathfrak{M} \models \varphi(a)$, and $\neg \varphi(c_a)$ if not. So by the rule for names, $\mathfrak{N}'$ is a model of it if and only if $\mathfrak{M} \models \varphi(a)$ and $\mathfrak{N} \models \varphi(h(a))$ are equivalent for all $\varphi$ and $a$.

*Part 1.* In the same way, $\mathfrak{N}'$ is a model of the atomic diagram if and only if this equivalence holds for all atomic $\varphi$. If $h$ is an embedding, it holds for atomic $\varphi$, by @prop:fol-substructure-qf and @thm:fol-isomorphism-invariance. Conversely, suppose that it holds for atomic $\varphi$. The formula $x = y$ shows that $h$ is injective. The formula $f(x) = y$ shows $h(f(a)) = f(h(a))$ for each function symbol $f$, and $c = y$ shows that $h$ sends the value of each constant $c$ to its value. So $h(M)$ is the universe of a substructure of $\mathfrak{N}$. The formulas $R(x)$ show that $h$ keeps each relation in both directions. So $h$ is an isomorphism onto this substructure.

*Part 3.* Choose a set $N^*$ that contains $M$ and a bijection $k \colon N \to N^*$ with $k(h(a)) = a$ for $a \in M$. For example, let $N^*$ be the union of $M$ and a copy of $N \setminus h(M)$ that is disjoint from $M$. Give each symbol the meaning on $N^*$ that makes $k$ an isomorphism. Then the inclusion of $M$ in $N^*$ is the map $k \circ h$. It is an embedding, and it is elementary if $h$ is.
:::

::: lean prop:mstr-diagram
:::

Part 2 contains @lem:lsk-diagram. Part 3 is the meaning of the phrase "up to isomorphism". A model of the elementary diagram does not contain $M$ itself, but it contains a copy, and after renaming the copy is $M$.

::: example ex:mstr-diagram-order (The two diagrams of an order)
The atomic diagram of $(\mathbb{Z}, <)$ says for each two integers which one is smaller. The order $(\mathbb{Q}, <)$ is a model of it, when $c_a$ has the value $a$, since the inclusion is an embedding. It is not a model of the elementary diagram, which contains $\nu(c_0, c_1)$ from @ex:mstr-even-integers.
:::

So the atomic diagram produces extensions and the elementary diagram produces elementary extensions. To find an extension with some property, we add sentences to a diagram and look for a model of all of them.

::: check chk:mstr-diagrams
1. Take the order with the two elements $0 < 1$. Which sentences of the forms $c_i < c_j$, $c_i = c_j$ and their negations belong to its atomic diagram?
2. Let $\mathfrak{M}$ be finite. What are the models of $\operatorname{Diag}_{\mathrm{el}}(\mathfrak{M})$?
3. Which diagram of the field $\mathbb{Q}$ has the field $\mathbb{R}$ as a model?
:::
