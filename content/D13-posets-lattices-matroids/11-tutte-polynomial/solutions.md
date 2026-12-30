---
title: Solutions
---

## Check yourself

::: answer chk:ttp-opening

1. $G \setminus c$ is the 4-cycle $1, 2, 4, 3$, with $4$ trees. In $G / c$ the vertices $2$ and $3$ merge, and $a, b$ and $d, e$ become two pairs of parallel edges, with $2 \cdot 2 = 4$ trees.
2. In $H \setminus b$ the vertex $1$ has no edge, so $H \setminus b$ has no spanning tree. $H / b$ is the digon $d, e$, with $2$ trees. So $\tau(H) = 0 + 2$.
3. $P(G, 3) = 3 \cdot 2 \cdot 1 \cdot 1 = 6$. The vertex $3$ gets the color $3$, and then the vertex $4$ gets the color $1$: one coloring.
:::

::: answer chk:ttp-rank-polynomial

1. $T(U_{2,2}) = x^2$ and $T(U_{0,2}) = y^2$. Left are $U_{1,2}$, with $x + y$, and a coloop with a loop, with $xy$.
2. $U_{2,4}^{*} = U_{2,4}$ by @thm:mdm-dual, so $T(x, y) = T(y, x)$.
3. $T(2, 2) = 8 = 2^3$, so $\lvert E \rvert = 3$. Only the sets of rank $0$, the sets of loops, give $x^{r(E)}$. With $\ell$ loops the coefficient is $\sum_{A} (y - 1)^{\lvert A \rvert} = y^{\ell} \neq 0$, so the degree in $x$ is $r(E) = 2$.
:::

::: answer chk:ttp-recursion

1. An element of $U_{1,3}$ is neither, so $T = T(U_{1,2}) + T(U_{0,2})$. In $U_{1,2}$ an element is neither, so $T(U_{1,2}) = x + y$; in $U_{0,2}$ both are loops. So $T(U_{1,3}) = x + y + y^2$.
2. Part 2 of @thm:ttp-recursion gives $T(M) = x \, T(M / e)$.
3. Deleting it leaves a digon with a pendant edge, $x(x + y)$. Contracting it gives three parallel edges, $x + y + y^2$. The sum is $x^2 + x + y + xy + y^2$.
:::

::: answer chk:ttp-values

1. $T(U_{2,4}) = x^2 + 2x + 2y + y^2$ gives $6$ bases, $11$ independent sets ($1 + 4 + 6$) and $11$ spanning sets ($6 + 4 + 1$).
2. $(1 - t)^2 + (1 - t) = (t - 1)(t - 2)$.
3. $T(C_n; 2, 0) = 2^{n-1} + \dots + 2 = 2^n - 2$. The two orientations around the cycle are not acyclic.
:::

::: answer chk:ttp-universal

1. $a = b = x_0 = y_0 = 1$. The triangle has $3 = 1 + 2$ bases: the path left by a deletion has $1$, and the digon left by a contraction has $2$.
2. $\operatorname{Rel}(C_n; p) = q \, p^{n-1} (n - 1 + 1/q) = p^n + n p^{n-1} q$: all edges work, or exactly one fails.
3. The sets with $\lvert E \setminus A \rvert = r(E) - r(A)$: each element outside $A$ raises the rank, so $E \setminus A$ is independent in $M / A$.
:::

::: answer chk:ttp-activities

1. Each fundamental circuit is the whole triangle, and $C^{*}(u, B)$ is $u$ with the element outside $B$. With $c$ least: $ab$ has $\operatorname{Ex} = \{c\}$, term $y$; $ac$ has $\operatorname{In} = \{c\}$, term $x$; $bc$ has $\operatorname{In} = \{b, c\}$, term $x^2$.
2. If $e \in B$, then $e$ is least in $C^{*}(e, B)$; if not, $e$ is least in $C(e, B)$. So each term has $i + j \ge 1$, and the constant term is $0$.
3. The cycles of $13$, $14$, $23$ have the least edges $12$, $12$, $23$. The cuts of $12$, $24$, $34$ are $\{12, 13, 14\}$, $\{13, 14, 23, 24\}$, $\{13, 23, 34\}$. So $\operatorname{In} = \{12\}$, $\operatorname{Ex} = \{23\}$.
:::

::: answer chk:ttp-flows

1. $F(C_n, k) = -(1 - k) = k - 1$. Around a cycle with all edges one way, the conditions force all values equal, to any of the $k - 1$ values that are not $0$.
2. At $3$: in $1 + 2$, out $3$. At $4$: in $2 + 3 + 3 = 8 \equiv 0$, out nothing.
3. The two faces get different colors: $k(k - 1)$. And $F(C_2, k) = k - 1$.
:::

::: answer chk:ttp-codes

1. $M(C) = U_{n,n}$, $T = x^n$, and the theorem gives $(1 + (p - 1) z)^n$: choose the $k$ nonzero places and their values.
2. $M(C) = U_{1,3}$, $T = x + y + y^2$, and $(1 - z) z^2 \bigl( \frac{1 + z}{1 - z} + \frac{1}{z} + \frac{1}{z^2} \bigr) = 1 + z^3$.
3. $\frac12 \bigl( (1 + z)^3 + (1 - z)^3 \bigr) = 1 + 3z^2$: the words $000, 110, 101, 011$.
:::

## Exercises

::: solution exr:ttp-tree-cycle
Each edge of a forest is a bridge, so part 2 of @thm:ttp-recursion, used $m$ times, gives $x^m$. In $C_n$ an edge is neither, so $T(C_n) = T(P) + T(C_{n-1})$ with a path $P$ of $n - 1$ edges, and $T(C_1) = y$ for a loop. Induction gives the formula.
:::

::: solution exr:ttp-u24-activities
The circuits are the 3-sets, so $C(f, B) = B \cup \{f\}$; the cocircuits are the 3-sets too, and $C^{*}(u, B)$ omits the other element of $B$. The bases $12$, $13$, $14$, $23$, $24$, $34$ get $x^2, x, x, y, y, y^2$, with $\operatorname{In}(12) = \{1, 2\}$ and $\operatorname{Ex}(34) = \{1, 2\}$. The sum $x^2 + 2x + 2y + y^2$ agrees with the table.
:::

::: solution exr:ttp-double-side
The rank is $2$. By (corank, nullity): $\emptyset$ gives $(2, 0)$; four singletons $(1, 0)$; the parallel pair $(1, 1)$; five other pairs $(0, 0)$; four triples $(0, 1)$; and $E$ gives $(0, 2)$. The sum is $x^2 + x + y + xy + y^2$. So $T(G; 2, 0) = 6$. Directly, the parallel edges point alike, and the triangle has $8 - 2 = 6$ acyclic orientations.
:::

::: solution exr:ttp-k23
Let the parts be $\{u, v\}$ and $\{1, 2, 3\}$. Deleting $u1$ leaves a 4-cycle with a pendant edge, $x(x^3 + x^2 + x + y)$. Contracting it gives $K_4$ without an edge, as in @eq:ttp-diamond. The sum is $x^4 + 2x^3 + 3x^2 + x + 3xy + y + y^2$, and its value at $(1, 1)$ is $12$. Directly: a spanning tree joins $u$ to $v$ through exactly one middle vertex ($3$ ways), and each other middle vertex picks $u$ or $v$ ($4$ ways).
:::

::: solution exr:ttp-triangle-dual
The triangle has two faces, and each edge separates them. So the dual has two vertices and three parallel edges, with $T = x + y + y^2$, which is $x^2 + x + y$ with $x$ and $y$ changed.
:::

::: solution exr:ttp-uniform
Here $r(A) = \min(\lvert A \rvert, r)$. The $\binom{n}{k}$ sets of size $k \le r$ have the term $(x - 1)^{r - k}$, and those of size $k \ge r$ have $(y - 1)^{k - r}$.
:::

::: solution exr:ttp-x-equals-y
If $E \ne \emptyset$, the constant term is $0$ by induction: each case of @thm:ttp-recursion multiplies by $x$ or $y$, or adds two such polynomials ($T = 1$ only for $E = \emptyset$). For $\lvert E \rvert = 2$, the four matroids have $x^2$, $y^2$, $xy$ and $x + y$. Let $\lvert E \rvert \ge 3$. If $e$ is a loop, $T = y \, T(M \setminus e)$ has no $x$ term, and its $y$ term is the constant term of $T(M \setminus e)$, which is $0$. A coloop is the same with $x$ and $y$ changed. Otherwise $T(M) = T(M \setminus e) + T(M / e)$, and induction applies to both.
:::

::: solution exr:ttp-strong
$T(K_4; 0, 2) = 4 + 12 + 8 = 24$. An orientation is not strong exactly when some set $S$ with $\emptyset \ne S \ne V$ has no arc out of $S$. If $\lvert S \rvert = 1$, its vertex is a sink, and if $\lvert S \rvert = 3$, the fourth vertex is a source. If $S = \{a, b\}$ with the arc $ab$, then $b$ is a sink. There are $4 \cdot 8 = 32$ orientations with a source, $32$ with a sink, and $4 \cdot 3 \cdot 2 = 24$ with both. So $64 - 40 = 24$ are strong.
:::

::: solution exr:ttp-theta-flows
Orient all edges one way. The flows are the triples $(a, b, c)$ with $a + b + c = 0$. Over $\mathbb{Z}_4$, of the $9$ pairs $(a, b)$ with $a, b \ne 0$, three have $a + b = 0$, so $6$ remain. Over $\mathbb{Z}_2 \times \mathbb{Z}_2$, $c = a + b \ne 0$ asks $a \ne b$: $3 \cdot 2 = 6$. The theorem gives $(1 - k) + (1 - k)^2 = (k - 1)(k - 2) = 6$.
:::

::: solution exr:ttp-bridge-flow
Let $f$ be a bridge, and let $S$ be the vertex set of the component of $G \setminus f$ that holds the tail of $f$. Add the conditions $\delta_v(\varphi) = 0$ for $v \in S$. An edge with both ends in $S$ adds $\varphi(e) - \varphi(e) = 0$. Only $f$ leaves $S$, so the sum is $-\varphi(f) = 0$.
:::

::: solution exr:ttp-hyperbola
Put $y - 1 = (x - 1)^{-1}$. The term of $A$ is $(x - 1)^{r(E) - \lvert A \rvert}$, and the binomial theorem gives $(x - 1)^{r(E)} (1 + (x - 1)^{-1})^{\lvert E \rvert} = (x - 1)^{r(E) - \lvert E \rvert} x^{\lvert E \rvert}$.
:::

::: solution exr:ttp-series
Let $e_1, e_2$ be the new edges. They lie on a cycle, since $e$ does, so $e_1$ is neither a loop nor a bridge. In $G' \setminus e_1$ the edge $e_2$ is a bridge, and contracting it gives $G \setminus e$; so $T(G' \setminus e_1) = x \, T(G \setminus e)$. Also $G' / e_1 = G$. For the digon, $(x + y) + x \cdot x$ is the polynomial of the triangle, and for the triangle, $(x^2 + x + y) + x \cdot x^2$ is that of $C_4$.
:::

::: solution exr:ttp-compute
There are three groups. The three trees have $T = x^4$. Three graphs are a triangle with two bridges: two pendant edges at one vertex, two at different vertices, or a path of two edges at one vertex. They have $T = x^2(x^2 + x + y)$. Two graphs have $T = x(x^3 + 2x^2 + x + 2xy + y + y^2)$: $K_4$ without an edge, with one pendant edge at a vertex of degree $2$ or of degree $3$. In each group the graphs are glued at vertices from the same pieces, so @prop:ttp-sum gives the same product.
:::

::: solution exr:ttp-largest
For a base $B$ and $u \in B$, the complement of $C^{*}(u, B)$ is the hyperplane $\operatorname{cl}(B \setminus \{u\})$, by part 3 of @prop:mdm-cocircuits. Since $e$ is largest, removing $e$ from a circuit or cocircuit that holds another element keeps its least element.

1. Let $e \notin B$. Fundamental circuits are the same in $M \setminus e$, and $C^{*}_{M \setminus e}(u, B) = C^{*}(u, B) \setminus \{e\}$, since closures in $M \setminus e$ are closures in $M$ without $e$. Let $e \in B$ and $B' = B \setminus \{e\}$. Closures in $M / e$ are $\operatorname{cl}(X \cup \{e\}) \setminus \{e\}$, so $C^{*}_{M / e}(u, B') = C^{*}(u, B)$. The circuit of $M / e$ in $B' \cup \{f\}$ is $C(f, B) \setminus \{e\}$, since adding $e$ to it, if needed, gives a circuit of $M$ in $B \cup \{f\}$. Last, $e$ is least in $C^{*}(e, B)$ only if $C^{*}(e, B) = \{e\}$, a coloop, and least in $C(e, B)$ only if $C(e, B) = \{e\}$, a loop.
2. A loop has $C(e, B) = \{e\}$, and a coloop has $C^{*}(e, B) = \{e\}$. The other activities stay as in 1.

So the sum $A(M)$ of @thm:ttp-activities obeys $A(M) = A(M \setminus e) + A(M / e)$, $y \, A(M \setminus e)$ or $x \, A(M / e)$, with the bases of $M$ split by $e \in B$. These are the rules of @thm:ttp-recursion for the same $e$, and $A = T = 1$ for $E = \emptyset$. Induction on $\lvert E \rvert$ gives $A(M) = T(M)$. The count asked for is the coefficient of $x$, which does not depend on the order.
:::

::: solution exr:ttp-fano-code
The sets with at most $2$ elements are independent: $1, 7, 21$ of them. Of the $35$ triples, the $7$ lines have rank $2$ and $28$ have rank $3$. Larger sets have rank $3$. Compared with the sum $\sum_S (1 - z)^{\lvert S \rvert} z^{7 - \lvert S \rvert} = 1$ (each set with weight $1$), the factors $2^{3 - r(S)}$ add
$$ \begin{aligned} & 7 z^7 + 21 (1 - z) z^6 + 21 (1 - z)^2 z^5 + 7 (1 - z)^3 z^4 \\ &= 7 z^4 \bigl( z + (1 - z) \bigr)^3 = 7z^4 . \end{aligned} $$
So $W_C = 1 + 7z^4$. A word $v \in C^{\perp}$ with three nonzero places $S$ has $\sum_{i \in S} a_i = 0$, so the columns in $S$ are three vectors $a, b, a + b$: a line. Each line gives such a word.
:::

::: solution exr:ttp-bicycle
Let $\mathbb{1} = (1, \dots, 1)$ and $R = C \cap C^{\perp}$.

Step 1. By the proof of @thm:ttp-codes, $2^{r - r(A)}$ codewords of $C$ vanish on $A$. Since $C^{\perp}$ is the null space of $N$, the words of $C^{\perp}$ that vanish outside $A$ are the relations among the columns in $A$, and they number $2^{\lvert A \rvert - r(A)}$. At $(-1, -1)$ the term of $A$ is $(-2)^{r + \lvert A \rvert - 2r(A)} = (-1)^{r + \lvert A \rvert} \, 2^{r - r(A)} \, 2^{\lvert A \rvert - r(A)}$. So $T(-1, -1) = (-1)^r \sum (-1)^{\lvert A \rvert}$ over the triples $(A, c, v)$ with $c \in C$ zero on $A$ and $v \in C^{\perp}$ zero outside $A$.

Step 2. Fix $c$ and $v$. The sets $A$ run from the support of $v$ to the zero set $Z$ of $c$. Their signs add to $0$ unless the two are equal, that is, $c + v = \mathbb{1}$, and then to $(-1)^{\operatorname{wt}(v)}$. So $T(-1, -1) = (-1)^r \sum_{c \in S} (-1)^{n - \operatorname{wt}(c)}$, where $S$ is the set of $c \in C$ with $c + \mathbb{1} \in C^{\perp}$.

Step 3. Each $b \in R$ has $b \cdot b = 0$, so $\operatorname{wt}(b)$ is even and $\mathbb{1} \cdot b = 0$. So $\mathbb{1} \in R^{\perp} = C + C^{\perp}$, and $S$ is not empty. If $c_0 \in S$, then $S = c_0 + R$, with $2^d$ elements. Since $\operatorname{wt}(c_0 + b) \equiv \operatorname{wt}(c_0) + \operatorname{wt}(b)$, all of $S$ has the parity of $\operatorname{wt}(c_0)$.

Step 4. For $c \in C$, $c \cdot (\mathbb{1} + c_0) = 0$ gives $c \cdot c_0 = c \cdot c$. The form $c \cdot c'$ passes to $Q = C / R$, of dimension $m = r - d$, where it is nondegenerate, and the class $w$ of $c_0$ has $\langle u, u \rangle = \langle u, w \rangle$ for all $u$. We show $\langle w, w \rangle \equiv m$ by induction on $m$. If $\langle u, u \rangle = 0$ for all $u$, then $w = 0$, and $m$ is even: take $u \ne 0$ and $u'$ with $\langle u, u' \rangle = 1$, and split $Q$ into their span and its orthogonal complement. Otherwise take $u$ with $\langle u, u \rangle = 1$. Then $Q = \langle u \rangle \oplus u^{\perp}$, and $w = u + w'$ with $w'$ of the same kind in $u^{\perp}$. So $\langle w, w \rangle = 1 + \langle w', w' \rangle \equiv 1 + (m - 1)$.

So $\operatorname{wt}(c_0) = c_0 \cdot c_0 \equiv r - d$, and $T(-1, -1) = (-1)^{r + n - r + d} \, 2^d = (-1)^n (-2)^d$.
:::

::: solution exr:ttp-lean
The binomial theorem `Finset.sum_pow_mul_eq_add_pow` gives each factor, and `Finset.sum_mul` with `Finset.mul_sum` splits the double sum into a product.

```lean
import Mathlib

open Finset

theorem tutte_loops_coloops {α R : Type*} [DecidableEq α] [CommRing R]
    (C L : Finset α) (x y : R) :
    ∑ S ∈ C.powerset, ∑ U ∈ L.powerset,
      (x - 1) ^ (C.card - S.card) * (y - 1) ^ U.card = x ^ C.card * y ^ L.card := by
  have hC : ∑ S ∈ C.powerset, (x - 1) ^ (C.card - S.card) = x ^ C.card := by
    have h := Finset.sum_pow_mul_eq_add_pow (1 : R) (x - 1) C
    rw [show (1 : R) + (x - 1) = x by ring] at h
    simpa using h
  have hL : ∑ U ∈ L.powerset, (y - 1) ^ U.card = y ^ L.card := by
    have h := Finset.sum_pow_mul_eq_add_pow (y - 1) (1 : R) L
    rw [show (y - 1) + 1 = y by ring] at h
    simpa using h
  calc ∑ S ∈ C.powerset, ∑ U ∈ L.powerset, (x - 1) ^ (C.card - S.card) * (y - 1) ^ U.card
      = (∑ S ∈ C.powerset, (x - 1) ^ (C.card - S.card)) * ∑ U ∈ L.powerset, (y - 1) ^ U.card := by
        rw [Finset.sum_mul]; simp_rw [Finset.mul_sum]
    _ = x ^ C.card * y ^ L.card := by rw [hC, hL]
```
:::
