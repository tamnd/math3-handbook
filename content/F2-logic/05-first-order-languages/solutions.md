---
title: Solutions
---

## Check yourself

::: answer chk:fol-terms
1. The Polish form is $\cdot S + x S S 0 + y 0$. Its weight is $-1 + 0 - 1 + 1 + 0 + 0 + 1 - 1 + 1 + 1 = 1$, as for each term.
2. $+ + x y z$ is the term $(x + y) + z$. $+ x + y$ has weight $0$ and is not a term: the inner $+$ lacks its second argument. $S S S 0$ is the term $S(S(S(0)))$. $\cdot 0$ has weight $0$ and is not a term.
3. The weight is $k \cdot (1 - 2) + V = 1$, where $V$ is the number of occurrences of variables. So $V = k + 1$.
:::

::: answer chk:fol-formulas
1. The official form is $\forall x \, (R x c \to \exists y \, \neg R f y x)$. Its subformulas are the formula itself, $(R x c \to \exists y \, \neg R f y x)$, $R x c$, $\exists y \, \neg R f y x$, $\neg R f y x$ and $R f y x$.
2. In $\exists x \, (x < y)$ both occurrences of $x$ are bound and $y$ is free. In $\forall y \, (y < x)$ both occurrences of $y$ are bound and $x$ is free. So $\operatorname{FV} = \{x, y\}$.
3. $\forall x \, (x = x)$, $\exists y \, \forall x \, (x = y)$ and $0 < S(0)$ are sentences. $\forall x \, (x = y)$ has the free variable $y$.
:::

::: answer chk:fol-structures
1. $f^{\mathfrak{A}}(f^{\mathfrak{A}}(0)) = f^{\mathfrak{A}}(1) = 2$. The pairs $(1, 2)$ and $(2, 2)$ are in $R^{\mathfrak{A}}$, so $b = 1$ and $b = 2$.
2. A structure is a relation on $\{0, 1, 2\}$, so there are $2^9 = 512$. The strict total orders are $3! = 6$ of them, one for each order of the three elements.
3. No: the universe of a structure is not empty, and $c$ needs an element. With one element $0$, the choices are $c = 0$, $f(0) = 0$, and $R = \varnothing$ or $R = \{(0, 0)\}$: two structures.
:::

::: answer chk:fol-satisfaction
1. $\exists x \, R(x, x)$ is true, with $x = 2$. The second sentence is true: $1$ has the arrow from $0$, $2$ from $1$, and $3$ from $0$.
2. Both are true. No two vertices have edges in both directions, and $d$ has no incoming edge.
3. $\exists y \, (x < y)[s]$ is true, with $y = 2$; clause 7 replaces $s(y)$, so the value $0$ is never used. $(x < y)[s]$ says $1 < 0$, which is false; here $s(y)$ is used.
:::

::: answer chk:fol-models
1. Take the universe $\{0, 1\}$ and $R$ the equality relation $\{(0, 0), (1, 1)\}$. Each $x$ has $y = x$, but no $y$ has $R(0, y)$ and $R(1, y)$.
2. It is valid. If some $a$ fails $R$, take $x = a$: then $R(x)$ is false and the implication is true. If no element fails $R$, then $\forall y \, R(y)$ is true, and each $x$ works; there is one, since the universe is not empty.
3. $\forall x \, \forall y \, \forall z \, ((x = y \vee x = z) \vee y = z)$, which is logically equivalent to $\neg \lambda_3$.
:::

::: answer chk:fol-substitution
1. The free $y$ is the one in $R(x, y)$, so the result is $\forall x \, R(x, f(x)) \wedge \exists y \, R(y, x)$. The term $f(x)$ is not substitutable: the free $y$ is in the scope of $\forall x$, and $x$ is a variable of $f(x)$. The result says something else than intended.
2. No. The free $x$ in $R(z, x)$ is in the scope of $\exists z$, and $z$ is a variable of $f(z)$.
3. Take $\varphi = R(x)$ and $t = c$. The formula $\exists x \, R(x) \to R(c)$ fails in the structure $\{0, 1\}$ with $R = \{1\}$ and $c = 0$.
:::

::: answer chk:fol-isomorphism
1. Only the identity. An isomorphism keeps the sentence "$x$ is the least element" and its value at each element, so it maps $0$ to $0$. Then it maps $\{1, 2\}$ to itself and keeps the order, so it fixes $1$ and $2$.
2. $\forall x \, \exists y \, (x < y)$ is true in $(\mathbb{N}, <)$ and false in the order on four elements. $\exists x \, \forall y \, \neg (x < y)$, "there is a greatest element", is the other way round.
3. Rename the second $x$ to $y$: $\exists x \, R(x) \to \exists y \, S(y)$. Pulling out $\exists x$ first gives $\forall x \, \exists y \, (R(x) \to S(y))$. Pulling out $\exists y$ first gives $\exists y \, \forall x \, (R(x) \to S(y))$.
:::

## Exercises

::: solution exr:fol-terms-formulas
1. A term: $S(x) + y \cdot 0$.
2. Neither. Its weight is $0 - 1 + 1 = 0$, so it is no term, and it has no relation symbol.
3. A formula: $S(0) < x + y$.
4. Neither: $=$ needs two terms, and only $x$ follows it.
5. A formula: $\exists x \, (x < y \to \forall y \, (x = y))$.
6. Neither: $0$ is a constant symbol, and a quantifier needs a variable.
7. A formula: $\neg (x \cdot x = S(0))$.
:::

::: solution exr:fol-free-variables
1. $\{y\}$: the $y$ in $R(x, y)$ is free, and the other $y$ is bound by $\exists y$.
2. $\{x\}$: the $x$ in $R(x, c)$ is outside the scope of $\exists x$.
3. $\varnothing$, so it is a sentence.
4. $\{x, z\}$: $x$ is free in the first part, and $z$ is free in the second part.

The formula of part 2 is an example: $x$ is free in $R(x, c)$ and bound in $\exists x \, R(x, x)$.
:::

::: solution exr:fol-evaluate-four
1. True: $f(c) = 1$, and $f(f(f(f(0)))) = f(f(f(1))) = f(f(2)) = f(3) = 1$.
2. True, with $y = f(x)$: the pairs $(0, 1)$, $(1, 2)$, $(2, 3)$ and $(3, 1)$ are in $R^{\mathfrak{A}}$.
3. False: $(0, 1)$ and $(1, 2)$ are in $R^{\mathfrak{A}}$, and $(0, 2)$ is not.
4. False: no pair $(b, 0)$ is in $R^{\mathfrak{A}}$.
5. False at $x = d$, $y = a$, $z = b$: the edges $(d, a)$ and $(a, b)$ exist, and $(b, d)$ does not.
6. False: the edges are $(a, b)$, $(b, c)$, $(c, a)$ and $(d, a)$, and none has its reverse.
7. True: each vertex has an outgoing edge.
:::

::: solution exr:fol-evaluate-z5
1. True in both, with $y = -x$.
2. True in $\mathbb{Z}_5$: $1 \cdot 1 = 2 \cdot 3 = 4 \cdot 4 = 1$. False in $\mathbb{Z}_6$ at $x = 2$, since $2y$ is even modulo $6$.
3. True in $\mathbb{Z}_5$, since $5$ is prime (F1, Chapter 9). False in $\mathbb{Z}_6$: $2 \cdot 3 = 0$.
4. True in both, with $x = 2$: $2 \cdot 2 = 4$.
5. True in $\mathbb{Z}_5$. False in $\mathbb{Z}_6$ at $x = 1$.
6. False in both. The squares are $0, 1, 4$ modulo $5$ and $0, 1, 3, 4$ modulo $6$, so $x = 2$ has no square root.
:::

::: solution exr:fol-count-structures
1. $2 \cdot 2^2 \cdot 2^4 = 128$: two choices for $c$, four functions for $f$, sixteen relations for $R$.
2. There are $n$ choices for the constant and $n^{n^2}$ functions $A^2 \to A$, so $n \cdot n^{n^2}$ structures; for $n = 2$ this is $2 \cdot 2^4 = 32$.
3. The models are the symmetric relations. A symmetric relation is fixed by its three pairs $(a, a)$ and its three sets $\{a, b\}$ with $a \neq b$, so there are $2^6 = 64$.
:::

::: solution exr:fol-write-sentences
1. $\exists x \, \exists y \, \exists z \, (((\neg (x = y) \wedge \neg (x = z)) \wedge \neg (y = z)) \wedge \forall w \, ((w = x \vee w = y) \vee w = z))$.
2. The conjunction of $\forall x \, \neg (x < x)$, $\forall x \, \forall y \, \forall z \, ((x < y \wedge y < z) \to x < z)$, $\forall x \, \forall y \, ((x < y \vee x = y) \vee y < x)$, $\exists x \, \forall y \, (x = y \vee x < y)$ and $\forall x \, \exists y \, (x < y)$.
3. $\forall x \, \exists y \, (y \cdot y = x)$; and $\forall x \, (\neg (x = 0) \to \exists y \, \exists z \, (((\neg (y = z) \wedge y \cdot y = x) \wedge z \cdot z = x) \wedge \forall w \, (w \cdot w = x \to (w = y \vee w = z))))$. Both are false in $\mathbb{Z}_5$, since $2$ has no square root there.
4. $\exists x \, \exists y \, (E(x, y) \wedge \forall z \, (E(x, z) \to z = y))$.
5. $\forall x \, \exists y \, (f(y) = x) \wedge \forall x \, \forall y \, (f(x) = f(y) \to x = y)$.
:::

::: solution exr:fol-coincidence-terms
1. If $t$ is a variable $x$, then $x \in \operatorname{var}(t)$, so $s_1(x) = s_2(x)$. If $t$ is a constant symbol, both values are $c^{\mathfrak{A}}$. If $t = f(t_1, \dots, t_n)$, then $s_1$ and $s_2$ agree on each $\operatorname{var}(t_i) \subseteq \operatorname{var}(t)$, so the values of the $t_i$ agree by the induction hypothesis, and so do the values of $t$, by clause 3 of @prop:fol-term-value.
2. In $(\mathbb{N}, <)$ take $\varphi = x < y$, with $s_1(y) = s_2(y) = 3$, $s_1(x) = 0$ and $s_2(x) = 5$, and the two assignments equal elsewhere.
3. The definition says that $\sigma$ is true when each assignment satisfies it. By @thm:fol-coincidence, either all assignments satisfy $\sigma$ or none does, so "false" means "no assignment satisfies $\sigma$", and $\mathfrak{A} \models \neg \sigma$ holds exactly when $\sigma$ is not true.
:::

::: solution exr:fol-countermodel
1. Universe $\{0, 1\}$, $R = \{0\}$, $S = \{1\}$.
2. The same structure.
3. Universe $\{0, 1\}$, $R = \{(0, 1), (1, 0)\}$.
4. $(\mathbb{N}, <)$: each $n$ has $n + 1$, the order is transitive, and no $n < n$.

Now let $\mathfrak{A}$ be finite and satisfy the hypothesis. Pick $a_0 \in A$, and then $a_{k + 1}$ with $(a_k, a_{k + 1}) \in R^{\mathfrak{A}}$ for each $k$. By transitivity, $(a_i, a_j) \in R^{\mathfrak{A}}$ for all $i < j$. Since $A$ is finite, $a_i = a_j$ for some $i < j$, and then $(a_i, a_i) \in R^{\mathfrak{A}}$.
:::

::: solution exr:fol-z-q-addition
1. $\forall x \, \exists y \, (y + y = x)$. It is true in $\mathbb{Q}$ with $y = x/2$, and false in $\mathbb{Z}$ at $x = 1$. By @thm:fol-isomorphism-invariance the structures are not isomorphic.
2. $\forall x \, ((((x + x) + x) + x) + x = 0)$.
3. The map $n \mapsto 2n$ is a bijection from $\mathbb{Z}$ to $2\mathbb{Z}$, it maps $0$ to $0$, and $2(m + n) = 2m + 2n$. So it is an isomorphism, and @thm:fol-isomorphism-invariance gives the claim.
:::

::: solution exr:fol-valid-or-not
1. Valid: a witness $a$ for $R(x) \wedge S(x)$ is a witness for both $\exists x \, R(x)$ and $\exists x \, S(x)$.
2. Valid: a witness $a$ for $R$ satisfies $R(a) \to S(a)$, so $S(a)$.
3. Not valid. Universe $\{0, 1\}$, $R = \{0\}$, $S = \varnothing$. Then $\forall x \, R(x)$ is false, so the hypothesis holds, and $R(0) \to S(0)$ is false.
4. Valid. Suppose some $b$ satisfies $\forall x \, (R(x, b) \leftrightarrow \neg R(x, x))$. Take $x = b$: then $R(b, b) \leftrightarrow \neg R(b, b)$, which no truth value satisfies. This is the argument of @thm:russell, with $R(x, y)$ for "$x \in y$".
5. Valid: if each element equals $c^{\mathfrak{A}}$, then the universe is $\{c^{\mathfrak{A}}\}$, and any two elements are equal.
6. Not valid: it is false in each structure with one element.
:::

::: solution exr:fol-count-models
The program gives $1, 3, 19, 219$ partial orders and $1, 2, 5, 15$ equivalence relations for $n = 1, 2, 3, 4$. By F1, Chapter 6, an equivalence relation on a set is the same as a partition of the set into its classes (@def:partition). So the second list counts the partitions of a set of $n$ elements. For $n = 3$ these are: one class, three ways to split off one element, and three classes; $1 + 3 + 1 = 5$.

For $n = 4$ the program tests $2^{16} = 65\,536$ relations, each with $n^3 = 64$ cases for the transitivity axiom at most; this takes a fraction of a second. For $n = 5$ there are $2^{25}$ relations, $512$ times as many, and each test costs about twice as much. Skipping the relations that fail an axiom early, such as reflexivity, cuts the search.
:::

::: solution exr:fol-simultaneous-substitution
1. For terms, $x_i[\bar t / \bar x] = t_i$, a variable not among the $x_i$ and a constant symbol stay the same, and $f(u_1, \dots, u_k)[\bar t / \bar x] = f(u_1[\bar t / \bar x], \dots, u_k[\bar t / \bar x])$. For formulas, substitute in the terms of an atomic formula, pass through the connectives, and set $(Q y \, \psi)[\bar t / \bar x] = Q y \, \psi[\bar t' / \bar x']$, where $\bar t' / \bar x'$ is the list with the pair $t_i / x_i$ removed when $x_i = y$.
2. $R(x, y)[y/x, x/y]$ replaces $x$ by $y$ and $y$ by $x$ at once, giving $R(y, x)$. One at a time, $R(x, y)[y/x] = R(y, y)$, and then $R(y, y)[x/y] = R(x, x)$.
3. Call $\bar t$ substitutable for $\bar x$ in $\varphi$ when, for each $i$, no free occurrence of $x_i$ in $\varphi$ lies in the scope of a quantifier on a variable of $t_i$. The proof is the proof of @thm:fol-substitution. For terms, $(u[\bar t / \bar x])^{\mathfrak{A}}[s] = u^{\mathfrak{A}}[s']$ by induction on $u$. In the quantifier case $Q y \, \psi$, drop the pairs with $x_i = y$ or $x_i \notin \operatorname{FV}(Q y \, \psi)$; by @thm:fol-coincidence this changes neither side. For each pair that is left, $y \notin \operatorname{var}(t_i)$, so $t_i$ has the same value under $s(y \mid a)$ and under $s$, and $y \neq x_i$, so $(s(y \mid a))' = s'(y \mid a)$. The induction hypothesis for $\psi$ under $s(y \mid a)$ then gives the claim for each $a$.
:::

::: solution exr:fol-homomorphism-positive
1. First, $h(t^{\mathfrak{A}}[s]) = t^{\mathfrak{B}}[h \circ s]$ as in the proof of @thm:fol-isomorphism-invariance. For $R(t_1, \dots, t_n)$ use the one direction of clause 3. For $t_1 = t_2$: if the values in $\mathfrak{A}$ are equal, so are their images under $h$. For $\wedge$ and $\vee$ use the induction hypothesis. For $\exists x \, \psi$: a witness $a$ in $\mathfrak{A}$ gives the witness $h(a)$ in $\mathfrak{B}$, since $h \circ (s(x \mid a)) = (h \circ s)(x \mid h(a))$. For $\forall x \, \psi$: each $b \in B$ is $h(a)$ for some $a$, and $\psi$ holds in $\mathfrak{A}$ under $s(x \mid a)$, so in $\mathfrak{B}$ under $(h \circ s)(x \mid b)$.
2. Let $A = B = \{0, 1\}$, $R^{\mathfrak{A}} = \varnothing$, $R^{\mathfrak{B}} = \{(0, 0)\}$, and $h$ the identity. Then $\forall x \, \neg R(x, x)$ is true in $\mathfrak{A}$ and false in $\mathfrak{B}$.
3. Surjectivity is used only in the case $\forall$. Injectivity is not used: the case $=$ needs only that equal elements have equal images.
:::

::: solution exr:fol-prenex-forms
1. Rename to $(\forall x \, R(x) \wedge \exists y \, S(y)) \to \exists z \, (R(z) \wedge S(z))$. The hypothesis is equivalent to $\forall x \, \exists y \, (R(x) \wedge S(y))$. Part 3 of @lem:fol-prenex-rules moves its quantifiers out switched, and part 4 moves $\exists z$ out: $\exists x \, \forall y \, \exists z \, ((R(x) \wedge S(y)) \to (R(z) \wedge S(z)))$.
2. $\neg \forall x \, \exists y \, (R(x) \to S(x, y))$, then $\exists x \, \forall y \, \neg (R(x) \to S(x, y))$.
3. Write it as $(\exists x \, R(x) \to \exists y \, S(y)) \wedge (\exists y \, S(y) \to \exists x \, R(x))$, and rename the second part to $\exists u \, S(u) \to \exists w \, R(w)$. The parts become $\forall x \, \exists y \, (R(x) \to S(y))$ and $\forall u \, \exists w \, (S(u) \to R(w))$, and the conjunction is $\forall x \, \exists y \, \forall u \, \exists w \, ((R(x) \to S(y)) \wedge (S(u) \to R(w)))$, with four quantifiers. The two quantifiers of the original became four, because $\leftrightarrow$ uses each part twice.
4. Universe $\{0, 1\}$, $R = \{0\}$, $S = \{1\}$: $\forall x \, (R(x) \vee S(x))$ is true and $\forall x \, R(x) \vee \forall x \, S(x)$ is false. The proof of @thm:fol-prenex renames the bound variables of the two parts apart first, and gets $\forall x \, R(x) \vee \forall y \, S(y)$, equivalent to $\forall x \, \forall y \, (R(x) \vee S(y))$.
:::

::: solution exr:fol-relations-three
1. If $\pi(E) = E$ and $(a, b) \in E$, then $(\pi(a), \pi(b)) \in E$, and so on along the orbit of $(a, b)$. So $E$ is a union of orbits, and each union of orbits works. With $k$ orbits there are $2^k$ such relations. The identity has $9$ orbits on the $9$ pairs: $512$ relations. A transposition, say of $0$ and $1$, has the orbits $\{(0, 0), (1, 1)\}$, $\{(0, 1), (1, 0)\}$, $\{(0, 2), (1, 2)\}$, $\{(2, 0), (2, 1)\}$ and $\{(2, 2)\}$: $2^5 = 32$. A cycle of length $3$ has three orbits of size $3$: $2^3 = 8$.
2. $(512 + 3 \cdot 32 + 2 \cdot 8)/6 = 624/6 = 104$.
3. On $\{0, 1\}$: the identity fixes $16$ relations, and the transposition fixes $2^2 = 4$, so there are $(16 + 4)/2 = 10$ classes. By the loops, the classes are these. With no loop, there is no edge, one edge or both edges between $0$ and $1$ (3 classes). With two loops, the same holds (3 classes). With one loop, there is no edge, both edges, an edge out of the looped element, or an edge into it (4 classes).
:::

::: solution exr:fol-universal-substructure
1. Let $\sigma = \forall x_1 \cdots \forall x_n \, \theta$ be true in $\mathfrak{B}$, and let $s$ be an assignment for $\mathfrak{A}$. Then $s$ is an assignment for $\mathfrak{B}$, so $\mathfrak{B} \models \theta[s]$, and $\mathfrak{A} \models \theta[s]$ by @prop:fol-substructure-qf. Since $s$ was arbitrary, $\mathfrak{A} \models \sigma$.
2. Witnesses $a_1, \dots, a_n \in A$ for $\theta$ in $\mathfrak{A}$ are elements of $B$, and $\theta$ holds for them in $\mathfrak{B}$ by @prop:fol-substructure-qf.
3. The three axioms of a strict total order are universal. A nonempty subset with the order cut down to it is a substructure, by @def:fol-substructure, so part 1 applies.
4. Suppose $\delta$ were equivalent to a universal sentence $\sigma$. Then $(\mathbb{Q}, <) \models \sigma$, so $(\mathbb{Z}, <) \models \sigma$ by part 1, so $(\mathbb{Z}, <) \models \delta$. This is false.
:::

::: solution exr:fol-tarski-sequences
1. The inverse map sends a sequence $(a_0, a_1, \dots)$ to the assignment $v_i \mapsto a_i$.
2. A sequence $\bar a$ satisfies $\forall v_i \, \varphi$ when each sequence $\bar b$ with $b_j = a_j$ for all $j \neq i$ satisfies $\varphi$; and it satisfies $\exists v_i \, \varphi$ when some such $\bar b$ does. Under the bijection of part 1, these $\bar b$ are the assignments $s(v_i \mid b)$, so the clauses are clauses 6 and 7.
3. This is @thm:fol-coincidence, moved by the bijection of part 1.
4. The clause for $\forall x \, \varphi$ needs to know, for each element $a$, whether $\varphi$ holds when $x$ means $a$. If $\varphi$ has $x$ free, it is not a sentence and has no truth value of its own. So a recursion must define something for all formulas, and satisfaction is that thing; truth is then the special case of sentences.
:::

::: solution exr:fol-many-sorted
1. Apply the translation in each step of a recursion on formulas; atomic formulas stay as they are.
2. Let $A^* = \bigcup_i A_i$ and $S_i^{\mathfrak{A}^*} = A_i$. Interpret each relation and constant symbol as in $\mathfrak{A}$. For a function symbol $f$ with arguments of sorts $i_1, \dots, i_n$ and values of sort $j$, let $f^{\mathfrak{A}^*}(\bar b) = f^{\mathfrak{A}}(\bar b)$ when $b_k \in A_{i_k}$ for each $k$, and a fixed element of $A_j$ otherwise. The choice does not matter for the translated formulas.
3. Prove, by induction on $\varphi$, that $\mathfrak{A} \models \varphi[s]$ if and only if $\mathfrak{A}^* \models \varphi^*[s]$ for each assignment $s$ that maps the variables of sort $i$ into $A_i$. The atomic case holds because the terms have the same values. In the quantifier case, $\forall x \, (S_i(x) \to \psi^*)$ holds in $\mathfrak{A}^*$ exactly when $\psi^*$ holds for each value of $x$ in $A_i$, and each such assignment is again of the right kind.
4. For each sort $i$: $\exists x \, S_i(x)$. For two sorts $i \neq j$: $\forall x \, \neg (S_i(x) \wedge S_j(x))$. With finitely many sorts: $\forall x \, (S_1(x) \vee \dots \vee S_m(x))$. For each constant symbol $c$ of sort $i$: $S_i(c)$. For each $f$ as in part 2: $\forall x_1 \cdots \forall x_n \, ((S_{i_1}(x_1) \wedge \dots \wedge S_{i_n}(x_n)) \to S_j(f(x_1, \dots, x_n)))$. A model of these sentences, cut down to the sets $S_i$, is a many-sorted structure $\mathfrak{A}$, and the model agrees with $\mathfrak{A}^*$ up to the values of $f$ outside its sorts.
:::
