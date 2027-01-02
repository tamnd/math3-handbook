---
title: Clones
---

Throughout the chapter, $A$ is a nonempty set. For $n \geq 1$, $\mathcal{O}_A^{(n)}$ is the set of all $n$-ary operations on $A$, and $\mathcal{O}_A$ is the union of these sets over all $n \geq 1$. For $C \subseteq \mathcal{O}_A$ we write $C^{(n)} = C \cap \mathcal{O}_A^{(n)}$, the *$n$-ary part* of $C$. We also write $[m] = \{1, \dots, m\}$.

## Projections and composition

For $1 \leq i \leq n$, the operation $p^n_i \in \mathcal{O}_A^{(n)}$ sends each $(a_1, \dots, a_n) \in A^n$ to $a_i$. The same symbol serves on every set, and the text names the set. Let $f \in \mathcal{O}_A^{(m)}$ and $g_1, \dots, g_m \in \mathcal{O}_A^{(n)}$. Their *composition* is the $n$-ary operation given by
$$ f(g_1, \dots, g_m)(a) = f\big(g_1(a), \dots, g_m(a)\big) \qquad (a \in A^n) . $$ {#eq:cln-composition}
@fig:cln-composition draws a composition as wiring.

::: figure fig:cln-composition {fig=a14-cln-composition width=0.6}
The composition $f(g_1, g_2)$ of a binary $f$ with ternary $g_1$ and $g_2$. Each $g_j$ reads all three inputs $a_1, a_2, a_3$, and $f$ reads the two values $g_1(a)$ and $g_2(a)$.
:::

::: definition def:cln-clone (Clone) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch10Clones.lean"}
The operations $p^n_i$, for $n \geq 1$ and $1 \leq i \leq n$, are the **projection operations** on $A$. A set $C \subseteq \mathcal{O}_A$ is a **clone** on $A$ when

1. $C$ contains each projection operation on $A$, and
2. $f(g_1, \dots, g_m) \in C$ whenever $f \in C^{(m)}$ and $g_1, \dots, g_m \in C^{(n)}$.
:::

Three rules of computation follow from @eq:cln-composition. Let $f \in \mathcal{O}_A^{(m)}$, $g_1, \dots, g_m \in \mathcal{O}_A^{(n)}$ and $h_1, \dots, h_n \in \mathcal{O}_A^{(k)}$. Write $g_j(h)$ for $g_j(h_1, \dots, h_n)$. Then
$$ \begin{aligned} f(g_1, \dots, g_m)(h_1, \dots, h_n) &= f\big(g_1(h), \dots, g_m(h)\big), \\ g_j(p^n_1, \dots, p^n_n) &= g_j, \qquad p^n_i(h_1, \dots, h_n) = h_i . \end{aligned} $$ {#eq:cln-assoc}
At a point $a \in A^k$, both sides of the first equation give $f$ at the values $g_j(h_1(a), \dots, h_n(a))$. The other two equations are as direct.

::: example ex:cln-first-clones (First clones)
1. The set $\mathcal{O}_A$ is a clone, since a composition of operations is an operation.
2. The set $\mathcal{J}_A$ of all projection operations on $A$ is a clone. Indeed, @eq:cln-assoc gives $p^m_j(p^n_{i_1}, \dots, p^n_{i_m}) = p^n_{i_j}$. Each clone contains $\mathcal{J}_A$, so $\mathcal{J}_A$ is the least clone on $A$.
3. Let $\leq$ be a partial order on $A$, and order $A^n$ coordinatewise. An operation $f$ is *monotone* when $a \leq b$ gives $f(a) \leq f(b)$. The monotone operations form a clone. @exr:cln-monotone asks for a proof, and @ex:cln-pol-order gives a second one.
:::

## The lattice of clones

::: proposition prop:cln-clone-lattice (The lattice of clones) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch10Clones.lean"}
1. The intersection of a nonempty set of clones on $A$ is a clone. So each $F \subseteq \mathcal{O}_A$ lies in a least clone $\operatorname{Clo}(F)$, the clone *generated* by $F$. The map $F \mapsto \operatorname{Clo}(F)$ is a closure operator on $\mathcal{O}_A$ (@def:ltc-closure-operator).
2. For each $F \subseteq \mathcal{O}_A$, $\operatorname{Clo}(F)$ is the union of the clones $\operatorname{Clo}(F_0)$ over the finite sets $F_0 \subseteq F$. So $\operatorname{Clo}$ is an algebraic closure operator (@def:ltc-algebraic-closure).
3. The clones on $A$, ordered by inclusion, form an algebraic lattice, the **lattice of clones** on $A$. Its meets are intersections, and the join of clones $C_i$ is $\operatorname{Clo}(\bigcup_i C_i)$. Its compact elements are the clones $\operatorname{Clo}(F_0)$ with $F_0$ finite.
:::

::: proof
(1) Each clone contains the projections, so the intersection does. Let $f$ and $g_1, \dots, g_m$ lie in the intersection. Then $f(g_1, \dots, g_m)$ lies in each clone of the set, so it lies in the intersection. The clones that contain $F$ form a nonempty set, since $\mathcal{O}_A$ is one of them. Their intersection is the least clone that contains $F$.

Now $F \subseteq \operatorname{Clo}(F)$. If $F \subseteq G$, then $\operatorname{Clo}(G)$ is a clone that contains $F$, so $\operatorname{Clo}(F) \subseteq \operatorname{Clo}(G)$. A clone $C$ has $\operatorname{Clo}(C) = C$, so $\operatorname{Clo}(\operatorname{Clo}(F)) = \operatorname{Clo}(F)$.

(2) Let $U$ be the union. By (1), $U \subseteq \operatorname{Clo}(F)$. Also $F \subseteq U$, since $f \in \operatorname{Clo}(\{f\})$. We show that $U$ is a clone, so that $\operatorname{Clo}(F) \subseteq U$. The projections lie in $\operatorname{Clo}(\varnothing) \subseteq U$. Let $f \in \operatorname{Clo}(F_0)^{(m)}$ and $g_j \in \operatorname{Clo}(F_j)^{(n)}$, with finite sets $F_0, \dots, F_m \subseteq F$. Their union $G$ is finite, and by (1) all these operations lie in the clone $\operatorname{Clo}(G)$. So $f(g_1, \dots, g_m) \in \operatorname{Clo}(G) \subseteq U$.

(3) The clones are exactly the closed sets of $\operatorname{Clo}$. So (2) and @thm:ltc-algebraic-lattice (1) give an algebraic lattice with the compact elements $\operatorname{Clo}(F_0)$, $F_0$ finite. By (1) the meet of clones is their intersection. Their join is the least clone that contains their union.
:::

## The parts of a generated clone

::: lemma lem:cln-parts (The parts of a generated clone) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch10Clones.lean"}
Let $F \subseteq \mathcal{O}_A$ and $n \geq 1$. Then $\operatorname{Clo}(F)^{(n)}$ is the least set $S \subseteq \mathcal{O}_A^{(n)}$ with these two properties:

1. $p^n_1, \dots, p^n_n \in S$;
2. $f(g_1, \dots, g_m) \in S$ whenever $f \in F^{(m)}$ and $g_1, \dots, g_m \in S$.
:::

::: proof
For each $k \geq 1$, let $S_k$ be the intersection of all sets $S \subseteq \mathcal{O}_A^{(k)}$ with (1) and (2) for $k$ in place of $n$. The set $\mathcal{O}_A^{(k)}$ is one of them, and $S_k$ has (1) and (2) itself. So $S_k$ is the least such set. The set $\operatorname{Clo}(F)^{(k)}$ has (1) and (2), so $S_k \subseteq \operatorname{Clo}(F)^{(k)}$.

For the converse, let $S$ be the union of all $S_k$. We show that $S$ is a clone that contains $F$. Then $\operatorname{Clo}(F) \subseteq S$, and so $\operatorname{Clo}(F)^{(n)} \subseteq S_n$.

The set $S$ contains the projections, by (1). For $f \in F^{(m)}$, @eq:cln-assoc gives $f = f(p^m_1, \dots, p^m_m)$, and this lies in $S_m$ by (1) and (2). It remains to show that $S$ is closed under composition. Fix $g_1, \dots, g_k \in S_n$, and let
$$ T = \{ h \in \mathcal{O}_A^{(k)} : h(g_1, \dots, g_k) \in S_n \} . $$
By @eq:cln-assoc, $p^k_i(g_1, \dots, g_k) = g_i \in S_n$, so $T$ contains $p^k_1, \dots, p^k_k$. Let $f \in F^{(m)}$ and $h_1, \dots, h_m \in T$. By @eq:cln-assoc,
$$ f(h_1, \dots, h_m)(g_1, \dots, g_k) = f\big(h_1(g_1, \dots, g_k), \dots, h_m(g_1, \dots, g_k)\big) , $$
and this lies in $S_n$ by (2) for $S_n$. So $T$ has (1) and (2) for $k$, and hence $S_k \subseteq T$. Thus $h(g_1, \dots, g_k) \in S_n$ for all $h \in S_k$.
:::

The lemma has a reading in terms of Chapter 6. Regard an $n$-ary operation as the family of its values at the points of $A^n$, so that $\mathcal{O}_A^{(n)} = A^{A^n}$. By @eq:cln-composition, the map $(g_1, \dots, g_m) \mapsto f(g_1, \dots, g_m)$ works point by point. So it is the operation $f$ of the power $B^{A^n}$ of the algebra $B = (A, F)$. @lem:cln-parts therefore says that $\operatorname{Clo}(F)^{(n)}$ is the subuniverse of $B^{A^n}$ generated by $p^n_1, \dots, p^n_n$ (@def:alc-subalgebra). For a finite set $F$ on a finite set $A$, the lemma is an algorithm. Start from the projections, and apply the members of $F$ until nothing new appears. The program of the chapter, in `examples/A14/clones`, works in this way.

::: example ex:cln-and (The clone generated by conjunction)
On $\{0, 1\}$, for a nonempty set $S \subseteq [n]$, let $\wedge_S$ be the operation $a \mapsto \min_{i \in S} a_i$. Then
$$ \operatorname{Clo}(\{\wedge\})^{(n)} = \{ \wedge_S : \varnothing \neq S \subseteq [n] \} , $$
and these $2^n - 1$ operations are distinct.

We use @lem:cln-parts. The set on the right contains $p^n_i = \wedge_{\{i\}}$, and it is closed under $\wedge$, since $\wedge(\wedge_S, \wedge_T) = \wedge_{S \cup T}$. So it contains $\operatorname{Clo}(\{\wedge\})^{(n)}$. Conversely, $\wedge_S$ comes from the projections $p^n_i$ with $i \in S$ by $|S| - 1$ applications of $\wedge$. So it lies in each set with (1) and (2).

Let $S \neq T$, say with $i \in S \setminus T$; the other case is the same. Let $e$ have $e_i = 0$ and all other coordinates $1$. Then $\wedge_S(e) = 0$. Since $T$ is nonempty and $i \notin T$, $\wedge_T(e) = 1$. So $\wedge_S \neq \wedge_T$.
:::

## A finite set of generators

::: proposition prop:cln-finitely-generated (Finitely many generators suffice) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch10Clones.lean"}
Let $A$ be a finite set with $k \geq 2$ elements, listed as $0, 1, \dots, k - 1$ and ordered in this way. Then
$$ \mathcal{O}_A = \operatorname{Clo}\big(\mathcal{O}_A^{(1)} \cup \{\max, \min\}\big) . $$
In particular, $\mathcal{O}_A$ is a finitely generated clone.
:::

::: proof
Let $C$ be the clone on the right, and let $f \in \mathcal{O}_A^{(n)}$. For $h_1, h_2 \in C^{(n)}$, the point by point maximum of $h_1$ and $h_2$ is the composition $\max(h_1, h_2)$, so it lies in $C$. By induction, the point by point maximum of any finite list in $C^{(n)}$ lies in $C$, and the same holds for the minimum.

For $b \in A$, let $c_b \in \mathcal{O}_A^{(1)}$ be the constant with value $b$. Let $\chi_b \in \mathcal{O}_A^{(1)}$ send $b$ to $k - 1$ and the other elements to $0$. For $a \in A^n$, put
$$ g_a(x) = \min\big(\chi_{a_1}(x_1), \dots, \chi_{a_n}(x_n), c_{f(a)}(x_1)\big) \qquad (x \in A^n) . $$
Here $\chi_{a_i}(x_i)$ stands for the composition $\chi_{a_i}(p^n_i)$, so $g_a \in C$. At $x = a$, each $\chi_{a_i}(a_i)$ is $k - 1$, so $g_a(a) = f(a)$. At $x \neq a$, some $x_i \neq a_i$, so $g_a(x) = 0$. Hence at each $x \in A^n$, the maximum of all $g_a(x)$ is $g_x(x) = f(x)$. So $f$ is the maximum of the finitely many $g_a$, and $f \in C$.
:::

::: corollary cor:cln-binary (The binary part decides) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch10Clones.lean"}
Let $A$ be finite and $E$ a clone on $A$. Then $E = \mathcal{O}_A$ exactly when $E^{(2)} = \mathcal{O}_A^{(2)}$.
:::

::: proof
If $E = \mathcal{O}_A$, then $E^{(2)} = \mathcal{O}_A^{(2)}$. Conversely, let $E^{(2)} = \mathcal{O}_A^{(2)}$. If $|A| = 1$, then $\mathcal{O}_A^{(n)} = \{p^n_1\}$ for each $n$, so $E = \mathcal{O}_A$. Let $|A| \geq 2$. For $u \in \mathcal{O}_A^{(1)}$, the binary operation $u'(x, y) = u(x)$ lies in $E$. So $u = u'(p^1_1, p^1_1) \in E$. Also $\max$ and $\min$ lie in $E^{(2)}$. By @prop:cln-finitely-generated, $\mathcal{O}_A \subseteq E$.
:::

@exr:cln-three-generator shows that one binary operation can generate $\mathcal{O}_A$ on $A = \{0, 1, 2\}$.

::: check chk:cln-clones

1. On $\{0, 1\}$, do the operations $f$ with $f(0, \dots, 0) = 0$ form a clone?
2. What is $\operatorname{Clo}(\varnothing)$?
3. How many binary operations does $\operatorname{Clo}(\{\wedge\})$ contain on $\{0, 1\}$?
:::
