---
title: Bases and dimension
---

The exchange property is the step in linear algebra that makes all bases of a space equally large. We take it as an axiom, prove the theorem on bases once, and apply it to strongly minimal sets.

::: definition def:morr-pregeometry (Pregeometry)
A **pregeometry** is a set $X$ with a map $\operatorname{cl}$ from subsets of $X$ to subsets of $X$ that satisfies the following for all $B, C \subseteq X$ and $b, c \in X$.

1. $B \subseteq \operatorname{cl}(B)$ and $\operatorname{cl}(\operatorname{cl}(B)) = \operatorname{cl}(B)$.
2. If $B \subseteq C$, then $\operatorname{cl}(B) \subseteq \operatorname{cl}(C)$.
3. If $c \in \operatorname{cl}(B)$, then $c \in \operatorname{cl}(B_0)$ for a finite set $B_0 \subseteq B$.
4. If $c \in \operatorname{cl}(B \cup \{b\})$ and $c \notin \operatorname{cl}(B)$, then $b \in \operatorname{cl}(B \cup \{c\})$.

A set $B \subseteq X$ is *independent* if $b \notin \operatorname{cl}(B \setminus \{b\})$ for each $b \in B$. A *basis* of $Y \subseteq X$ is an independent set $B \subseteq Y$ with $Y \subseteq \operatorname{cl}(B)$.
:::

A vector space with the span is a pregeometry. So is a strongly minimal set with the algebraic closure.

::: corollary cor:morr-acl-pregeometry (Algebraic closure on a strongly minimal set)
Let $D$ be a minimal definable set in $\mathfrak{M}$ that is defined over $A \subseteq M$. For $B \subseteq D$ put $\operatorname{cl}_A(B) = \operatorname{acl}(A \cup B) \cap D$. If $D \subseteq M^n$, we use the entries of the tuples in $B$, and $\operatorname{cl}_A(B)$ consists of the tuples in $D$ with entries in the closure. Then $D$ with $\operatorname{cl}_A$ is a pregeometry.
:::

::: proof
Properties 1 to 3 follow from parts 1 to 4 of @prop:mstr-closure-rules. Property 4 is @thm:morr-exchange for the parameter set $A \cup B$.
:::

::: theorem thm:morr-bases (Bases)
Let $X$ be a pregeometry and $Y \subseteq X$.

1. If $I \subseteq Y$ is independent, $I \subseteq Z \subseteq Y$ and $Y \subseteq \operatorname{cl}(Z)$, then there is a basis $B$ of $Y$ with $I \subseteq B \subseteq Z$. In particular $Y$ has a basis.
2. Any two bases of $Y$ have the same size.
:::

::: proof
*A remark.* If $I$ is independent and $y \notin \operatorname{cl}(I)$, then $I \cup \{y\}$ is independent. Otherwise some $b \in I$ lies in $\operatorname{cl}((I \setminus \{b\}) \cup \{y\})$. It does not lie in $\operatorname{cl}(I \setminus \{b\})$. By exchange $y \in \operatorname{cl}(I)$, a contradiction.

*Part 1.* Consider the independent sets $J$ with $I \subseteq J \subseteq Z$. The union $J$ of a chain of such sets is independent. Otherwise some $b \in J$ lies in the closure of a finite part of $J \setminus \{b\}$, and this part and $b$ lie in one member of the chain. By Zorn's lemma (@thm:cho-zorn) there is a maximal such set $B$. By the remark $Z \subseteq \operatorname{cl}(B)$. So $Y \subseteq \operatorname{cl}(Z) \subseteq \operatorname{cl}(B)$.

*Part 2, finite case.* Let $B$ be a basis of $Y$ with $n$ elements, and let $c_1, \dots, c_m \in Y$ be different elements of an independent set. We show $m \leq n$. For $j = 0, 1, \dots, m$ we find a set $B_j \subseteq B$ with $n - j$ elements such that $Y \subseteq \operatorname{cl}(\{c_1, \dots, c_j\} \cup B_j)$. Put $B_0 = B$. Let $B_j$ be given with $j < m$. Then $c_{j+1} \in \operatorname{cl}(\{c_1, \dots, c_j\} \cup B_j)$. Choose $F \subseteq B_j$ as small as possible with $c_{j+1} \in \operatorname{cl}(\{c_1, \dots, c_j\} \cup F)$. The set $F$ is not empty, since the $c_i$ are independent. Let $b \in F$. By exchange $b \in \operatorname{cl}(\{c_1, \dots, c_{j+1}\} \cup (F \setminus \{b\}))$. So $B_{j+1} = B_j \setminus \{b\}$ has the property. Since $B_m$ has $n - m$ elements, $m \leq n$. So a second basis is finite, and by symmetry both have the same size.

*Part 2, infinite case.* Let $B$ and $C$ be infinite bases. For each $b \in B$ choose a finite $C_b \subseteq C$ with $b \in \operatorname{cl}(C_b)$, and let $C'$ be the union of the sets $C_b$. Then $Y \subseteq \operatorname{cl}(B) \subseteq \operatorname{cl}(C')$. If there were a $c \in C \setminus C'$, then $c \in \operatorname{cl}(C \setminus \{c\})$, a contradiction. So $C = C'$, and $\lvert C \rvert \leq \lvert B \rvert \cdot \aleph_0 = \lvert B \rvert$ (@thm:crd-hessenberg). By symmetry the sizes are equal.
:::

The size of a basis of $Y$ is the *dimension* $\dim(Y)$. For a strongly minimal $D$ over $A$ and $Y \subseteq D$ we write $\dim(Y/A)$ for the dimension of $Y$ in the pregeometry $\operatorname{cl}_A$. For a tuple $b = (b_1, \dots, b_n)$ in $D$ we write $\dim(b/A)$ for the dimension of the set of its entries. Dimensions add: $\dim(b, c / A) = \dim(b / A) + \dim(c / A \cup b)$. To see this, take a basis of $b$ over $A$ and extend it by entries of $c$. The new entries form a basis of $c$ over $A \cup b$.

## Models with a dimension

::: lemma lem:morr-independent-type (The type of an independent tuple)
Let $\varphi$ be a strongly minimal formula over $A \subseteq M$. Let $\mathfrak{M}$ and $\mathfrak{N}$ be structures, and let $f \colon A \to N$ be a partial elementary map from $\mathfrak{M}$ to $\mathfrak{N}$. Let $b_1, \dots, b_n$ be independent over $A$ in $\varphi(\mathfrak{M})$, and $c_1, \dots, c_n$ independent over $f(A)$ in $\varphi(\mathfrak{N})$. Then $f \cup \{(b_i, c_i) : i \leq n\}$ is partial elementary.
:::

::: proof
Here $\varphi(\mathfrak{N})$ is the set that the formula defines after $f$ is applied to its parameters. It is strongly minimal too, since test 3 of @prop:morr-sm-tests is a set of first-order conditions on the parameters. We use induction on $n$, and we put $b' = (b_1, \dots, b_{n-1})$ and $c' = (c_1, \dots, c_{n-1})$. By induction $f \cup \{(b', c')\}$ is partial elementary. Let $\psi(x, y)$ be over $A$, and let $\psi^f$ be its image under $f$. Suppose that $\psi(b_n, b')$ holds. Since $b_n \notin \operatorname{acl}(A \cup b')$, the solutions of $\varphi(x) \wedge \neg \psi(x, b')$ are finite in number, say there are $m$ of them. The same number is right for $\varphi^f(x) \wedge \neg \psi^f(x, c')$ in $\mathfrak{N}$. Since $c_n \notin \operatorname{acl}(f(A) \cup c')$, the element $c_n$ is not one of them. So $\psi^f(c_n, c')$ holds. The case of $\neg \psi$ is the same.
:::

::: theorem thm:morr-dimension-model (A model is determined by its dimension)

1. In the situation of @lem:morr-independent-type let $\dim(\varphi(\mathfrak{M}) / A) = \dim(\varphi(\mathfrak{N}) / f(A))$. Then $f$ extends to a partial elementary map that restricts to a bijection from $\varphi(\mathfrak{M})$ to $\varphi(\mathfrak{N})$. Each bijection between two bases extends in this way.
2. Let $T$ be strongly minimal. Two models of $T$ are isomorphic if and only if they have the same dimension over $\emptyset$.
3. Let $T$ be strongly minimal, $\mathfrak{M} \models T$ and $K \subseteq M$ with $\operatorname{acl}(K) = K$. If $K$ is infinite, then $K$ is the universe of an elementary substructure of $\mathfrak{M}$.
4. A strongly minimal theory in a countable language is $\kappa$-categorical for each $\kappa > \aleph_0$.
:::

::: proof
*Part 1.* Let $B$ and $C$ be bases of $\varphi(\mathfrak{M})$ over $A$ and of $\varphi(\mathfrak{N})$ over $f(A)$, and $g \colon B \to C$ a bijection. By @lem:morr-independent-type, $f \cup g$ is partial elementary, since a formula mentions finitely many elements of $B$. Consider the partial elementary maps $h \supseteq f \cup g$ whose domain lies in $\operatorname{acl}(A \cup B)$. By Zorn's lemma there is a maximal one. Suppose that some $d \in \operatorname{acl}(A \cup B)$ is not in its domain $H$. Let $\theta(x)$ be a formula over $H$ with $\theta(d)$ whose number $m$ of solutions is as small as possible. Then $\theta^h$ has $m \geq 1$ solutions in $\mathfrak{N}$. Let $e$ be one of them. If $\psi$ is over $H$ and $\psi(d)$ holds, then $\theta \wedge \psi$ has $m$ solutions by the choice of $\theta$. So $\psi$ holds at all solutions of $\theta$, and $\psi^h$ holds at $e$. So $h \cup \{(d, e)\}$ is partial elementary, against the choice of $h$. So the domain of $h$ is $\operatorname{acl}(A \cup B)$, which contains the entries of all elements of $\varphi(\mathfrak{M})$. The map $h$ is injective, and it maps $\varphi(\mathfrak{M})$ into $\varphi(\mathfrak{N})$. Let $e \in \varphi(\mathfrak{N}) \subseteq \operatorname{acl}(f(A) \cup C)$. Then $e$ is one of the finitely many solutions of a formula $\varphi^h \wedge \theta^h$ over $f(A) \cup C$. The solutions of $\varphi \wedge \theta$ in $\mathfrak{M}$ have the same number and are mapped to different solutions. So $e$ is in the image.

*Part 2.* An isomorphism carries bases to bases. If the dimensions are equal, take $A = \emptyset$ in part 1 and let $\varphi$ be $x = x$. The empty map is partial elementary, since $T$ is complete. The map of part 1 is a bijection from $M$ to $N$ that keeps all formulas.

*Part 3.* We use the test of Tarski and Vaught (@thm:lsk-tarski-vaught). The set $K$ is a substructure, since values of terms at elements of $K$ lie in $\operatorname{acl}(K)$. Let $\psi(x)$ be a formula over $K$ with a solution in $M$. If it has finitely many solutions, then they lie in $\operatorname{acl}(K) = K$. Otherwise its solutions are cofinite in $M$, and one of them is in the infinite set $K$.

*Part 4.* Let $\mathfrak{M}$ be a model of size $\kappa$ with a basis $B$. Then $M = \operatorname{acl}(B)$, so $\kappa \leq \lvert B \rvert + \aleph_0$ by part 5 of @prop:mstr-closure-rules. Since $\kappa > \aleph_0$, we get $\lvert B \rvert = \kappa$. So all models of size $\kappa$ have dimension $\kappa$, and part 2 applies.
:::

@fig:morr-dimension shows part 2.

::: figure fig:morr-dimension {fig=f8-morr-dimension width=0.8}
Two models of a strongly minimal theory with bases of three elements. The bijection of the bases extends to an isomorphism. The picture shows a few of the other elements. It does not show that the extension needs a choice, as for conjugate roots of a polynomial.
:::

::: example ex:morr-dimensions (The dimension in four theories)

1. *Infinite sets.* Each set is independent. The dimension of a model is its size.
2. *Vector spaces over $K$.* The dimension is the usual one. If $K$ is finite, only infinite dimensions occur in the models. If $K$ is infinite, a model is a space of dimension at least $1$.
3. *Algebraically closed fields.* By @thm:acfm-closure the closure of $A$ consists of the elements that are algebraic over the field generated by $A$. So a basis over $\emptyset$ is a [[transcendence-basis|transcendence basis]] over the prime field, and part 2 of the theorem is @prop:aclo-closed-isomorphic.
4. *The integers with successor.* The closure of $A$ is the union of the chains that meet $A$, by the automorphisms in @ex:morr-sm-examples. So the dimension is the number of the chains. The axioms "$S$ is a bijection without finite cycles" have one model of each uncountable size, so they are complete (@thm:mstr-vaught). So the countable models of the theory have $1, 2, 3, \dots$ or $\aleph_0$ chains, and there are $\aleph_0$ of them up to isomorphism.
:::

Chapter 11 shows how a strongly minimal set controls the models of each theory in a countable language that is categorical in an uncountable size.

::: check chk:morr-pregeometry

1. Find a basis of $\{(1,0,0), (0,1,0), (1,1,0), (2,0,0)\}$ in $\mathbb{Q}^3$ with the span that contains $(1,1,0)$ and lies in the set.
2. Let $\operatorname{cl}(B) = B$ if $B$ has at most one element and $\operatorname{cl}(B) = X$ otherwise. Show that this is a pregeometry on each set $X$ with at least two elements, and find its dimension.
3. How many countable models up to isomorphism does the theory of infinite vector spaces over $\mathbb{Q}$ have, and how many over $\mathbb{F}_2$?
:::
