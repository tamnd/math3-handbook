---
title: Modular flats
---

The polynomials $\chi(F_7, t) = (t - 1)(t - 2)(t - 4)$ and $\chi(\Pi_4, t) = (t - 1)(t - 2)(t - 3)$ have only integer roots. For many matroids this is false. This section finds the reason: a flat that behaves as a subspace does. Such a flat splits off a factor of $\chi$, and a chain of such flats splits $\chi$ into linear factors.

## Modular elements

By @thm:dml-semimodular, a geometric lattice $L$ with the rank function $\rho$ has $\rho(x) + \rho(y) \ge \rho(x \vee y) + \rho(x \wedge y)$ for all $x, y$. By @cor:dml-both-sides, equality for all pairs holds exactly when $L$ is modular. The next definition asks for equality for one $x$ and all $y$.

::: definition def:glt-modular-flat (Modular element, modular flat) {lean="none: Mathlib has `IsModularLattice` for a whole lattice but no modular elements; planned for Math3/D13/Ch09Flats.lean, which is not written yet"}
Let $L$ be a geometric lattice with the rank function $\rho$. An element $x \in L$ is *modular* if
$$ \rho(x) + \rho(y) = \rho(x \vee y) + \rho(x \wedge y) \qquad \text{for every } y \in L . $$ {#eq:glt-modular}
A **modular flat** of a matroid $M$ is a flat that is a modular element of $L(M)$. In terms of the rank function of $M$, a flat $X$ is modular when $r(X) + r(Y) = r(X \cup Y) + r(X \cap Y)$ for every flat $Y$.
:::

The last sentence uses $X \wedge Y = X \cap Y$ and $r(\operatorname{cl}(X \cup Y)) = r(X \cup Y)$.

Some cases are immediate. The elements $\hat{0}$ and $\hat{1}$ are modular in every geometric lattice, since $\hat{0} \vee y = y$ and $\hat{1} \wedge y = y$. If $x \le y$, then @eq:glt-modular holds for this $y$, since $x \vee y = y$ and $x \wedge y = x$. If $L$ is modular, then every element is modular. This holds for $B_n$, which is distributive, and for $L_n(p)$, by @prop:dml-subspaces.

In a lattice of rank 3, a line $x$ is modular exactly when it meets every other line in a point. For a point $y \not\le x$ we get $x \vee y = \hat{1}$, and both sides of @eq:glt-modular are $3$. For a line $y \neq x$ we get $x \vee y = \hat{1}$ too, and @eq:glt-modular says $\rho(x \wedge y) = 1$.

::: example ex:glt-k4-modular (Two lines of $M(K_4)$)
In $M(K_4)$ the triangle $x = \{12, 13, 23\}$ is a modular flat. Each other triangle shares one edge with $x$. Each of the lines $\{12, 34\}$, $\{13, 24\}$ and $\{14, 23\}$ contains one edge of $x$, namely $12$, $13$ and $23$. On the other hand, the line $x' = \{12, 34\}$ is not modular, see @fig:glt-modular. For $y = \{13, 24\}$ we have $x' \cap y = \emptyset$ and $\operatorname{cl}(x' \cup y) = E$, so
$$ r(x') + r(y) = 4 \neq 3 = r(E) + r(\emptyset) . $$
In $\Pi_4$ the triangle is the partition $123 | 4$, and $x'$ is $12 | 34$.
:::

::: figure fig:glt-modular {fig=d13-glt-modular width=0.95}
The matroid $M(K_4)$ as six points; the lines of three points are the four triangles. Left: the line $\{12, 13, 23\}$, thick, meets each other line in a point, so it is modular. Right: the line through $12$ and $34$, thick, and the line through $13$ and $24$, dashed, have no common point. So $\{12, 34\}$ is not modular.
:::

An element that is modular below a modular element is modular in the whole lattice.

::: lemma lem:glt-transitive (Modular in a modular interval) {lean="none: planned for Math3/D13/Ch09Flats.lean, which is not written yet"}
Let $L$ be a geometric lattice, let $x$ be modular in $L$, and let $y \le x$ be modular in the interval $[\hat{0}, x]$. Then $y$ is modular in $L$.
:::

::: proof
Let $z \in L$. By @thm:dml-semimodular it suffices to show $\rho(y \vee z) \ge \rho(y) + \rho(z) - \rho(y \wedge z)$. Apply @eq:glt-modular for $x$ to $y \vee z$ and to $z$. Since $y \le x$, we have $x \vee (y \vee z) = x \vee z$, and so
$$ \rho(y \vee z) = \rho(x \wedge (y \vee z)) + \rho(x \vee z) - \rho(x) = \rho(x \wedge (y \vee z)) + \rho(z) - \rho(x \wedge z) . $$
Put $u = x \wedge z$. Both $y$ and $u$ lie below $x$ and below $y \vee z$, so $y \vee u \le x \wedge (y \vee z)$. Also $y \wedge u = y \wedge z$, since $y \le x$. Since $y$ is modular in $[\hat{0}, x]$ and $u$ lies there, $\rho(y \vee u) = \rho(y) + \rho(u) - \rho(y \wedge z)$. Hence
$$ \rho(y \vee z) \ge \rho(y \vee u) + \rho(z) - \rho(u) = \rho(y) + \rho(z) - \rho(y \wedge z) . $$
:::

In the other direction, if $y \le x$ is modular in $L$, then it is modular in $[\hat{0}, x]$, because @eq:glt-modular for $L$ contains the equations for the elements of the interval.

## The factor theorem

::: theorem thm:glt-modular-factor (Modular factorization) {lean="none: planned for Math3/D13/Ch09Flats.lean, which is not written yet"}
Let $L$ be a geometric lattice of rank $r$, and let $x \in L$ be modular. Then
$$ \chi(L, t) = \chi([\hat{0}, x], t) \cdot \sum_{y \in L, \ y \wedge x = \hat{0}} \mu(y) \, t^{r - \rho(x) - \rho(y)} . $$ {#eq:glt-modular-factor}
:::

Stanley's notes credit the theorem to his paper of 1971, and the first step of the proof to a lemma of C. Greene [@stanley2007, Theorem 4.13 and Lemma 4.5]. The proof below follows the notes, with sums in place of the Möbius algebra.

::: proof
Plan: write each $\mu(u)$ as a sum over pairs $(v, y)$ with $v \le x$, $y \wedge x = \hat{0}$ and $v \vee y = u$. Then show that the ranks add along these pairs.

Step 1, a lemma that holds in each finite lattice. For $u \in L$ put
$$ g(u) = \sum_{v \le x, \ y \wedge x = \hat{0}, \ v \vee y = u} \mu(v) \, \mu(y) . $$
Let $w \in L$. A pair has $v \vee y \le w$ exactly when $v \le w$ and $y \le w$. So
$$ \sum_{u \le w} g(u) = \Bigl( \sum_{v \le x \wedge w} \mu(v) \Bigr) \Bigl( \sum_{y \le w, \ y \wedge x = \hat{0}} \mu(y) \Bigr) . $$
By @eq:mob-recursion the first factor is $1$ if $x \wedge w = \hat{0}$ and $0$ otherwise. If $x \wedge w = \hat{0}$, then each $y \le w$ has $y \wedge x = \hat{0}$, and the second factor is $\sum_{y \le w} \mu(y)$, which is $1$ for $w = \hat{0}$ and $0$ otherwise. So $\sum_{u \le w} g(u)$ is $1$ for $w = \hat{0}$ and $0$ for $w \neq \hat{0}$. These are the equations that determine $\mu(\hat{0}, \cdot)$, so $g(u) = \mu(u)$ for each $u$.

Step 2: if $v \le x$ and $y \wedge x = \hat{0}$, then $\rho(v \vee y) = \rho(v) + \rho(y)$. Since $v \wedge y \le x \wedge y = \hat{0}$, @eq:dml-rank-inequality gives $\rho(v \vee y) \le \rho(v) + \rho(y)$. For the other inequality, note $x \vee (v \vee y) = x \vee y$, and $x \wedge (v \vee y) \ge v$. By @eq:dml-rank-inequality for $x$ and $v \vee y$,
$$ \rho(x \vee y) \le \rho(x) + \rho(v \vee y) - \rho(x \wedge (v \vee y)) \le \rho(x) + \rho(v \vee y) - \rho(v) . $$
Since $x$ is modular, $\rho(x \vee y) = \rho(x) + \rho(y)$. So $\rho(y) \le \rho(v \vee y) - \rho(v)$.

Step 3. By Steps 1 and 2,
$$ \chi(L, t) = \sum_{u} g(u) \, t^{r - \rho(u)} = \sum_{v \le x} \ \sum_{y \wedge x = \hat{0}} \mu(v) \, \mu(y) \, t^{r - \rho(v) - \rho(y)} . $$
The double sum is the product of $\sum_{v \le x} \mu(v) \, t^{\rho(x) - \rho(v)}$ and the sum in @eq:glt-modular-factor. By @prop:glt-intervals, $[\hat{0}, x]$ is a geometric lattice of rank $\rho(x)$. Its Möbius function $\mu(\hat{0}, v)$ is the one of $L$, since @eq:mob-recursion uses only the elements below $v$. So the first factor is $\chi([\hat{0}, x], t)$.
:::

The exponents in @eq:glt-modular-factor are not negative, since $\rho(x) + \rho(y) = \rho(x \vee y) \le r$. So the second factor is a polynomial, and $\chi([\hat{0}, x], t)$ divides $\chi(L, t)$.

The most useful case is a modular coatom $x$. Then an element $y$ with $\rho(y) \ge 2$ has $\rho(x \wedge y) = \rho(x) + \rho(y) - \rho(x \vee y) \ge (r - 1) + 2 - r = 1$. So the elements with $y \wedge x = \hat{0}$ are $\hat{0}$ and the atoms not below $x$, and
$$ \chi(L, t) = (t - e) \, \chi([\hat{0}, x], t) , \qquad e = \lvert \{ a \text{ atom} : a \not\le x \} \rvert . $$ {#eq:glt-coatom}
For the modular triangle $x$ of @ex:glt-k4-modular, the three edges $14, 24, 34$ are not in $x$, and $[\emptyset, x]$ is the lattice of a triangle, with $\chi = (t - 1)(t - 2)$. So $\chi(M(K_4), t) = (t - 3)(t - 1)(t - 2)$ again.

## Supersolvable lattices

::: definition def:glt-supersolvable (Supersolvable lattice) {lean="none: planned for Math3/D13/Ch09Flats.lean, which is not written yet"}
A geometric lattice $L$ of rank $r$ is a **supersolvable lattice** if it has a maximal chain $\hat{0} = x_0 \lessdot x_1 \lessdot \dots \lessdot x_r = \hat{1}$ in which each $x_i$ is modular in $L$. Such a chain is a *modular chain*.
:::

The definition and the next corollary are in Stanley's notes [@stanley2007, Definition 4.13 and Corollary 4.9]. The name comes from group theory.

::: corollary cor:glt-supersolvable (Integer roots) {lean="none: planned for Math3/D13/Ch09Flats.lean, which is not written yet"}
Let $L$ be supersolvable with the modular chain $x_0 \lessdot \dots \lessdot x_r$. For $1 \le i \le r$ let $e_i$ be the number of atoms below $x_i$ and not below $x_{i-1}$. Then
$$ \chi(L, t) = (t - e_1)(t - e_2) \cdots (t - e_r) , $$ {#eq:glt-supersolvable}
each $e_i$ is a positive integer, and $e_1 + \dots + e_r = W_1$.
:::

::: proof
Use induction on $r$. For $r = 0$ both sides are $1$. Let $r \ge 1$. By @prop:glt-intervals, $[\hat{0}, x_{r-1}]$ is a geometric lattice of rank $r - 1$. Each $x_i$ with $i \le r - 1$ is modular in it, by the remark after @lem:glt-transitive. So the induction gives $\chi([\hat{0}, x_{r-1}], t) = (t - e_1) \cdots (t - e_{r-1})$. The atoms of the interval are the atoms of $L$ below $x_{r-1}$. Now @eq:glt-coatom for the modular coatom $x_{r-1}$ gives the factor $t - e_r$. Since $x_{i-1} < x_i$ and $L$ is atomistic, some atom lies below $x_i$ and not below $x_{i-1}$, so $e_i \ge 1$. Each atom $a$ is counted once, for the least $i$ with $a \le x_i$, so the sum is $W_1$.
:::

Three examples.

- $B_n$ is modular, so each maximal chain is modular, and each step adds one atom. So $\chi(B_n, t) = (t - 1)^n$.
- $L_n(p)$ is modular too. A subspace of dimension $i$ has $(p^i - 1)/(p - 1)$ subspaces of dimension 1, since each of these has $p - 1$ nonzero vectors. So $e_i = p^{i-1}$, and $\chi(L_n(p), t) = (t - 1)(t - p) \cdots (t - p^{n-1})$. The constant term $(-1)^n p^{n(n-1)/2}$ is the value of $\mu(\hat{0}, \hat{1})$ in @thm:mob-subspace.
- $L(F_7)$ is modular by @ex:glt-fano. A chain point, line, $E$ has $e = (1, 2, 4)$, which gives @eq:glt-fano-char.

## Chordal graphs

Recall from D3 that a vertex is [[simplicial-vertex|simplicial]] when its neighbours form a clique. A [[perfect-elimination-order|perfect elimination order]] is an order $v_1, \dots, v_n$ of the vertices in which each $v_i$ is simplicial in the graph induced on $v_i, \dots, v_n$ (@def:vcol-chordal). By @thm:vcol-chordal-peo, a graph has such an order exactly when it is [[chordal-graph|chordal]].

::: proposition prop:glt-chordal (Chordal graphs are supersolvable) {lean="none: Mathlib has no chordal graphs; planned for Math3/D13/Ch09Flats.lean, which is not written yet"}
Let $G$ be a simple graph with a perfect elimination order $v_1, \dots, v_n$, and let $d_i$ be the number of neighbours of $v_i$ among $v_{i+1}, \dots, v_n$. Then $L(M(G))$ is supersolvable, and
$$ P(G, t) = (t - d_1)(t - d_2) \cdots (t - d_n) . $$ {#eq:glt-chordal}
:::

::: proof
Plan: the edges away from the simplicial vertex $v_1$ form a modular coatom, and the rest is induction on $n$. For $n = 1$ the lattice has one element and $P(G, t) = t$.

Let $n \ge 2$, write $v = v_1$ and $d = d_1$, and let $X$ be the set of edges of $G$ not at $v$. The order $v_2, \dots, v_n$ is a perfect elimination order of $G - v$, with the same numbers $d_2, \dots, d_n$. If $d = 0$, then $v$ is isolated, $M(G)$ and $M(G - v)$ have the same flats, and $P(G, t) = t \, P(G - v, t)$. So let $d \ge 1$.

Step 1: $X$ is a coatom. Each edge $vw$ joins the isolated vertex $v$ of $(V, X)$ to another component, so it raises the rank, and $X$ is a flat. Let $K$ be the component of $G$ that contains $v$. Each vertex of $K - v$ has a path to $v$, and the last vertex before $v$ on it is a neighbour of $v$. The neighbours of $v$ are pairwise adjacent, so $K - v$ is connected. Hence $(V, X)$ has one component more than $G$, and $r(X) = r(E) - 1$ by @eq:mtd-graph-rank.

Step 2: $X$ is modular. For a flat $Y \subseteq X$, @eq:glt-modular holds, as noted above. Let $Y$ be a flat with $Y \not\subseteq X$. Then $\operatorname{cl}(X \cup Y) = E$, so we must show $r(Y) = r(X \cap Y) + 1$. Let $vw_1, \dots, vw_k$ be the edges of $Y$ at $v$, with $k \ge 1$. For $i \neq j$ the edge $w_i w_j$ exists and closes a triangle with $vw_i$ and $vw_j$, so it lies in $\operatorname{cl}(Y) = Y$, and so in $X \cap Y$. Thus in $(V, X \cap Y)$ the vertices $w_1, \dots, w_k$ lie in one component, and $v$ is isolated. The edges $vw_i$ join $v$ to this one component, so the number of components drops by exactly $1$.

Step 3. The graph $G$ is simple, so each edge is an atom of $L(M(G))$, and exactly $d$ atoms are not below $X$. By @eq:glt-coatom, $\chi(M(G), t) = (t - d) \, \chi([\emptyset, X], t)$. A set $A \subseteq X$ has the same rank in $M(G)$ and in $M(G - v)$, and $\operatorname{cl}(A) \subseteq X$ since $X$ is a flat. So the flats of $M(G)$ inside $X$ are the flats of $M(G - v)$, and $[\emptyset, X] \cong L(M(G - v))$. By Step 1, $G - v$ has as many components as $G$, and @eq:glt-chromatic gives $P(G, t) = (t - d) \, P(G - v, t)$. By induction, $L(M(G - v))$ has a modular chain. Its elements are modular in $L(M(G))$ by @lem:glt-transitive. With $E$ on top it is a modular chain of $L(M(G))$.
:::

Every vertex of $K_n$ is simplicial, so the order $n, n - 1, \dots, 1$ is a perfect elimination order with $d_i = n - i$. This gives $P(K_n, t) = t(t - 1) \cdots (t - n + 1)$ and @eq:glt-partition-char again. For $n = 4$ the modular chain of the proof is $\emptyset \subset \{12\} \subset \{12, 13, 23\} \subset E$. In $\Pi_4$ it is
$$ \hat{0} \lessdot 12 | 3 | 4 \lessdot 123 | 4 \lessdot 1234 , $$
with the numbers of new atoms $e = (1, 2, 3)$ and the factors $t - 1$, $t - 2$, $t - 3$.

D3 colors a chordal graph greedily in the same order (@thm:vcol-chordal-perfect), and the same idea counts the colorings. Color $v_n, v_{n-1}, \dots, v_1$ in turn. The colored neighbours of $v_i$ form a clique, so they use $d_i$ different colors, and $t - d_i$ colors remain for $v_i$. This is a second proof of @eq:glt-chordal. The converse of the first claim of @prop:glt-chordal holds too: if $L(M(G))$ is supersolvable, then $G$ is chordal [@stanley2007, Corollary 4.10 and the note after it]. We do not prove it here.

::: check chk:glt-modular-flats

1. Write out $\chi(L_3(3), t)$ by @cor:glt-supersolvable. Check that $e_1 + e_2 + e_3$ is the number of subspaces of dimension 1 of $\mathbb{F}_3^3$.
2. In $L(M(K_4))$, is the line $\{13, 24\}$ a modular flat?
3. Find a perfect elimination order of the path with the edges $12$ and $23$, and the polynomial @eq:glt-chordal.
:::
