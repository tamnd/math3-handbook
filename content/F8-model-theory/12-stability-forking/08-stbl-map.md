---
title: The map of theories
---

A theory that is not stable has long staircases. There are two different reasons for a long staircase. Either a formula cuts out all subsets of large finite sets, or a family of definable sets grows step by step. The two reasons give a map with four regions.

::: definition def:stbl-ip-sop (Independence property and strict order property)
Let $\varphi(x, y)$ be a formula and $T$ a complete theory.

1. The formula $\varphi$ has the **independence property** in $T$ if the following holds for each $n$. In a model of $T$ there are tuples $a_1, \dots, a_n$ and a tuple $b_S$ for each $S \subseteq \{1, \dots, n\}$ such that $\models \varphi(a_i, b_S)$ if and only if $i \in S$.
2. The formula $\varphi$ has the **strict order property** in $T$ if for each $n$ there are, in a model $\mathfrak{M}$ of $T$, tuples $b_1, \dots, b_n$ such that $\varphi(\mathfrak{M}, b_1) \subsetneq \varphi(\mathfrak{M}, b_2) \subsetneq \dots \subsetneq \varphi(\mathfrak{M}, b_n)$.

The theory $T$ has one of these properties if some formula has it in $T$.
:::

For each $n$ both conditions are sentences, so the choice of the model does not matter. The name "independence property" has nothing to do with the independence of Section 12.7. It speaks of the $n$ sets of the tuples $b$ with $\varphi(a_i, b)$. As in a Venn diagram, each combination of inside and outside occurs.

::: lemma lem:stbl-two-reasons (Each property gives staircases)
A formula with the independence property has the order property, and so has a formula with the strict order property.
:::

::: proof
In the first case let $b_j = b_S$ with $S = \{1, \dots, j - 1\}$. Then $\varphi(a_i, b_j)$ is true if and only if $i < j$. In the second case let $n \geq 1$, take a chain of length $n + 1$, and let $a_i$ be a tuple in $\varphi(\mathfrak{M}, b_{i+1})$ that is not in $\varphi(\mathfrak{M}, b_i)$, for $i \leq n$. Then $\varphi(a_i, b_j)$ is true if and only if $j \geq i + 1$.
:::

There is no third reason.

::: theorem thm:stbl-dividing-line (The two reasons)
Let $T$ be a complete theory with infinite models. Then $T$ is not stable if and only if $T$ has the independence property or the strict order property.
:::

One direction is the lemma. @exr:stbl-dividing-line leads through a full proof of the other. The theorem is due to Shelah; a proof is in [@chernikov2015, Theorem 2.46]. @fig:stbl-map shows the four regions.

::: figure fig:stbl-map {fig=f8-stbl-map width=0.95}
The map with examples in each region. The stable theories have neither property, and the ω-stable theories are some of them. The vector spaces are over a countable field. The picture leaves out many finer regions, and the areas have no meaning.
:::

## The four regions

::: example ex:stbl-map-order (Dense orders)
In $(\mathbb{Q}, <)$ the sets $\{x : x < b\}$ form a chain, so the strict order property holds. The independence property fails for each formula $\varphi(x, y)$. Let $x$ have length $n$ and $y$ length $m$, and take tuples $a_1, \dots, a_N$ in $\mathbb{Q}$. Their entries form a set $F$ of at most $nN$ numbers. By @thm:dfn-dlo-qe the set $\{i : \mathbb{Q} \models \varphi(a_i, b)\}$ depends only on the place of each entry of $b$ in the order of $F$ and on the order of the entries of $b$ among themselves. So there are at most $c_m (2nN + 1)^m$ such sets, where $c_m$ is the number of ways to order $m$ numbers with ties. For large $N$ this is less than $2^N$.
:::

::: example ex:stbl-map-random (The random graph)
Let $E$ be the edge relation of the random graph. For different vertices $a_1, \dots, a_n$ and each $S$ the extension property gives a vertex $b_S$ that is joined to exactly the $a_i$ with $i \in S$. So $E(x, y)$ has the independence property.

*No formula has the strict order property.* Let $\varphi(x, y)$ have it, where $x$ has length $n$ and $y$ length $m$. Let $D_i = \varphi(\mathfrak{R}, b_i)$ with $D_0 \subsetneq D_1 \subsetneq \dots \subsetneq D_{2n+1}$. There are finitely many quantifier-free types of $2m$ vertices. So by @cor:cpct-finite-ramsey we may choose the chain such that all pairs $(b_i, b_j)$ with $i < j$ have the same quantifier-free type. We may take it to have at least four terms. Then each coordinate of the $b_i$ is constant along the chain, or its vertex in $b_i$ is different from all entries of the other $b_j$.

Let $c \in D_{n+1} \setminus D_n$. The tuple $c$ has $n$ entries, and each entry is a nonconstant coordinate of at most one $b_i$. So there are $i \leq n$ and $j \geq n + 1$ such that no entry of $c$ is a nonconstant coordinate of $b_i$ or $b_j$. Then $c \in D_j$ and $c \notin D_i$. The extension property gives a tuple $c'$ that is related to $b_i$ as $c$ is to $b_j$, and to $b_j$ as $c$ is to $b_i$. We keep the entries of $c$ that are constant coordinates, and we choose new vertices for the others, one after the other. The random graph eliminates quantifiers (@thm:frai-random-graph), so $c' \in D_i$ and $c' \notin D_j$. This contradicts $D_i \subseteq D_j$.
:::

@ex:stbl-random-graph-order also promised that no formula $\rho(x, x')$ defines a linear order on an infinite set $X$ of vertices. Up to equivalence $\rho$ is a Boolean combination of $x = x'$, $E(x, x')$ and finitely many formulas in $x$ or in $x'$ only. Infinitely many vertices of $X$ agree on all these last formulas. For two of them, $u$ and $v$, the formulas $\rho(u, v)$ and $\rho(v, u)$ are equivalent, since $E$ is symmetric.

::: example ex:stbl-map-arithmetic (Arithmetic)
The structure $(\mathbb{N}, +, \cdot)$ has both properties. The formula $\exists z \, (x + z = y)$ defines the order. The formula $\exists z \, (x \cdot z = y)$ says that $x$ divides $y$. For different primes $a_1, \dots, a_n$ let $b_S$ be the product of the $a_i$ with $i \in S$. Then $a_i$ divides $b_S$ if and only if $i \in S$.
:::

Fields occur in all four regions. Algebraically closed fields are ω-stable. The ordered field of the real numbers has the strict order property. It does not have the independence property; Section 13.8 proves this for sets on a line. The infinite fields that satisfy all sentences true in all finite fields are called *pseudofinite*. They have the independence property [@chatzidakis2009, 6.7]. By a theorem of Julia Robinson, $\mathbb{N}$ is definable in the field $\mathbb{Q}$ [@robinson1949]. So this field has both properties.

## The Vapnik-Chervonenkis dimension

The independence property has a number. A family $\mathcal{S}$ of subsets of a set $X$ *shatters* a finite set $F \subseteq X$ if each subset of $F$ is of the form $F \cap S$ with $S \in \mathcal{S}$. The *VC dimension* of $\mathcal{S}$ is the largest size of a finite set that $\mathcal{S}$ shatters, or $\infty$ if there is no largest size.

::: proposition prop:stbl-vc-dimension (Independence property and VC dimension)
Let $\varphi(x, y)$ be a formula, $\mathfrak{M} \models T$, and let $d$ be the VC dimension of the family of the sets $\varphi(\mathfrak{M}, b)$ with $b$ in $M$.

1. The number $d$ is the same for all models of $T$, and $d$ is finite if and only if $\varphi$ does not have the independence property.
2. If $\varphi$ has a longest staircase, then $d$ is at most its length.
3. If $d$ is finite, then the VC dimension $d^*$ of the opposite formula $\varphi^*$ is less than $2^{d + 1}$.
:::

::: proof
1. The tuples $a_1, \dots, a_n$ and $b_S$ in @def:stbl-ip-sop say that $\{a_1, \dots, a_n\}$ is shattered. For each $n$ this is one sentence.

2. By the proof of @lem:stbl-two-reasons a shattered set with $n$ elements gives a staircase of length $n$.

3. Suppose that $\varphi^*$ shatters a set of $2^{d+1}$ tuples. We number them as $b_S$ with $S \subseteq \{0, \dots, d\}$. For each $i \leq d$ there is a tuple $a_i$ such that $\varphi(a_i, b_S)$ is true exactly for the $S$ that contain $i$. So the sets $\varphi(\mathfrak{M}, b_S)$ cut out all subsets of $\{a_0, \dots, a_d\}$. The $a_i$ are different, since $S = \{i\}$ separates $a_i$ from the others. So $d + 1$ elements are shattered, a contradiction.
:::

So $\varphi$ has the independence property if and only if $\varphi^*$ has it. Laskowski found the link between the two notions [@laskowski1992].

## Independence without stability

The random graph is not stable, but it has a notion of independence with most of the rules. A theory $T$ is *simple* if each type $p \in S_n(A)$ does not divide over some $A_0 \subseteq A$ with $\lvert A_0 \rvert \leq \lvert \mathcal{L} \rvert$. Stable theories are simple, by part 4 of @thm:stbl-general-base. The random graph and the pseudofinite fields have simple theories ([@chernikov2015, Section 3], [@chatzidakis2009, 6.12]). Simple theories do not have the strict order property [@casanovas2007, Section 2].

In a simple theory a type over a model can have many extensions that do not fork. What survives is a rule for putting two of them together. Consider a relation $a \mathrel{\perp\!\!\!\perp}_C b$ between tuples over small sets $C$. It satisfies the *independence theorem over models* if the following holds. Let $a$ and $a'$ have the same type over a model $\mathfrak{M}$, and let $a \mathrel{\perp\!\!\!\perp}_M b$, $a' \mathrel{\perp\!\!\!\perp}_M b'$ and $b \mathrel{\perp\!\!\!\perp}_M b'$. Then some $a''$ with $a'' \mathrel{\perp\!\!\!\perp}_M b b'$ has the type of $a$ over $Mb$ and the type of $a'$ over $Mb'$.

::: theorem thm:stbl-kim-pillay (Kim and Pillay)
Let $T$ be complete with infinite models. Then $T$ is simple if and only if there is a relation $\mathrel{\perp\!\!\!\perp}$ in $\mathbb{U}$ that satisfies the axioms of an independence relation [@casanovas2007, Definition 12.2] and the independence theorem over models. If there is one, then it is the relation "does not fork".
:::

The axioms are invariance under automorphisms, monotonicity, transitivity, extension, finite character and local character, as in @thm:stbl-independence. We do not prove this theorem; see [@casanovas2007, Theorem 12.21] and the original paper [@kimpillay1997]. The practical use is this. To show that a theory is simple, guess the independence and check the rules.

::: check chk:stbl-map

1. In which region is the theory of an equivalence relation with infinitely many infinite classes?
2. Show that $x = y$ in an infinite set has VC dimension $1$.
3. Let $\varphi(x, y)$ have the strict order property. Show that the formula $\neg \varphi(x, y)$ has it.
:::
