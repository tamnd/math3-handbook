---
title: Activities of bases
---

@prop:ttp-counts says that $T(M; 1, 1)$ counts the bases. This section shows that $T(M)$ itself is a sum over the bases, one monomial $x^i y^j$ for each base. The numbers $i$ and $j$ depend on an order of the elements, but the sum does not. This was Tutte's first definition of the polynomial, for graphs [@tutte1954b].

## Active elements

Fix a linear order $<$ on $E$, as in @sec:glt-broken-circuits. For a set $A$ and $e \in E$, we write $A_{>e}$ for the elements of $A$ greater than $e$, and $A_{<e}$ for the elements less than $e$. Let $B$ be a base. For $f \notin B$, the set $C(f, B)$ is the [[fundamental-circuit|fundamental circuit]] of @prop:mtd-fundamental. For $e \in B$, the set $C^{*}(e, B)$ is the fundamental cocircuit: the fundamental circuit of $e$ for the base $E \setminus B$ of $M^{*}$. It meets $B$ only in $e$.

::: definition def:ttp-activity (Active elements) {lean="none: Mathlib has `Matroid.fundCircuit` and `Matroid.fundCocircuit` but no activities; planned for Math3/D13/Ch11Tutte.lean, which is not written yet"}
Let $B$ be a base of $M$. An element $e \in B$ is *internally active* if $e$ is the least element of $C^{*}(e, B)$. An element $f \notin B$ is *externally active* if $f$ is the least element of $C(f, B)$. We write $\operatorname{In}(B)$ and $\operatorname{Ex}(B)$ for the sets of these elements, and call $\lvert \operatorname{In}(B) \rvert$ and $\lvert \operatorname{Ex}(B) \rvert$ the internal and the external activity of $B$. Together these two numbers are the **activity of a basis** $B$.
:::

For a spanning tree $B$ of a connected multigraph, $C(f, B)$ is the cycle that $f$ closes in $B$. The set $C^{*}(e, B)$ is the set of edges between the two parts into which $B \setminus \{e\}$ splits the vertices. @fig:ttp-activities shows both for one spanning tree of $K_4$.

::: figure fig:ttp-activities {fig=d13-ttp-activities width=0.9}
The spanning tree $B = \{13, 14, 23\}$ of $K_4$ (thick), with the order $12 < 13 < 14 < 23 < 24 < 34$. Left: the edge $12$ closes the cycle $\{12, 13, 23\}$ and is its least edge, so $12$ is externally active. The edges $24$ and $34$ close cycles whose least edge is $13$. Right: removing $14$ cuts off the vertex $4$, and the cut $\{14, 24, 34\}$ has the least edge $14$, so $14$ is internally active. The cuts of $13$ and $23$ contain $12$.
:::

::: theorem thm:ttp-activities (Expansion by activities) {lean="none: Mathlib has no Tutte polynomial and no activities; planned for Math3/D13/Ch11Tutte.lean, which is not written yet"}
For each matroid $M$ and each linear order of its elements,
$$ T(M; x, y) = \sum_{B \text{ base}} x^{\lvert \operatorname{In}(B) \rvert} \, y^{\lvert \operatorname{Ex}(B) \rvert} . $$
:::

The proof splits the subsets of $E$ into blocks, one block for each base. The block of $B$ is the *interval* of all sets $A$ with $B \setminus \operatorname{In}(B) \subseteq A \subseteq B \cup \operatorname{Ex}(B)$. @fig:ttp-intervals shows the three blocks for a triangle. We need two facts about the closure. First, if $e \in \operatorname{cl}(X)$, then $X \cup \{e\} \subseteq \operatorname{cl}(X)$, so $\operatorname{cl}(X \cup \{e\}) = \operatorname{cl}(X)$ by @thm:mtd-closure. Second, if $\operatorname{cl}(X) = \operatorname{cl}(Y)$, then $\operatorname{cl}(X \cup \{e\}) = \operatorname{cl}(Y \cup \{e\})$: indeed $X \cup \{e\} \subseteq \operatorname{cl}(Y) \cup \{e\} \subseteq \operatorname{cl}(Y \cup \{e\})$, and @thm:mtd-closure gives one inclusion, and the other one by symmetry. We also use the description of the closure by circuits from @sec:mtd-closure: for $e \notin X$, $e \in \operatorname{cl}(X)$ exactly when some circuit $C$ has $e \in C \subseteq X \cup \{e\}$.

::: figure fig:ttp-intervals {fig=d13-ttp-intervals width=0.85}
The eight subsets of the edges $a < b < c$ of a triangle, split into three intervals. The base $ab$ has $\operatorname{In} = \{a, b\}$ and $\operatorname{Ex} = \emptyset$, and its interval holds $\emptyset$, $a$, $b$ and $ab$. The base $ac$ has $\operatorname{In} = \{a\}$, and its interval holds $c$ and $ac$. The base $bc$ has $\operatorname{Ex} = \{a\}$, and its interval holds $bc$ and $abc$. The terms are $x^2$, $x$ and $y$.
:::

::: proof
Write $\operatorname{In}$ and $\operatorname{Ex}$ for $\operatorname{In}(B)$ and $\operatorname{Ex}(B)$ when $B$ is clear. First an observation. Let $u \in \operatorname{In}$ and $f \in \operatorname{Ex}$. Then $u \notin C(f, B)$. Otherwise $f \in C^{*}(u, B)$ by @lem:mdm-fundamental-pair, so $u < f$, since $u$ is least in $C^{*}(u, B)$, and $f < u$, since $f$ is least in $C(f, B)$.

Step 1: the sum over one interval. Let $I \subseteq \operatorname{In}$, let $X \subseteq \operatorname{Ex}$, and put $A = (B \setminus I) \cup X$. For $f \in X$, the observation gives $C(f, B) \setminus \{f\} \subseteq B \setminus I$, so $f \in \operatorname{cl}(B \setminus I)$. Adding the elements of $X$ one at a time, the first closure fact gives $\operatorname{cl}(A) = \operatorname{cl}(B \setminus I)$. A set and its closure have the same rank, and $B \setminus I$ is independent. So $r(A) = r(E) - \lvert I \rvert$ and $\lvert A \rvert - r(A) = \lvert X \rvert$. The terms of these sets in @eq:ttp-tutte add up to
$$ \sum_{I \subseteq \operatorname{In}} \sum_{X \subseteq \operatorname{Ex}} (x - 1)^{\lvert I \rvert} (y - 1)^{\lvert X \rvert} = x^{\lvert \operatorname{In} \rvert} \, y^{\lvert \operatorname{Ex} \rvert} , $$
by the binomial theorem.

Step 2: each set $A \subseteq E$ lies in at most one interval. For $A$ put
$$ J = \{ a \in A : a \notin \operatorname{cl}(A_{>a}) \} , \qquad L = \{ w \in E \setminus A : w \notin \operatorname{cl}(A \cup (E \setminus A)_{<w}) \} . $$
Let $A$ lie in the interval of $B$. We show $A \cap B = J$ and $B \setminus A = L$. Then $B = J \cup L$ is fixed by $A$. In each case below, $H$ is the hyperplane $E \setminus C^{*}(u, B)$ of part 3 of @prop:mdm-cocircuits, for the element $u \in B$ in question. It is a flat that does not contain $u$, so a set inside $H$ has its closure inside $H$.

- Let $a \in A \setminus B$. Then $a \in \operatorname{Ex}$, and the elements of $C(a, B) \setminus \{a\}$ are in $B$ and greater than $a$. None of them is in $B \setminus A \subseteq \operatorname{In}$, by the observation. So $C(a, B) \setminus \{a\} \subseteq A_{>a}$, the circuit description gives $a \in \operatorname{cl}(A_{>a})$, and $a \notin J$.
- Let $u \in A \cap B$, and let $z \in A_{>u} \cap C^{*}(u, B)$. Then $z \notin B$, so $z \in \operatorname{Ex}$. By @lem:mdm-fundamental-pair, $u \in C(z, B)$, so $z < u$, which is false. So $A_{>u} \subseteq H$, $u \notin \operatorname{cl}(A_{>u})$, and $u \in J$.
- Let $u \in B \setminus A$, so $u \in \operatorname{In}$. Let $z \in C^{*}(u, B)$ lie in $A \cup (E \setminus A)_{<u}$. Then $z \ne u$, so $z \notin B$ and $u < z$. If $z \in A$, then $z \in \operatorname{Ex}$, which the observation forbids. So $z \notin A$ and $z < u$, which is false. So $A \cup (E \setminus A)_{<u} \subseteq H$, and $u \in L$.
- Let $w \notin A \cup B$. Let $u \in C(w, B) \cap (B \setminus A)$. Then $u \in \operatorname{In}$, and $w \in C^{*}(u, B)$ by @lem:mdm-fundamental-pair, so $u < w$. So $C(w, B) \setminus \{w\} \subseteq A \cup (E \setminus A)_{<w}$, the circuit description puts $w$ in the closure of this set, and $w \notin L$.

Step 3: each set $A$ lies in an interval. Take $J$ and $L$ as in Step 2. For each $e \in E$ we show $\operatorname{cl}(A_{>e}) = \operatorname{cl}(J_{>e})$, by induction on $\lvert A_{>e} \rvert$. If $A_{>e} = \emptyset$, there is nothing to show. Otherwise let $a$ be the least element of $A_{>e}$. Then $A_{>e} = A_{>a} \cup \{a\}$, and $\operatorname{cl}(A_{>a}) = \operatorname{cl}(J_{>a})$ by induction. If $a \in J$, the second closure fact gives the claim. If $a \notin J$, then $a \in \operatorname{cl}(J_{>a})$, and the first fact gives $\operatorname{cl}(A_{>e}) = \operatorname{cl}(A_{>a}) = \operatorname{cl}(J_{>a}) = \operatorname{cl}(J_{>e})$. The same argument gives $\operatorname{cl}(A) = \operatorname{cl}(J)$, and then, by induction on $\lvert (E \setminus A)_{<z} \rvert$, $\operatorname{cl}(A \cup (E \setminus A)_{<z}) = \operatorname{cl}(J \cup L_{<z})$ for each $z$. With all of $E \setminus A$ added, this gives $\operatorname{cl}(J \cup L) = \operatorname{cl}(E) = E$.

So each $a \in J$ is outside $\operatorname{cl}(J_{>a})$, and each $w \in L$ is outside $\operatorname{cl}(J \cup L_{<w})$. Adding to an independent set $S$ an element outside $\operatorname{cl}(S)$ raises the rank by $1$, so $S$ stays independent. Add the elements of $J$ from the largest down, and then those of $L$ from the least up. So $B = J \cup L$ is independent, and it spans $E$, so it is a base. It remains to show $L \subseteq \operatorname{In}(B)$ and $A \setminus J \subseteq \operatorname{Ex}(B)$. Then $B \setminus \operatorname{In}(B) \subseteq J \subseteq A \subseteq B \cup \operatorname{Ex}(B)$.

- Let $f \in A \setminus J$. Then $f \notin B$ and $f \in \operatorname{cl}(J_{>f})$. So a circuit $C$ has $f \in C \subseteq J_{>f} \cup \{f\} \subseteq B \cup \{f\}$. So $C = C(f, B)$ by @prop:mtd-fundamental, and $f$ is its least element.
- Let $u \in L$, and let $z \in C^{*}(u, B)$ with $z < u$. Then $z \notin B$, and $u \in C(z, B)$ by @lem:mdm-fundamental-pair. If $z \in A$, then $C(z, B) \subseteq J \cup \{z\}$ by the first case, which is false since $u \in L$. If $z \notin A$, then $z \notin L$, so $z \in \operatorname{cl}(J \cup L_{<z})$, and as in the first case $C(z, B) \subseteq J \cup L_{<z} \cup \{z\}$. Then $u < z$, which is false. So $u$ is least in $C^{*}(u, B)$.

By Steps 2 and 3 the intervals split the subsets of $E$. Summing Step 1 over the bases gives the theorem.
:::

::: corollary cor:ttp-coefficients (Coefficients count bases) {lean="none: Mathlib has no Tutte polynomial and no activities; planned for Math3/D13/Ch11Tutte.lean, which is not written yet"}
Let $T(M; x, y) = \sum_{i, j} t_{ij} x^i y^j$. For each linear order of $E$, the number of bases $B$ with $\lvert \operatorname{In}(B) \rvert = i$ and $\lvert \operatorname{Ex}(B) \rvert = j$ is $t_{ij}$. So this number does not depend on the order.
:::

::: proof
Compare the coefficients of $x^i y^j$ in @def:ttp-tutte and @thm:ttp-activities.
:::

Tutte defined his polynomial for connected graphs by the sum of @thm:ttp-activities, with the largest element of each circuit and cut in place of the least. He proved that the sum does not depend on the order, and called this "apparently a new result about spanning trees" [@tutte1954b]. Reversing the order turns his rule into ours. Here is the expansion for $K_4$ with the order $12 < 13 < 14 < 23 < 24 < 34$. The program of @sec:ttp-recursion computes it and checks @thm:ttp-activities and the intervals for each matroid on at most five elements, in random orders.

| Tree | In | Ex | Term | Tree | In | Ex | Term |
|---|---|---|---|---|---|---|---|
| 12, 13, 14 | 12, 13, 14 | none | $x^3$ | 12, 24, 34 | 12 | 23 | $xy$ |
| 12, 13, 24 | 12, 13 | none | $x^2$ | 13, 14, 23 | 14 | 12 | $xy$ |
| 12, 13, 34 | 12, 13 | none | $x^2$ | 13, 14, 24 | 13 | 12 | $xy$ |
| 12, 14, 23 | 12, 14 | none | $x^2$ | 13, 23, 24 | none | 12 | $y$ |
| 12, 14, 34 | 12 | 13 | $xy$ | 13, 23, 34 | none | 12 | $y$ |
| 12, 23, 24 | 12 | none | $x$ | 13, 24, 34 | none | 12, 23 | $y^2$ |
| 12, 23, 34 | 12 | none | $x$ | 14, 23, 24 | none | 12, 13 | $y^2$ |
| 14, 24, 34 | none | 12, 13, 23 | $y^3$ | 14, 23, 34 | none | 12, 13 | $y^2$ |

The columns In and Ex list the internally and the externally active edges. The sum of the terms is $x^3 + 3x^2 + 2x + 4xy + 2y + 3y^2 + y^3$, the polynomial of @fig:ttp-grid.

::: check chk:ttp-activities

1. Find $\operatorname{In}(B)$ and $\operatorname{Ex}(B)$ for each base $B$ of the triangle with the order $c < b < a$, and check that the terms add up to $x^2 + x + y$.
2. Let $e$ be the least element of a set $E$ that is not empty. Show that $e \in \operatorname{In}(B) \cup \operatorname{Ex}(B)$ for each base $B$. What does this say about the constant term of $T(M)$?
3. In the table of $K_4$, check the row of the tree $\{12, 24, 34\}$ by finding the cycles and the cuts.
:::
