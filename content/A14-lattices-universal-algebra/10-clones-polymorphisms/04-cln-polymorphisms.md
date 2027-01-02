---
title: Polymorphisms
---

The monotone operations on $\{0, 1\}$ are those that keep the order $\leq$. This section turns this remark into a second way to describe clones, by relations.

## Operations that preserve a relation

::: definition def:cln-preserve (Polymorphism, invariant relation) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch10Clones.lean"}
Let $k \geq 1$. A $k$-ary relation on $A$ is a set $\rho \subseteq A^k$, and we write a tuple $r \in A^k$ as $(r(1), \dots, r(k))$. An operation $f \in \mathcal{O}_A^{(n)}$ *preserves* $\rho$ when for all $r_1, \dots, r_n \in \rho$ the tuple
$$ f(r_1, \dots, r_n) = \big( f(r_1(1), \dots, r_n(1)), \ \dots, \ f(r_1(k), \dots, r_n(k)) \big) $$ {#eq:cln-columns}
lies in $\rho$. Let $\Gamma$ be a set of relations on $A$, of any arities $k \geq 1$. The operations that preserve each member of $\Gamma$ are the **polymorphisms** of $\Gamma$, and they form the set $\operatorname{Pol} \Gamma$. For $F \subseteq \mathcal{O}_A$, the relations that each member of $F$ preserves are the **invariant relations** of $F$, and they form the set $\operatorname{Inv} F$. We write $\operatorname{Pol} \rho$ for $\operatorname{Pol} \{\rho\}$.
:::

Write $r_1, \dots, r_n$ as the rows of an $n \times k$ matrix. Then $f(r_1, \dots, r_n)$ applies $f$ to each column, as @fig:cln-polymorphism shows. For each $k$, the full relation $A^k$ and the empty relation $\varnothing \subseteq A^k$ lie in $\operatorname{Inv} F$. For $\varnothing$ there are no rows to test.

::: figure fig:cln-polymorphism {fig=a14-cln-polymorphism width=0.55}
The majority operation $\operatorname{maj}$ on $\{0, 1\}$ applied to three members of $\leq$, written as rows. It acts on each column and gives the row $(0, 1)$, which lies in $\leq$ again.
:::

::: definition def:cln-relational-clone (Relational clone) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch10Clones.lean"}
A set $R$ of relations on $A$ is a **relational clone** when $R = \operatorname{Inv} F$ for some $F \subseteq \mathcal{O}_A$.
:::

Chapter 11 describes the relational clones on a finite set from the inside, by the formulas that define relations from relations. Here we prove the first closure properties.

::: proposition prop:cln-pol-clone (Polymorphisms form a clone) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch10Clones.lean"}
Let $\Gamma$ be a set of relations on $A$, and $F \subseteq \mathcal{O}_A$.

1. $\operatorname{Pol} \Gamma$ is a clone.
2. $\operatorname{Inv} F$ contains $A^k$ and $\varnothing \subseteq A^k$ for each $k \geq 1$. It is closed under three constructions. (a) It contains the intersection of each nonempty set of its $k$-ary members. (b) It contains the product $\rho \times \sigma \subseteq A^{k + l}$ of $\rho \subseteq A^k$ and $\sigma \subseteq A^l$, the set of the tuples $(r(1), \dots, r(k), s(1), \dots, s(l))$ with $r \in \rho$ and $s \in \sigma$, for $\rho, \sigma \in \operatorname{Inv} F$. (c) It contains the relation $\rho_\pi = \{ r \circ \pi : r \in \rho \} \subseteq A^m$, for $\rho \in \operatorname{Inv} F$ of arity $k$ and a map $\pi \colon [m] \to [k]$.
3. $\operatorname{Inv} F = \operatorname{Inv} \operatorname{Clo}(F)$.
:::

::: proof
(1) Let $\rho \in \Gamma$ be $k$-ary and $r_1, \dots, r_n \in \rho$. Then $p^n_i(r_1, \dots, r_n) = r_i \in \rho$, so each projection preserves $\rho$. Let $f \in (\operatorname{Pol} \Gamma)^{(m)}$ and $g_1, \dots, g_m \in (\operatorname{Pol} \Gamma)^{(n)}$. Put $s_j = g_j(r_1, \dots, r_n)$, which lies in $\rho$. By @eq:cln-composition at each column,
$$ f(g_1, \dots, g_m)(r_1, \dots, r_n) = f(s_1, \dots, s_m) , $$
and this lies in $\rho$, since $f$ preserves $\rho$.

(2) The remark after @def:cln-preserve settles the cases $A^k$ and $\varnothing$. Let $f \in F^{(n)}$.

(a) If $r_1, \dots, r_n$ lie in each relation of the set, then so does $f(r_1, \dots, r_n)$.

(b) Let $(r_i, s_i)$ be rows in $\rho \times \sigma$. Column by column, $f$ applied to them gives $(f(r_1, \dots, r_n), f(s_1, \dots, s_n))$, which lies in $\rho \times \sigma$.

(c) Let $r_1, \dots, r_n \in \rho$. At the column $l \in [m]$, $f$ applied to the rows $r_i \circ \pi$ gives $f(r_1(\pi(l)), \dots, r_n(\pi(l)))$. So $f(r_1 \circ \pi, \dots, r_n \circ \pi) = f(r_1, \dots, r_n) \circ \pi \in \rho_\pi$.

(3) Since $F \subseteq \operatorname{Clo}(F)$, $F$ preserves each relation that $\operatorname{Clo}(F)$ preserves. So $\operatorname{Inv} \operatorname{Clo}(F) \subseteq \operatorname{Inv} F$. Conversely, let $\rho \in \operatorname{Inv} F$. Then $F \subseteq \operatorname{Pol} \rho$, which is a clone by (1). So $\operatorname{Clo}(F) \subseteq \operatorname{Pol} \rho$, that is, $\rho \in \operatorname{Inv} \operatorname{Clo}(F)$.
:::

For an injective $\pi$, the relation $\rho_\pi$ in (c) is a projection of $\rho$ to the coordinates $\pi(1), \dots, \pi(m)$, in this order. For $\pi$ not injective, it repeats coordinates.

Let $R_A$ be the set of all relations on $A$ of arity at least $1$. The relation "$f$ preserves $\rho$" between $\mathcal{O}_A$ and $R_A$ gives a polarity (@def:ltc-polarity), and its two maps are $F \mapsto \operatorname{Inv} F$ and $\Gamma \mapsto \operatorname{Pol} \Gamma$. By @thm:ltc-polarity, both maps reverse inclusion, $F \subseteq \operatorname{Pol} \operatorname{Inv} F$ and $\Gamma \subseteq \operatorname{Inv} \operatorname{Pol} \Gamma$. The closed sets on the side of operations are the sets $\operatorname{Pol} \Gamma$, which are clones by (1). The closed sets on the side of relations are the relational clones, since $\operatorname{Inv} F = \operatorname{Inv} \operatorname{Pol} \operatorname{Inv} F$. By @thm:ltc-polarity (5), $\operatorname{Inv}$ is a bijection from the clones of the form $\operatorname{Pol} \Gamma$ onto the relational clones, and it reverses inclusion. Chapter 11 proves that on a finite set each clone has this form.

## Invariant relations of an algebra

::: proposition prop:cln-inv-subpowers (Invariant relations are subpowers) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch10Clones.lean"}
Let $A$ be an algebra, $k \geq 1$ and $\rho \subseteq A^k$. Then $\rho \in \operatorname{Inv} \operatorname{Clo}(A)$ exactly when $\rho$ is a subuniverse of the power $A^k$.
:::

::: proof
Let $G$ be the set of the basic operations of $A$. By @prop:cln-term-clone and @prop:cln-pol-clone (3), $\operatorname{Inv} \operatorname{Clo}(A) = \operatorname{Inv} \operatorname{Clo}(G) = \operatorname{Inv} G$. The operations of $A^k$ act coordinatewise (@def:alc-product), so $F^{A^k}(r_1, \dots, r_n)$ is the tuple of @eq:cln-columns for $f = F^A$.

Let $\rho \in \operatorname{Inv} \operatorname{Clo}(A)$. Then each $F^A$ preserves $\rho$, so $F^{A^k}(r_1, \dots, r_n) \in \rho$ for all $r_1, \dots, r_n \in \rho$. So $\rho$ is a subuniverse of $A^k$. Conversely, let $\rho$ be a subuniverse of $A^k$. Then $F^{A^k}(r_1, \dots, r_n) \in \rho$ for all $r_i \in \rho$, so each $F^A$ preserves $\rho$. Hence $\rho \in \operatorname{Inv} G = \operatorname{Inv} \operatorname{Clo}(A)$.
:::

So term equivalent algebras have the same subuniverses of each power $A^k$. A congruence is an equivalence relation that is a subuniverse of $A^2$, by @def:alc-congruence. So term equivalent algebras also have the same congruences.

## Examples

::: example ex:cln-pol-order (The polymorphisms of an order)
Let $\leq$ be a partial order on $A$. Rows $r_i = (a_i, b_i)$ lie in $\leq$ exactly when $a_i \leq b_i$ for each $i$, that is, when $a \leq b$ coordinatewise for $a = (a_1, \dots, a_n)$ and $b = (b_1, \dots, b_n)$. Then $f(r_1, \dots, r_n) = (f(a), f(b))$. So $f$ preserves $\leq$ exactly when $f$ is monotone. @prop:cln-pol-clone (1) gives a second proof that the monotone operations form a clone.

On $\{0, 1\}$ we claim that $\operatorname{Pol}(\leq) = \operatorname{Clo}(\{\wedge, \vee, c_0, c_1\})$, where $c_0$ and $c_1$ are the unary constants. These four operations are monotone, so the right side lies in the clone on the left. Let $f$ be monotone and $n$-ary. If $f(0, \dots, 0) = 1$, then $f$ is the constant $1$, by monotonicity. If $f(1, \dots, 1) = 0$, then $f$ is the constant $0$. Constants $c_b(p^n_1)$ lie on the right. Otherwise $f(0, \dots, 0) = 0$ and $f(1, \dots, 1) = 1$. Then @exr:jns-lattice-two-clone (2) makes $f$ a term operation of the lattice $\mathbf{2}$, so $f \in \operatorname{Clo}(\{\wedge, \vee\})$.

In arity $2$ this gives the $6$ operations $c_0(x)$, $c_1(x)$, $x$, $y$, $x \wedge y$ and $x \vee y$. In arity $3$ it gives the $18$ term operations of the lattice $\mathbf{2}$ and the two constants, $20$ in all.
:::

::: example ex:cln-graph (The polymorphisms of a graph)
Let $G = (V, E)$ be a graph, with $E$ a symmetric relation on $V$. An $n$-ary polymorphism of $E$ is a map $f \colon V^n \to V$ with this property: whenever $(a_i, b_i) \in E$ for each $i$, also $(f(a), f(b)) \in E$. So $f$ is a homomorphism from the graph $G^n$ to $G$. Here $G^n$ joins $a$ and $b$ when $E$ contains $(a_i, b_i)$ for each $i$.

Take the graph with one edge: $V = \{0, 1\}$, and $E$ the relation $\neq$. A binary $f$ is a polymorphism exactly when $f(1 - a_1, 1 - a_2) = 1 - f(a_1, a_2)$ for all $a_1, a_2$. So $f(0, 0)$ and $f(0, 1)$ fix $f$, and there are $4$ binary polymorphisms: $x$, $y$, $1 - x$ and $1 - y$. The polymorphisms of graphs, and of other finite structures, decide the complexity of constraint problems. A22 studies them.
:::

The theorem of Baker and Pixley (@thm:jns-baker-pixley) reads well in these terms. Let $A$ be a finite algebra with a near-unanimity term of arity $d + 1$. Let $\Gamma_d$ be the set of the subuniverses of $A^d$. By @prop:cln-inv-subpowers, $\Gamma_d$ is the set of the $d$-ary members of $\operatorname{Inv} \operatorname{Clo}(A)$. The theorem says that $\operatorname{Clo}(A) = \operatorname{Pol} \Gamma_d$; the empty subuniverse changes nothing, since each operation preserves it. So the invariant relations of arity $d$ already decide the clone.

::: check chk:cln-polymorphisms

1. Does $x \oplus y$ preserve the order $\leq$ on $\{0, 1\}$?
2. Which unary operations on $\{0, 1\}$ preserve the relation $\{0\}$?
:::
