---
title: Clone homomorphisms
---

Two algebras of different languages can have the same clone, as the Boolean algebra and the ring of @ex:cln-boolean-ring show. So it is the clone that carries the identities of an algebra, and not the names of its operations. This section compares clones by maps that keep projections and composition. Such maps decide whether one algebra lies in the variety of another, and they carry strong Mal'cev conditions from one clone to another.

## Maps between clones

::: definition def:cln-clone-hom (Clone homomorphism) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch10Clones.lean"}
Let $C$ be a clone on $A$ and $D$ a clone on $B$. A map $\xi \colon C \to D$ is a **clone homomorphism** when

1. $\xi(C^{(n)}) \subseteq D^{(n)}$ for each $n \geq 1$;
2. $\xi(p^n_i) = p^n_i$ for all $n \geq 1$ and $1 \leq i \leq n$;
3. $\xi(f(g_1, \dots, g_m)) = \xi(f)(\xi(g_1), \dots, \xi(g_m))$ for all $f \in C^{(m)}$ and $g_1, \dots, g_m \in C^{(n)}$.
:::

In (2), the projection on the left is an operation on $A$, and the projection on the right is an operation on $B$. A clone homomorphism maps operations to operations. In general it does not come from a map between the sets $A$ and $B$. A composite of two clone homomorphisms is a clone homomorphism, since each of the three conditions passes through the composite.

F2 interprets one structure in another by formulas (@def:dfn-interpretation). A clone homomorphism $\xi \colon \operatorname{Clo}(A) \to \operatorname{Clo}(B)$ is a similar device for algebras. It gives each term operation of $A$ a term operation of $B$, and by (3) it respects substitution. It uses terms in place of formulas, and it keeps the universe $B$ as it is, with no domain in a power of $A$.

## Birkhoff's theorem for clones

::: theorem thm:cln-birkhoff-clone (Varieties and clone homomorphisms) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch10Clones.lean"}
Let $A$ be an algebra.

1. Let $B$ be an algebra of the language of $A$. Then $B \in \mathsf{V}(A)$ exactly when the rule $t^A \mapsto t^B$, for $n \geq 1$ and $t \in T(X_n)$, defines a map $\operatorname{Clo}(A) \to \operatorname{Clo}(B)$. That is, $s^A = t^A$ implies $s^B = t^B$ for all $n \geq 1$ and $s, t \in T(X_n)$. This map is then a clone homomorphism onto $\operatorname{Clo}(B)$.
2. Let $B$ be a nonempty set and $\xi \colon \operatorname{Clo}(A) \to \mathcal{O}_B$ a clone homomorphism. Give $B$ the operations $F^B = \xi(F^A)$, one for each operation symbol $F$. Then $t^B = \xi(t^A)$ for each $n \geq 1$ and $t \in T(X_n)$, and the algebra $B$ lies in $\mathsf{V}(A)$.
3. Let $B$ be an algebra of the language of $A$. Then $B \in \mathsf{V}(A)$ exactly when some clone homomorphism $\xi \colon \operatorname{Clo}(A) \to \mathcal{O}_B$ has $\xi(F^A) = F^B$ for each operation symbol $F$.
:::

::: proof
(1) Let $B \in \mathsf{V}(A)$, and let $s, t \in T(X_n)$ with $s^A = t^A$. As Chapter 7 notes after @def:hsp-identity, this means $A \models s \approx t$. By @lem:hsp-identities-preserved, $B \models s \approx t$, and so $s^B = t^B$.

Conversely, assume the condition. Let $Y$ be a set of variables with a map $f$ of $Y$ onto $B$. The proof of @thm:hsp-birkhoff (1) builds such a set, with $|Y| = |B|$. Let $k \colon T(Y) \to B$ be the homomorphism that extends $f$ (@lem:hsp-term-universal). It is onto, since $f$ is onto. Let $P = A^{A^Y}$, the power of $A$ indexed by the set $A^Y$ of the maps $a \colon Y \to A$. For each such $a$, let $h_a \colon T(Y) \to A$ be the homomorphism that extends $a$. Define $\varphi \colon T(Y) \to P$ by $\varphi(t) = (h_a(t))_{a \in A^Y}$. The operations of $P$ act coordinatewise (@def:alc-product), and each $h_a$ is a homomorphism. So $\varphi$ is a homomorphism, and its image $S$ is a subalgebra of $P$.

Let $s, t \in T(Y)$ with $\varphi(s) = \varphi(t)$. Then $h_a(s) = h_a(t)$ for each $a$. Each homomorphism $T(Y) \to A$ is some $h_a$, by @lem:hsp-term-universal, so $A \models s \approx t$. Take a finite nonempty $Z \subseteq Y$ with $s, t \in T(Z)$, and a bijection $\rho \colon Z \to X_n$. By @lem:hsp-renaming, used for the inclusion of $Z$ into $Y$ and for $\rho$, we get $A \models \bar\rho(s) \approx \bar\rho(t)$. So $\bar\rho(s)^A = \bar\rho(t)^A$, and the condition gives $\bar\rho(s)^B = \bar\rho(t)^B$. By @lem:hsp-renaming again, $B \models s \approx t$, and so $k(s) = k(t)$.

Hence the rule $g(\varphi(t)) = k(t)$ defines a map $g$ of $S$ onto $B$. It is a homomorphism: for an $m$-ary symbol $F$ and $t_1, \dots, t_m \in T(Y)$,
$$ g\big(F^S(\varphi(t_1), \dots, \varphi(t_m))\big) = g\big(\varphi(F(t_1, \dots, t_m))\big) = k(F(t_1, \dots, t_m)) = F^B(k(t_1), \dots, k(t_m)) . $$
So $B \in \mathsf{HSP}(A) = \mathsf{V}(A)$.

Now let the condition hold, and let $\xi(t^A) = t^B$. The map $\xi$ keeps arities. The proof of @prop:cln-term-clone gives $x_i^A = p^n_i$ and $x_i^B = p^n_i$, so $\xi(p^n_i) = p^n_i$. Let $f = t^A$ with $t \in T(X_m)$, and $g_j = s_j^A$ with $s_j \in T(X_n)$. Let $\sigma \colon T(X_m) \to T(X_n)$ be the homomorphism with $\sigma(x_j) = s_j$. By @lem:cln-substitution for $A$ and for $B$,
$$ \xi(f(g_1, \dots, g_m)) = \xi(\sigma(t)^A) = \sigma(t)^B = t^B(s_1^B, \dots, s_m^B) = \xi(f)(\xi(g_1), \dots, \xi(g_m)) . $$
The image of $\xi$ is the set of all $t^B$, that is, $\operatorname{Clo}(B)$.

(2) The operation $F^B$ has the arity of $F$, by condition (1) of @def:cln-clone-hom. We show $t^B = \xi(t^A)$ by induction on $t \in T(X_n)$. For $t = x_i$, both sides are $p^n_i$. For $t = F(t_1, \dots, t_m)$, @eq:cln-term-step for $B$ and for $A$ gives
$$ t^B = F^B(t_1^B, \dots, t_m^B) = \xi(F^A)\big(\xi(t_1^A), \dots, \xi(t_m^A)\big) = \xi\big(F^A(t_1^A, \dots, t_m^A)\big) = \xi(t^A) . $$
So $s^A = t^A$ implies $s^B = \xi(s^A) = \xi(t^A) = t^B$, and $B \in \mathsf{V}(A)$ by (1).

(3) Let $B \in \mathsf{V}(A)$. The map of (1) is a clone homomorphism into $\operatorname{Clo}(B) \subseteq \mathcal{O}_B$. It sends the term operation $F^A$ of $F(x_1, \dots, x_m)$ to $F^B$. Conversely, given $\xi$, the algebra that (2) builds from $\xi$ is $B$ itself, so $B \in \mathsf{V}(A)$.
:::

The proof of @thm:hsp-birkhoff (1) uses the axiom of choice once, in @thm:hsp-free-universal (1). The proof above does not use that theorem. For one algebra $A$, the algebra $S$ takes the place of the free algebra, and it lies in $\mathsf{SP}(A)$ by its construction. So part (1) needs no axiom of choice. @fig:cln-clone-hom shows the map of part (1) on one term.

::: figure fig:cln-clone-hom {fig=a14-cln-clone-hom width=0.8}
The term $t = F(x_1, G(x_1, x_2))$, read in $A$ on the left and in $B$ on the right. The clone homomorphism $t^A \mapsto t^B$ of @thm:cln-birkhoff-clone keeps the tree and replaces $F^A$ and $G^A$ by $F^B$ and $G^B$.
:::

## Projection algebras

A *projection algebra* is an algebra with at least two elements whose basic operations are all projections. By @prop:cln-term-clone, the clone of a projection algebra $B$ is $\mathcal{J}_B$. Let $B$ be any set with $|B| \geq 2$. For $i \neq j$ there is an $a \in B^n$ with $a_i \neq a_j$, so the projections $p^n_i$ on $B$ differ for different pairs $(n, i)$. So the rule $p^n_i \mapsto p^n_i$ is a bijection $\mathcal{J}_B \to \mathcal{J}_{\{0, 1\}}$. By @eq:cln-assoc, the equation $p^m_j(p^n_{i_1}, \dots, p^n_{i_m}) = p^n_{i_j}$ holds on both sets. So this bijection and its inverse are clone homomorphisms.

::: corollary cor:cln-projection-algebra (Projection algebras in a variety) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch10Clones.lean"}
Let $A$ be an algebra. Then $\mathsf{V}(A)$ contains a projection algebra exactly when there is a clone homomorphism $\operatorname{Clo}(A) \to \mathcal{J}_{\{0, 1\}}$.
:::

::: proof
Let $B \in \mathsf{V}(A)$ be a projection algebra. By @thm:cln-birkhoff-clone (1), the map $t^A \mapsto t^B$ is a clone homomorphism onto $\operatorname{Clo}(B) = \mathcal{J}_B$. Follow it by the bijection $\mathcal{J}_B \to \mathcal{J}_{\{0, 1\}}$ above.

Conversely, let $\xi \colon \operatorname{Clo}(A) \to \mathcal{J}_{\{0, 1\}}$ be a clone homomorphism. By @thm:cln-birkhoff-clone (2), the set $\{0, 1\}$ with the operations $\xi(F^A)$ is an algebra in $\mathsf{V}(A)$. Its basic operations are projections, so it is a projection algebra.
:::

## Strong Mal'cev conditions

Let $U = (f_1, \dots, f_r; \Sigma)$ be a strong Mal'cev condition, with $f_j$ of arity $n_j$ and $\Sigma$ over $X_k$ (@def:mlc-condition). Let $C$ be a clone on $A$, and let $g = (g_1, \dots, g_r)$ with $g_j \in C^{(n_j)}$. For each term $s$ over $X_k$ in the symbols $f_j$, define $s[g] \in C^{(k)}$ by induction on $s$:
$$ x_i[g] = p^k_i, \qquad f_j(s_1, \dots, s_{n_j})[g] = g_j\big(s_1[g], \dots, s_{n_j}[g]\big) . $$ {#eq:cln-evaluate}
By @eq:cln-term-step, $s[g]$ is the term operation of $s$ in the algebra $(A, g_1, \dots, g_r)$. The clone $C$ *satisfies* $U$ when some such $g$ has $s[g] = s'[g]$ for each $s \approx s'$ in $\Sigma$.

::: proposition prop:cln-condition-preserved (Clone homomorphisms carry conditions) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch10Clones.lean"}
Let $U = (f_1, \dots, f_r; \Sigma)$ be a strong Mal'cev condition, with $\Sigma$ over $X_k$.

1. For an algebra $A$, the variety $\mathsf{V}(A)$ satisfies $U$ exactly when $\operatorname{Clo}(A)$ satisfies $U$.
2. Let $\xi \colon C \to D$ be a clone homomorphism. Then $\xi(s[g]) = s[\xi(g)]$ for each term $s$ over $X_k$ in the symbols $f_j$, where $\xi(g) = (\xi(g_1), \dots, \xi(g_r))$. So if $C$ satisfies $U$, then $D$ satisfies $U$.
3. Let $A$ and $B$ be algebras, possibly of different languages, with a clone homomorphism $\operatorname{Clo}(A) \to \operatorname{Clo}(B)$. If $\mathsf{V}(A)$ satisfies $U$, then $\mathsf{V}(B)$ satisfies $U$.
:::

::: proof
(1) Let $t_j \in T(X_{n_j})$ be terms of the language of $A$, and put $g_j = t_j^A$. Let $s^*$ be as in @def:mlc-condition. We show $(s^*)^A = s[g]$ by induction on $s$. For $s = x_i$, both sides are $p^k_i$. Let $s = f_j(s_1, \dots, s_{n_j})$. Then $s^* = \sigma(t_j)$, where $\sigma$ is the homomorphism with $\sigma(x_l) = s_l^*$. By @lem:cln-substitution and the hypothesis of the induction,
$$ (s^*)^A = t_j^A\big((s_1^*)^A, \dots, (s_{n_j}^*)^A\big) = g_j\big(s_1[g], \dots, s_{n_j}[g]\big) = s[g] . $$
By @prop:mlc-condition-satisfied with $\mathcal{K} = \{A\}$, $\mathsf{V}(A) \models s^* \approx s'^*$ exactly when $A \models s^* \approx s'^*$, that is, when $(s^*)^A = (s'^*)^A$. By @prop:cln-term-clone, each member of $\operatorname{Clo}(A)^{(n_j)}$ is $t_j^A$ for some $t_j \in T(X_{n_j})$. So terms $t_j$ witness $U$ for $\mathsf{V}(A)$ exactly when the operations $t_j^A$ witness $U$ for $\operatorname{Clo}(A)$.

(2) By induction on $s$. For $s = x_i$, condition (2) of @def:cln-clone-hom gives $\xi(p^k_i) = p^k_i$. For $s = f_j(s_1, \dots, s_{n_j})$, condition (3) and the hypothesis of the induction give
$$ \xi(s[g]) = \xi(g_j)\big(\xi(s_1[g]), \dots, \xi(s_{n_j}[g])\big) = \xi(g_j)\big(s_1[\xi(g)], \dots, s_{n_j}[\xi(g)]\big) = s[\xi(g)] . $$
If $g$ witnesses $U$ in $C$, then $s[\xi(g)] = \xi(s[g]) = \xi(s'[g]) = s'[\xi(g)]$ for each $s \approx s'$ in $\Sigma$. By condition (1), $\xi(g_j) \in D^{(n_j)}$, so $\xi(g)$ witnesses $U$ in $D$.

(3) This follows from (1) for $A$, then (2), then (1) for $B$.
:::

::: example ex:cln-malcev-carried (Mal'cev operations)
The Mal'cev terms of @def:mlc-malcev-term form the strong Mal'cev condition
$$ U = \big(p; \ \{ p(x_1, x_1, x_2) \approx x_2, \ p(x_1, x_2, x_2) \approx x_1 \}\big) . $$
By @eq:cln-evaluate, $p(x_1, x_1, x_2)[g]$ is the binary operation $(a, b) \mapsto g(a, a, b)$. So a clone satisfies $U$ exactly when it contains a Mal'cev operation, an $f$ with $f(a, a, b) = b$ and $f(a, b, b) = a$. By @prop:cln-condition-preserved (2), a clone homomorphism sends each Mal'cev operation to a Mal'cev operation. The term operation $x y^{-1} z$ of a group is a Mal'cev operation.
:::

## Idempotent algebras

::: definition def:cln-idempotent (Idempotent algebra) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch10Clones.lean"}
An operation $f \in \mathcal{O}_A^{(n)}$ is *idempotent* when $f(a, \dots, a) = a$ for each $a \in A$. An algebra is an **idempotent algebra** when each of its basic operations is idempotent.
:::

An operation $f$ is idempotent exactly when it preserves each unary relation $\{a\}$ with $a \in A$. Indeed, the only rows in $\{a\}$ are the tuple $(a)$, and $f$ sends $n$ such rows to $(f(a, \dots, a))$. So the idempotent operations form the clone $\operatorname{Pol} \{ \{a\} : a \in A \}$, by @prop:cln-pol-clone (1). If $A$ is an idempotent algebra, then this clone contains the basic operations of $A$. By @prop:cln-term-clone it contains $\operatorname{Clo}(A)$, so each term operation of $A$ is idempotent.

For each algebra $A$, the idempotent term operations form the clone $\operatorname{Clo}(A) \cap \operatorname{Pol} \{ \{a\} : a \in A \}$, an intersection of two clones. Taylor calls the algebra on $A$ whose operations are these the *idempotent reduct* of $A$ [@taylor1977, p. 499]. We write $A_0$ for it, with one operation symbol for each idempotent term operation of $A$. Then $A_0$ is an idempotent algebra, and its clone is the clone of the idempotent term operations of $A$, by @prop:cln-term-clone.

::: example ex:cln-idempotent (Idempotent or not)
A lattice is an idempotent algebra, since $a \wedge a = a = a \vee a$. A group $G$ with $|G| \geq 2$ is not idempotent: the operation $x y$ sends $(a, a)$ to $a^2$, and $a^2 \neq a$ when $a \neq 1$. The idempotent reduct of a group contains the Mal'cev operation $x y^{-1} z$ of @ex:cln-malcev-carried, since $a a^{-1} a = a$. Let an algebra with a constant symbol $c$ have at least two elements. It is not idempotent, since the unary operation $c'$ of @sec:cln-term-clones sends each element to $c^A$.
:::

::: check chk:cln-clone-homs

1. Let $B$ be a one-element algebra of the language of an algebra $A$. Does $B$ lie in $\mathsf{V}(A)$? Describe the clone homomorphism that @thm:cln-birkhoff-clone (1) gives.
2. Is the lattice $(\{0, 1\}, \wedge, \vee)$ an idempotent algebra?
3. Is $(\{0, 1\}, \wedge, c_0)$ an idempotent algebra, where $c_0$ is the unary constant $0$? Which of its term operations are idempotent?
:::
