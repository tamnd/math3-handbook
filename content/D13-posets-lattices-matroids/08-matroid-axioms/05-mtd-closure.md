---
title: Closure, flats and hyperplanes
---

The span of a set of vectors holds the vectors that add nothing new to the set. This section defines the same thing in each matroid. The result is a closure operator in the sense of @sec:dml-closure with one more law, the exchange law, and this law again characterizes matroids. The closed sets, the flats, are the subject of Chapter 9.

## Closure

::: definition def:mtd-closure (Closure) {lean="none: Mathlib has `Matroid.closure`; planned for Math3/D13/Ch08Matroid.lean, which is not written yet"}
Let $M$ be a matroid on $E$ with rank function $r$. The **closure in a matroid** is defined as follows: the closure of a set $A \subseteq E$ in $M$ is
$$ \operatorname{cl}(A) = \{ e \in E : r(A \cup \{e\}) = r(A) \} . $$ {#eq:mtd-closure}
A set $A$ *spans* $e$ if $e \in \operatorname{cl}(A)$.
:::

Each $e \in A$ has $r(A \cup \{e\}) = r(A)$, so $A \subseteq \operatorname{cl}(A)$. For a vector matroid $M[\varphi]$, the closure of $A$ is the set of the elements $e$ with $\varphi(e)$ in the span of the vectors of $A$. In particular $\operatorname{cl}(\emptyset)$ is the set of loops of $M$, in each matroid.

Circuits describe the closure too. *For $e \notin A$, we have $e \in \operatorname{cl}(A)$ exactly when some circuit $C$ has $e \in C \subseteq A \cup \{e\}$.* Indeed, let $I$ be a base of $A$. If $r(A \cup \{e\}) = r(A)$, then $I \cup \{e\}$ is dependent, and the circuit $C(e, I)$ of @prop:mtd-fundamental lies in $A \cup \{e\}$ and contains $e$. Conversely, let $C$ be such a circuit. Then $A \cup C = A \cup \{e\}$ and $A \cap C = C \setminus \{e\}$, and (R3) gives
$$ r(A \cup \{e\}) + r(C \setminus \{e\}) \le r(A) + r(C) . $$
Since $r(C) = \lvert C \rvert - 1 = r(C \setminus \{e\})$, we get $r(A \cup \{e\}) \le r(A)$.

Recall from @sec:dml-closure that a closure operator on $E$ is a map $A \mapsto \overline{A}$ on the subsets of $E$ with three properties: $A \subseteq \overline{A}$; if $A \subseteq B$ then $\overline{A} \subseteq \overline{B}$; and $\overline{\overline{A}} = \overline{A}$. Chapter 4 writes $\overline{A}$; in this chapter we write $\operatorname{cl}(A)$.

::: theorem thm:mtd-closure (The laws of closure) {lean="none: Mathlib has `Matroid.closure` and `Matroid.closure_exchange`; the converse is planned for Math3/D13/Ch08Matroid.lean, which is not written yet"}
Let $E$ be a finite set.

1. The closure of a matroid on $E$ is a closure operator, and it has the *exchange law*:
   - (CL4) if $e \notin \operatorname{cl}(A)$ and $e \in \operatorname{cl}(A \cup \{f\})$, then $f \in \operatorname{cl}(A \cup \{e\})$.
2. Conversely, let $\operatorname{cl}$ be a closure operator on $E$ with (CL4). Let $\mathcal{I}$ be the family of the sets $I \subseteq E$ with $e \notin \operatorname{cl}(I \setminus \{e\})$ for each $e \in I$. Then $(E, \mathcal{I})$ is a matroid, and its closure is $\operatorname{cl}$. No other matroid on $E$ has this closure.
:::

In a vector space the exchange law is familiar. If $v$ is not in the span of $A$ but is in the span of $A \cup \{w\}$, then $v = a + \lambda w$ with $a$ in the span of $A$ and $\lambda \neq 0$. So $w = \lambda^{-1}(v - a)$ is in the span of $A \cup \{v\}$.

::: proof
Part 1. First, $r(\operatorname{cl}(A)) = r(A)$. Each element of $\operatorname{cl}(A)$ does not raise the rank of $A$. By the lemma in the proof of @thm:mtd-rank, which uses only (R1) to (R3), all of them together do not raise it. Now the four laws.

- We saw $A \subseteq \operatorname{cl}(A)$.
- Let $A \subseteq B$ and $e \in \operatorname{cl}(A)$. Apply (R3) to $A \cup \{e\}$ and $B$. Their intersection contains $A$, so its rank is at least $r(A) = r(A \cup \{e\})$. So $r(B \cup \{e\}) \le r(A \cup \{e\}) + r(B) - r(A) = r(B)$, and $e \in \operatorname{cl}(B)$.
- Let $e \in \operatorname{cl}(\operatorname{cl}(A))$. Then $r(A \cup \{e\}) \le r(\operatorname{cl}(A) \cup \{e\}) = r(\operatorname{cl}(A)) = r(A)$, so $e \in \operatorname{cl}(A)$. With the first law, $\operatorname{cl}(\operatorname{cl}(A)) = \operatorname{cl}(A)$.
- (CL4). We have $r(A \cup \{e\}) = r(A) + 1$ and $r(A \cup \{e, f\}) = r(A \cup \{f\})$. By @eq:mtd-unit, $r(A \cup \{f\}) \le r(A) + 1$. So $r(A) + 1 = r(A \cup \{e\}) \le r(A \cup \{e, f\}) = r(A \cup \{f\}) \le r(A) + 1$. All these numbers are equal, so $r(A \cup \{e, f\}) = r(A \cup \{e\})$, and $f \in \operatorname{cl}(A \cup \{e\})$.

Part 2. The plan: two lemmas give (I3), and a third comparison gives the closure.

(I1) holds with no condition to check. (I2): let $I \in \mathcal{I}$, $J \subseteq I$ and $e \in J$. Then $\operatorname{cl}(J \setminus \{e\}) \subseteq \operatorname{cl}(I \setminus \{e\})$, which does not contain $e$.

*Lemma 1. If $I \in \mathcal{I}$ and $x \notin \operatorname{cl}(I)$, then $I \cup \{x\} \in \mathcal{I}$.* The element $x$ is not in $\operatorname{cl}(I) = \operatorname{cl}((I \cup \{x\}) \setminus \{x\})$. Let $e \in I$, and suppose $e \in \operatorname{cl}((I \setminus \{e\}) \cup \{x\})$. Since $e \notin \operatorname{cl}(I \setminus \{e\})$, (CL4) gives $x \in \operatorname{cl}(I)$, which is false.

*Lemma 2. If $I, J \in \mathcal{I}$ and $J \subseteq \operatorname{cl}(I)$, then $\lvert J \rvert \le \lvert I \rvert$.* We use induction on $\lvert I \setminus J \rvert$. If $I \subseteq J$ and $y \in J \setminus I$, then $y \in \operatorname{cl}(I) \subseteq \operatorname{cl}(J \setminus \{y\})$, against $J \in \mathcal{I}$. So $I \subseteq J$ forces $J = I$. Now let $x \in I \setminus J$. If $J \subseteq \operatorname{cl}(I \setminus \{x\})$, then induction for the pair $I \setminus \{x\}$, $J$ gives $\lvert J \rvert \le \lvert I \rvert - 1$. If not, take $y \in J$ with $y \notin \operatorname{cl}(I \setminus \{x\})$; then $y \notin I$. Put $I' = (I \setminus \{x\}) \cup \{y\}$, which is in $\mathcal{I}$ by Lemma 1. Since $y \in \operatorname{cl}(I) = \operatorname{cl}((I \setminus \{x\}) \cup \{x\})$, (CL4) gives $x \in \operatorname{cl}(I')$. So $I \subseteq \operatorname{cl}(I')$ and $J \subseteq \operatorname{cl}(I) \subseteq \operatorname{cl}(\operatorname{cl}(I')) = \operatorname{cl}(I')$. Since $\lvert I' \setminus J \rvert = \lvert I \setminus J \rvert - 1$, induction gives $\lvert J \rvert \le \lvert I' \rvert = \lvert I \rvert$.

(I3): let $I, J \in \mathcal{I}$ with $\lvert I \rvert < \lvert J \rvert$. If $I \cup \{e\} \notin \mathcal{I}$ for each $e \in J \setminus I$, then by Lemma 1 each such $e$ lies in $\operatorname{cl}(I)$, so $J \subseteq \operatorname{cl}(I)$, and Lemma 2 gives $\lvert J \rvert \le \lvert I \rvert$, which is false.

The closure. Let $\operatorname{cl}_M$ be the closure of the matroid $M = (E, \mathcal{I})$, let $A \subseteq E$, and let $I$ be a base of $A$ in $M$. Each $a \in A \setminus I$ has $I \cup \{a\} \notin \mathcal{I}$, so $a \in \operatorname{cl}(I)$ by Lemma 1. So $I \subseteq A \subseteq \operatorname{cl}(I)$, and $\operatorname{cl}(A) = \operatorname{cl}(I)$. A base of $A \cup \{e\}$ that contains $I$ is $I$ or $I \cup \{e\}$, so $e \in \operatorname{cl}_M(A)$ exactly when $e \in I$ or $I \cup \{e\} \notin \mathcal{I}$. The same holds for $\operatorname{cl}(I)$: if $e \notin I$ and $e \notin \operatorname{cl}(I)$, then $I \cup \{e\} \in \mathcal{I}$ by Lemma 1; if $e \notin I$ and $e \in \operatorname{cl}(I)$, then $e \in \operatorname{cl}((I \cup \{e\}) \setminus \{e\})$ and $I \cup \{e\} \notin \mathcal{I}$. So $\operatorname{cl}_M(A) = \operatorname{cl}(I) = \operatorname{cl}(A)$.

Last, a matroid is fixed by its closure, since $I$ is independent exactly when $e \notin \operatorname{cl}(I \setminus \{e\})$ for each $e \in I$. If $I$ is independent, then $r(I \setminus \{e\}) = \lvert I \rvert - 1 < r(I)$. If $I$ is dependent, it contains a circuit $C$; for $e \in C$ we get $e \in \operatorname{cl}(C \setminus \{e\}) \subseteq \operatorname{cl}(I \setminus \{e\})$ by the circuit description of the closure.
:::

::: example ex:mtd-convex (A closure operator without exchange)
Let $E$ be a finite set of points in the plane, and let $\operatorname{cl}(A)$ be the set of the points of $E$ in the convex hull of $A$. This is a closure operator. Take three points $p$, $m$, $q$ on a line, with $m$ between $p$ and $q$, and $A = \{p\}$. Then $m \notin \operatorname{cl}(\{p\})$ and $m \in \operatorname{cl}(\{p, q\})$, but $q \notin \operatorname{cl}(\{p, m\})$. So (CL4) fails, and this closure is not the closure of a matroid.
:::

## Flats and hyperplanes

::: definition def:mtd-flat (Flat and hyperplane) {lean="none: Mathlib has the structure `Matroid.IsFlat`; planned for Math3/D13/Ch08Matroid.lean, which is not written yet"}
Let $M$ be a matroid on $E$. A **flat** of $M$ is a set $F \subseteq E$ with $\operatorname{cl}(F) = F$. A **hyperplane of a matroid** $M$ is a flat of $M$ with rank $r(M) - 1$.
:::

So a flat is a set to which no element can be added without raising the rank. In a vector matroid of vectors in $V$, the flats are the sets $\{ e : \varphi(e) \in U \}$ for the subspaces $U$ of $V$. In the matroid of @sec:mtd-opening, the set $\{a, b, c\}$ is a hyperplane: it has rank 2, and adding $d$ or $e$ raises the rank to 3.

::: proposition prop:mtd-flats (Flats) {lean="none: Mathlib has `Matroid.IsFlat` and `Matroid.closure`; the statement on chains of flats is planned for Math3/D13/Ch08Matroid.lean, which is not written yet"}
Let $M$ be a matroid on $E$ with closure $\operatorname{cl}$ and rank function $r$.

1. The flats of $M$ form a closure system on $E$, and $\operatorname{cl}(A)$ is the intersection of all flats that contain $A$.
2. If $F \subsetneq G$ are flats, then $r(F) < r(G)$. The only flat of rank $r(M)$ is $E$.
3. If $F$ is a flat and $e \notin F$, then $\operatorname{cl}(F \cup \{e\})$ is a flat of rank $r(F) + 1$. If $F \subsetneq G$ are flats and no flat lies strictly between them, then $G = \operatorname{cl}(F \cup \{e\})$ for each $e \in G \setminus F$, and $r(G) = r(F) + 1$.
4. Let $F$ be a flat. Each chain of flats $\operatorname{cl}(\emptyset) = F_0 \subsetneq F_1 \subsetneq \dots \subsetneq F_k = F$ that cannot be refined by a further flat has $k = r(F)$, and $r(F_i) = i$ for each $i$. The hyperplanes are exactly the maximal flats different from $E$.
:::

::: proof
Part 1. By @thm:mtd-closure the map $\operatorname{cl}$ is a closure operator. By @prop:dml-closure-operator its fixed sets, which are the flats, form a closure system, and $\operatorname{cl}(A)$ is the intersection of the flats that contain $A$. (Directly: if $F$ and $G$ are flats, then $\operatorname{cl}(F \cap G) \subseteq \operatorname{cl}(F) \cap \operatorname{cl}(G) = F \cap G$.)

Part 2. Take $e \in G \setminus F$. Since $F$ is a flat, $e \notin \operatorname{cl}(F)$, so $r(F) < r(F \cup \{e\}) \le r(G)$. If $r(G) = r(M) = r(E)$, then each $e \in E$ has $r(G) \le r(G \cup \{e\}) \le r(E) = r(G)$, so $e \in \operatorname{cl}(G) = G$, and $G = E$.

Part 3. The set $\operatorname{cl}(F \cup \{e\})$ is a flat, and its rank is $r(F \cup \{e\}) = r(F) + 1$, since $r(\operatorname{cl}(A)) = r(A)$ and $e \notin \operatorname{cl}(F)$. Now let $G$ cover $F$ among the flats, and let $e \in G \setminus F$. The flat $\operatorname{cl}(F \cup \{e\})$ contains $F \cup \{e\}$ and lies in $\operatorname{cl}(G) = G$. It is not $F$, so it is $G$, and $r(G) = r(F) + 1$.

Part 4. A chain that cannot be refined goes from each flat to a flat that covers it. By part 3 the rank grows by exactly 1 at each step, and $r(F_0) = r(\operatorname{cl}(\emptyset)) = r(\emptyset) = 0$. So $r(F_i) = i$ and $k = r(F)$. A flat $H \neq E$ is maximal among such flats exactly when $E$ covers $H$. By part 3 and part 2 this happens exactly when $r(H) = r(E) - 1$.
:::

So the rank of a flat is a length, in the sense of chains in a poset. Chapter 9 turns this into a theorem about the lattice of flats.

::: example ex:mtd-k4-flats (The flats of $K_4$)
In $M(K_4)$, with the names of @ex:mtd-k4-circuits, the flats are these.

- Rank 0: $\emptyset$, since $K_4$ has no loops.
- Rank 1: the six single edges, since $K_4$ has no parallel edges.
- Rank 2: the four triangles, and the three pairs of opposite edges $\{12, 34\}$, $\{13, 24\}$, $\{14, 23\}$. A triangle has rank 2, and each other edge has an end outside the triangle, so it raises the rank to 3. An opposite pair has rank 2, and each other edge joins the two edges into a path with three edges, of rank 3. A set of two edges with a common end is not a flat: its closure is the triangle.
- Rank 3: the whole set $E$.

So $M(K_4)$ has $1 + 6 + 7 + 1 = 15$ flats, and its seven hyperplanes are the seven flats of rank 2. @fig:mtd-flats draws them by rank, with a line from a flat to each flat that covers it. Each edge lies in two triangles and one opposite pair, so each flat of rank 1 is covered by three flats of rank 2.
:::

::: figure fig:mtd-flats {fig=d13-mtd-flats width=0.95}
The 15 flats of the cycle matroid of $K_4$, by rank from 0 (bottom) to 3 (top). Each small picture shows $K_4$ with the edges of the flat drawn thick. The rank 2 row holds the four triangles and the three pairs of opposite edges; these are the hyperplanes. A line joins two flats when the upper one covers the lower one.
:::

::: pitfall pit:mtd-flat-union (The union of two flats)
The intersection of two flats is a flat, but their union need not be one. In $M(K_4)$ the flats $\{12\}$ and $\{34\}$ have the flat union $\{12, 34\}$, but $\{12\}$ and $\{23\}$ have the union $\{12, 23\}$, whose closure is the triangle $\{12, 13, 23\}$. The smallest flat that contains $F$ and $G$ is $\operatorname{cl}(F \cup G)$, as in @pit:dml-join-union. Also the rank of a flat is not its number of elements: the triangle and the pair $\{12, 34\}$ both have rank 2.
:::

::: check chk:mtd-closure

1. In the matroid of @sec:mtd-opening, find $\operatorname{cl}(\{a, b\})$, $\operatorname{cl}(\{a, d\})$ and $\operatorname{cl}(\{c, d\})$, and list the hyperplanes.
2. Show that $\operatorname{cl}(\emptyset)$ is the set of loops, and that it lies in every flat.
3. On $E = \{1, 2, 3\}$ let $\operatorname{cl}(A) = A$ for $\lvert A \rvert \le 1$ and $\operatorname{cl}(A) = E$ otherwise. Check (CL4), and find the matroid.
:::
