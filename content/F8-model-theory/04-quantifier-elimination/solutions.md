---
title: Solutions
---

## Check yourself

::: answer chk:qelm-opening
1. The first shadow is the set of all $y \neq 0$. The second is $-1 \leq y \wedge y \leq 1$, or $y^2 \leq 1$.
2. The discriminant $9 - 4c$ must be the square of a rational number, and it is an odd integer. For $-10 \leq c \leq 2$ it runs through $1, 5, \dots, 49$, and the squares there are $1, 9, 25, 49$. They give $c = 2, 0, -4, -10$. For $c > 2$ it is negative.
3. For all pairs except $(1, 1)$. The values $x = 0$ and $x = 1$ give $c$ and $1 + b + c$, and both are not $0$ only for $b = c = 1$. The formula comes from completing the square. This divides by $2$, and $2 = 0$ in this field.
:::

::: answer chk:qelm-meaning
1. No. The quantifier-free sentence $c = d$ is true in some models and false in others. A structure with $c = d$ does not embed in a model with $c \neq d$, and @prop:qelm-complete does not apply.
2. The formula is equivalent to $\neg \exists y \, (y < a \wedge \neg y < b)$. There is a $y$ with $b \leq y < a$ if and only if $b < a$. So the result is $\neg b < a$.
3. Not always, since $\mathfrak{A}$ need not be a model of $T$. For example, a finite subset of an infinite set is not an elementary substructure. If $\mathfrak{A}$ is a model of $T$, the answer is yes by @prop:qelm-elementary.
:::

::: answer chk:qelm-test
1. Take $0 < x \wedge x < 2$ with the parameters $0$ and $2$. In $\mathfrak{N}$ the points $0$ and $2$ are neighbors, so there is no solution. In $\mathfrak{M}$ the point $1$ is a solution.
2. In the use of condition 2 for $\mathfrak{M}$ and $\mathfrak{N}$. This condition speaks about models of $T$ only, and so $T$ belongs to the set of sentences that gets a model.
3. Because $\exists x$ passes through a disjunction: $\exists x \, (\varphi_1 \vee \varphi_2)$ is equivalent to $\exists x \, \varphi_1 \vee \exists x \, \varphi_2$. Each quantifier-free formula is equivalent to a disjunction of conjunctions of literals, as in @lem:dfn-qe-one.
:::

::: answer chk:qelm-model-complete
1. No. The order $[0, 2]$ is isomorphic to $[0, 1]$, so it is a model of the same theory, and $[0, 1] \subseteq [0, 2]$. The point $1$ is the last one in $[0, 1]$, but not in $[0, 2]$. So the substructure is not elementary.
2. Let $\mathfrak{N} \supseteq \mathfrak{M}$ be a model of $T$. Then $\mathfrak{M} \preccurlyeq \mathfrak{N}$, so each formula with parameters in $M$ that is true in $\mathfrak{N}$ is true in $\mathfrak{M}$. This holds for primitive formulas in particular.
3. No. The formula $\exists y \, (y + y = 1)$ is true in $\mathbb{Q}$ and false in $\mathbb{Z}$.
:::

::: answer chk:qelm-examples
1. $3a < 2b$. The condition says $3a < 6x < 2b$. If $3a < 2b$, take $y$ halfway between them, and $x$ with $6x = y$.
2. The group $0$ satisfies all other axioms, but $\exists x \, \neg x = 0$ is false in it. So the theory would not be complete. The test fails too: $0$ is a common substructure of $0$ and $\mathbb{Q}$, and $0 < x$ has a solution only in $\mathbb{Q}$.
3. For example the set of all $g > 0$. No line is definable. By @cor:qelm-doag-line an infinite definable set contains all points between $g$ and $h$ for some $g < h$. Among them are two points with the same first coordinate, close to $g$. So only the lines with a constant first coordinate remain. Such a line has upper bounds in the group, but no least one. A nonempty finite union of intervals and points that has an upper bound has a least one.
:::

::: answer chk:qelm-presburger
1. We need a multiple of $6$ strictly between $15$ and $2b$. The first one is $18$, so $2b > 18$, and the least integer is $b = 10$. The solution is $x = 3$.
2. $B$ is empty and $\Delta = 2$. The formula $\varphi_{-\infty}(r)$ is $\neg \bot \wedge D_2(r)$. It is true for $r = 2$, so the result is $\neg \bot$.
3. Axioms 1 and 2 are true: there is nothing between $(0, 0)$ and $(0, 1)$. Axiom 3 is false for $n = 2$, since none of $(1, 0)$ and $(1, 0) - (0, 1)$ is twice an element. In $\mathbb{Q} \times \mathbb{Z}$ the first coordinate can always be divided, so all three axioms are true. With $D_n$ as in axiom 4 it is a model of $T_{\mathbb{Z}}$.
:::

::: answer chk:qelm-existentially-closed
1. Suppose that the order is finite. It has a last point $a$ (an order is not empty). In a larger order there is a point above $a$, so $\exists y \, (a < y)$ is true there and false in the given order.
2. All models of $T$, by @thm:qelm-robinson-test or by the second question of @chk:qelm-model-complete.
3. The spaces with exactly $8$ elements. Such a space has no larger model of the theory. A smaller space $V$ lies in a space with $8$ elements, and the formula that says that some $y$ is different from all elements of $V$ is true there and false in $V$.
:::

::: answer chk:qelm-companions
1. The theory of dense linear orders with the first element $c$ and without a last element. It eliminates quantifiers in this language (@exr:qelm-first-element), so it is model complete. Each linear order $L$ with first element $c$ lies in the part $\{z \geq (c, 0)\}$ of $L \times \mathbb{Q}$ by $m \mapsto (m, 0)$.
2. $T$ itself. It is model complete, and each model lies in itself.
3. No. An infinite set is not a subset of a set with at most $5$ elements. The companion of that theory is the theory of sets with exactly $5$ elements.
:::

::: answer chk:qelm-computing
1. $l = 2$. With $x$ for $2x$ the formula is $y < x \wedge x < z \wedge D_2(x)$. So $\Delta = 2$ and $B = \{y\}$, and $\varphi_{-\infty}$ is $\bot$. The result is $(y + 1 < z \wedge D_2(y + 1)) \vee (y + 2 < z \wedge D_2(y + 2))$. The parts $y < y + r$ are true and can be left out.
2. For example $x < y$, or $x < y \wedge D_3(x)$. There is no lower bound, but there are solutions.
3. Yes. The map $x \mapsto -x$ exchanges both kinds of bounds. Then the test points are $t - r$ for the terms $t$ in the parts $x < t$, and a formula $\varphi_{+\infty}$ is needed. It is good to take the side with fewer bounds.
:::

## Exercises

::: solution exr:qelm-between
1. The result is $b < a$. If $x$ is a solution, then $b < x < a$, so $b < a$. If $b < a$, there is a point between them, since the order is dense.
2. The result is $c < a \wedge c < b$. A solution $x$ has $c < x < a$ and $c < x < b$. Conversely let $c < a$ and $c < b$, and let $e$ be the smaller one of $a$ and $b$. By density there are infinitely many points between $c$ and $e$. One of them is different from $d$.
:::

::: solution exr:qelm-two-points
1. An infinite set always has a third point, so the result is $\neg \bot$.
2. In a set with two elements there is a point different from $a$ and $b$ if and only if $a = b$. So the result is $a = b$.
:::

::: solution exr:qelm-binary-space
$T_K$ eliminates quantifiers, so a set that is definable over $\{v\}$ has a quantifier-free definition with the parameter $v$. The terms in $x$ and $v$ are $0$, $v$, $x$ and $x + v$, up to equivalence. An equation between two of them is always true, always false, or equivalent to $x = 0$ or $x = v$, or it is $v = 0$, which does not contain $x$.

If $v \neq 0$, the definable sets are the unions of the three sets $\{0\}$, $\{v\}$ and $V \setminus \{0, v\}$. This makes $8$ sets. If $v = 0$, they are the unions of $\{0\}$ and $V \setminus \{0\}$, which makes $4$: $\emptyset$, $\{0\}$, $V \setminus \{0\}$ and $V$.
:::

::: solution exr:qelm-three-x
There is a solution if and only if the first multiple of $3$ after $a$ is less than $b$. If $D_3(a)$, this multiple is $a + 3$. If $a \equiv 1 \pmod 3$, it is $a + 2$, and if $a \equiv 2 \pmod 3$, it is $a + 1$. So the result is
$$ (a + 3 < b \wedge D_3(a)) \vee (a + 2 < b \wedge D_3(a + 2)) \vee (a + 1 < b \wedge D_3(a + 1)) . $$
For $b > a + 3$ there is always a solution.
:::

::: solution exr:qelm-integer-order
1. The pairs $(0, 1)$ and $(0, 2)$ satisfy the same atomic formulas $x < y$, $y < x$, $x = y$, $x < x$ and so on. So they satisfy the same quantifier-free formulas. But $\exists z \, (x < z \wedge z < y)$ is true for the second pair only.
2. Let $T$ be this theory. In its models $S$ is a bijection that respects the order in both directions, $S^{-1}$ is its inverse, and $S(x)$ is the next point after $x$. By @lem:dfn-qe-one we remove $\exists x$ from a conjunction of literals. Each term is $S^k(y)$ with $k \in \mathbb{Z}$, and $S^k(x) < t$ is equivalent to $x < S^{-k}(t)$. An atomic formula with $x$ on both sides, $S^k(x) < S^j(x)$ or $S^k(x) = S^j(x)$, is always true or always false. So each other literal compares $x$ with a term $t$ without $x$. Replace $\neg x < t$ by $x = t \vee t < x$, $\neg t < x$ by $x = t \vee x < t$ and $\neg x = t$ by $x < t \vee t < x$, and distribute. If a conjunction contains $x = t$, put $t$ in the place of $x$. In the others there remains $\bigwedge t_i < x \wedge \bigwedge x < u_j$ with literals without $x$. If there are no $t_i$ or no $u_j$, there is a solution, because no model has a first or a last point. Otherwise the least candidate is $S(t)$ for the largest $t = t_i$. So $\exists x$ is equivalent to the conjunction of all $S(t_i) < u_j$.
:::

::: solution exr:qelm-first-element
Take the model $\{q \in \mathbb{Q} : q \geq 0\}$. The points $0$ and $1$ satisfy the same quantifier-free formulas in one variable $x$, since $x = x$ is true and $x < x$ is false for both. But $\exists y \, (y < x)$ is true for $1$ and false for $0$. So $T$ does not eliminate quantifiers.

Add a constant $c$ for the first element. By @lem:dfn-qe-one remove $\exists x$ from a conjunction of literals. As in the last solution we may assume that it is $\bigwedge t_i < x \wedge \bigwedge x < u_j$ and literals without $x$, where $c$ can be one of the terms. If there is at least one $t_i$, then $\exists x$ is equivalent to the conjunction of all $t_i < u_j$, by density and since there is no last element. If there is no $t_i$, the best candidate is $x = c$, and the result is the conjunction of all $c < u_j$.
:::

::: solution exr:qelm-divisible
*Elimination.* Let $G$ be a model. For $g \in G$ and $n \geq 1$ there is exactly one $h$ with $nh = g$, because $G$ is torsion-free. So $G$ is a vector space over $\mathbb{Q}$ in exactly one way, with $\frac{m}{n} g = m h$. It is infinite, since it is not $0$. So the models of $T$ and those of $T_{\mathbb{Q}}$ are the same groups. Let $\varphi$ be a formula of $\{+, -, 0\}$. By @thm:qelm-examples it is equivalent modulo $T_{\mathbb{Q}}$ to a quantifier-free formula $\theta$ of $\mathcal{L}_{\mathbb{Q}}$. Each atomic formula of $\theta$ says that a sum of terms $\lambda_i x_i$ is $0$. Multiply it by a common denominator of the $\lambda_i$. The result is an equation with integer coefficients, which is a formula of $\{+, -, 0\}$.

*Companion.* $T$ is model complete by @prop:qelm-elementary, and each model of $T$ is a torsion-free abelian group. Now let $A$ be a torsion-free abelian group. On the pairs $(a, n)$ with $a \in A$ and $n \geq 1$ let $(a, n) \sim (b, m)$ mean $ma = nb$. This is transitive: if $ma = nb$ and $kb = mc$, then $m k a = n k b = n m c$, and $ka = nc$, since $A$ is torsion-free. The classes $\frac{a}{n}$ form a divisible torsion-free abelian group with the addition of fractions, and $a \mapsto \frac{a}{1}$ is an embedding. If $A = 0$, take $\mathbb{Q}$ in its place.
:::

::: solution exr:qelm-even
Let $\theta(x)$ be a quantifier-free formula with parameters in $\mathbb{Z}$. Each atomic formula in it is equivalent to $kx + b = 0$ or to $0 < kx + b$ with integers $k$ and $b$. For $k = 0$ its truth does not depend on $x$. For $k \neq 0$ its truth is constant for all $x > \lvert b \rvert$. So there is an $N$ such that $\theta(x)$ has the same truth value for all $x > N$. The set of the even numbers does not have this property.
:::

::: solution exr:qelm-inductive
Let $T$ be model complete, and let $(\mathfrak{M}_i)_{i \in I}$ be a chain of models of $T$ for a linear order $I$. For $i < j$ we have $\mathfrak{M}_i \subseteq \mathfrak{M}_j$, so $\mathfrak{M}_i \preccurlyeq \mathfrak{M}_j$. The chain is elementary, and by @thm:mstr-elementary-chain its union is an elementary extension of each $\mathfrak{M}_i$. So the union is a model of $T$, and $T$ is inductive.

The theory of linear orders is universal, so it is inductive. It is not model complete: the order with the points $0$ and $1$ is a substructure of the order $0 < 2 < 1$, but only in the second there is a point between $0$ and $1$.
:::

::: solution exr:qelm-not-model-complete
Let $T = \operatorname{Th}(\mathbb{Z}, <)$. It is complete, as the theory of one structure. The set $2\mathbb{Z}$ of the even numbers with the order is isomorphic to $\mathbb{Z}$ by $x \mapsto 2x$, so it is a model of $T$, and it is a substructure of $\mathbb{Z}$. The formula $\exists y \, (0 < y \wedge y < 2)$ is true in $\mathbb{Z}$ and false in $2\mathbb{Z}$. So $2\mathbb{Z}$ is not an elementary substructure.
:::

::: solution exr:qelm-fields
Let $K$ be an existentially closed field and $f = a_n X^n + \dots + a_0$ a polynomial with $n \geq 1$, coefficients in $K$ and $a_n \neq 0$. By @thm:splf-existence, $K$ has an extension field $L$ in which $f$ has a root. So the primitive formula $\exists y \, (a_n y^n + \dots + a_1 y + a_0 = 0)$ with parameters in $K$ is true in $L$. The field $L$ is a larger model of the theory of fields, so the formula is true in $K$. Each polynomial of positive degree has a root in $K$, and $K$ is algebraically closed.
:::

::: solution exr:qelm-frobenius
1. For fixed $y$ there is an $x \geq 0$ with $4x = c - 7y$ if and only if $7y \leq c$ and $D_4(c - 7y)$, that is $D_4(c + y)$. The least $y \geq 0$ with $D_4(c + y)$ is one of $0, 1, 2, 3$, and it is the best choice. So the result is $\bigvee_{r = 0}^{3} (7r \leq c \wedge D_4(c + r))$. In the class of $c$ with $D_4(c + r)$, the numbers below $7r$ are missing. The largest is $7r - 4$, and for $r = 3$ this is $17$.
2. For $c \geq 0$ let $r \in \{0, \dots, a - 1\}$ be the number with $a \mid c - br$. It exists and is unique, since $b$ is invertible modulo $a$. There is a solution if and only if $br \leq c$. The largest missing number in this class is $br - a$. For $r = a - 1$ it is the largest of all, $b(a - 1) - a = ab - a - b$. It is positive, since $(a - 1)(b - 1) \geq 2$ for two such numbers.
:::

::: solution exr:qelm-equivalence
1. By @lem:dfn-qe-one remove $\exists x$ from a conjunction of literals. We drop $x = x$ and $E(x, x)$, which are always true. A conjunction with one of their negations is equivalent to $\bot$. If $x = t$ occurs, put $t$ in the place of $x$. Otherwise the literals with $x$ are some $E(x, t_i)$, $\neg E(x, u_j)$ and $\neg x = w_k$. If at least one $E(x, t_1)$ occurs, then $\exists x$ is equivalent to $\bigwedge_i E(t_1, t_i) \wedge \bigwedge_j \neg E(t_1, u_j)$. Indeed the class of $t_1$ is infinite, so finitely many $w_k$ do not fill it. If no $E(x, t_i)$ occurs, a solution always exists: take a point in a class that contains no $u_j$ and no $w_k$. So $T$ eliminates quantifiers. In a language without constants the only quantifier-free sentences are built from $\bot$, so each sentence or its negation follows from $T$, and $T$ is complete.
2. The class of $a$ has one other element $a'$, and $x = a'$ is the only candidate. It is a solution if and only if $b \neq a'$. This is equivalent to $a = b \vee \neg E(a, b)$.
:::

::: solution exr:qelm-no-product
Suppose that a formula with parameters defines the set of all $(x, y, z)$ with $xy = z$ in $(\mathbb{R}, +, -, 0, <)$. Put $x$ in the place of $y$. Then a formula with parameters defines $P = \{(x, z) : z = x^2\}$.

The group $\mathbb{R}$ is a model of $\operatorname{DOAG}$. By @thm:qelm-doag there is a quantifier-free formula $\theta(x, z)$ with parameters that defines $P$. Each atomic formula in it is equivalent to $f_i(x, z) = 0$ or to $0 < f_i(x, z)$, where $f_i(x, z) = m_i x + n_i z + b_i$ with integers $m_i, n_i$ and $b_i \in \mathbb{R}$. If $m_i = n_i = 0$, its truth is constant. In the other cases $f_i = 0$ is a line. A line meets the parabola in at most two points. So there is a point $p \in P$ that lies on none of these finitely many lines.

At $p$ all these $f_i$ are different from $0$. They are continuous, so there is a disk around $p$ on which none of them changes its sign. So $\theta$ has the same truth value on the whole disk. It is true at $p$, so the whole disk is contained in $P$. This is false, since $P$ contains only one point on each vertical line.
:::

::: solution exr:qelm-dense-codense
1. Take $\mathbb{Q}$, and let $P$ be the set of the fractions $k / 2^n$. Between two rational numbers there is such a fraction, and there is also one of the form $k / 3^n$ with $3 \nmid k$ and $n \geq 1$, which is not in $P$.

   For the elimination take a conjunction of literals. If $x = t$ occurs, put $t$ in the place of $x$. Remove negations of $<$ and $=$ as for dense orders. There remain $\bigwedge t_i < x$, $\bigwedge x < u_j$, possibly $P(x)$ or $\neg P(x)$, and literals without $x$. If $P(x)$ and $\neg P(x)$ both occur, the result is $\bot$. Otherwise the result is the conjunction of all $t_i < u_j$. If these are true, there are two points between the largest $t_i$ and the smallest $u_j$, and between them there is a point in $P$ and one outside. If there are no $t_i$ or no $u_j$, use that there is no first and no last point. The language has no constants, so the quantifier-free sentences are built from $\bot$ only, and $T$ is complete.
2. $T$ eliminates quantifiers, so it is model complete by @prop:qelm-elementary, and its models are linear orders with a predicate. Let $\mathfrak{M}$ be a linear order with a predicate $P$. Take the lexicographic order on $M \times \mathbb{Q}$. Let $(m, 0)$ be in the new predicate if and only if $m \in P$, and let $(m, q)$ with $q \neq 0$ be in it if and only if $q$ is a fraction $k / 2^n$. Then $m \mapsto (m, 0)$ is an embedding. Between two points of $M \times \mathbb{Q}$ there is an interval of some copy $\{m\} \times \mathbb{Q}$ that does not contain $(m, 0)$, and it has points of both kinds. So $M \times \mathbb{Q}$ is a model of $T$.
:::

::: solution exr:qelm-steps
1. Let $k_i$ be the absolute value of the coefficient of $x$ in the $i$-th atomic formula, and $l$ the least common multiple of the $k_i$. Then $l \leq k_1 \cdots k_n \leq A^n$. In step 2 a formula $D_{m_i}$ becomes $D_{m_i l / k_i}$, and $D_l$ is added. All these numbers divide $l \cdot \prod m_i$, so $\Delta \leq A^n M^n$. The set $B$ has at most $n$ elements, so step 5 combines at most $(n + 1)(AM)^n$ formulas.
2. Here $l = p_1 \cdots p_n$, and the only divisibility after step 2 is $D_l(x)$. So $\Delta = p_1 \cdots p_n \geq 2^n$, and $B$ has $n$ elements. But each large $x$ satisfies $\varphi$, so $\exists x \, \varphi$ is equivalent to $\neg \bot$. The algorithm does not see this before it has the tests.
3. All $k_i$ divide $\operatorname{lcm}(1, \dots, A)$, and all $m_i$ divide $\operatorname{lcm}(1, \dots, M)$. So $\Delta$ divides $\operatorname{lcm}(1, \dots, A) \cdot \operatorname{lcm}(1, \dots, M)$.
:::

::: solution exr:qelm-groups
1. Let $k$ be a tuple in $K$ with $K \models \psi(k)$. In $G \times K$ the subgroup $G \times \{1\}$ is a copy of $G$, and $\{1\} \times K$ is a copy of $K$. The formula $\psi$ is quantifier-free, so it is true for the tuple $(1, k)$ in $G \times K$. So $\exists x \, \psi(x)$ is true in a group that contains $G$. Write $\psi$ as a disjunction of conjunctions of literals. One of the resulting primitive sentences is true in $G \times K$, so it is true in $G$.

   For a finite group $F$ let $\psi$ say, with a variable $x_f$ for each $f \in F$, that $x_f x_g = x_{fg}$ for all $f, g$ and that all $x_f$ are different. The group $F$ satisfies $\psi$, so $G$ contains a copy of $F$.
2. *New symbols:* names for the elements of $G$ and two constants $a$ and $c$. *Sentences:* the elementary diagram of $G$, $a \neq 1$, $\chi(a, c)$, and $c \neq a^j$ for each $j \in \mathbb{Z}$. *A finite part* has the sentences $c \neq a^j$ only for $\lvert j \rvert \leq m$, with some $m \geq 1$. *A model of it:* by part 1, $G$ has an element $g$ of order $2m + 2$. Give $a$ the value $g$ and $c$ the value $g^{m + 1}$. All that commutes with $g$ commutes with its power, so $\chi(a, c)$ is true. If $g^{m + 1} = g^j$, then $2m + 2$ divides $m + 1 - j$. This is impossible for $\lvert j \rvert \leq m$, since then $1 \leq m + 1 - j \leq 2m + 1$. By compactness all sentences together have a model, and it is an elementary extension $G'$ of $G$ (@prop:mstr-diagram).
3. Let $\langle a \rangle$ be the set of the powers of $a$. Let $t(x) = ax$ for $x \in \langle a \rangle$ and $t(x) = x$ for all other $x \in G'$. This is a permutation of $G'$. It commutes with the map $x \mapsto ax$: both compositions map $x \in \langle a \rangle$ to $a^2 x$, and they map all other $x$ to $ax$, which is not in $\langle a \rangle$. It does not commute with $x \mapsto cx$. Start from $1$. Since $c \notin \langle a \rangle$, we have $t(c \cdot 1) = c$. But $c \cdot t(1) = ca \neq c$. The identification is an embedding of groups, since $g(hx) = (gh)x$ and $g \cdot 1 = g$.
4. Take $G'$, $a$, $c$ from part 2 and $H$, $t$ from part 3. We show that $H$ is a substructure of a model $K$ of $\operatorname{Th}(G)$. By @thm:cpct-universal-part it is enough that each universal sentence that is true in $G$ is true in $H$. Suppose that $\forall x \, \theta(x)$ is false in $H$, with $\theta$ quantifier-free. Then some tuple in $H$ satisfies $\neg \theta$. By part 1 some tuple in $G$ satisfies it, and the sentence is false in $G$.

   Now $G' \subseteq H \subseteq K$, and $G'$ and $K$ are models of $\operatorname{Th}(G)$. The formula $\chi(a, c)$ is true in $G'$. It is false in $K$, because $t \in K$ commutes with $a$ and not with $c$. So $G'$ is not an elementary substructure of $K$, and $\operatorname{Th}(G)$ is not model complete.
:::

::: solution exr:qelm-three-coins
`Eliminate(Combination(Var("c"), 6, 10, 15))` gives a formula with the only variable $c$. Put in the numbers $c = 0, 1, 2, \dots$ with `Sub`. It is false for $1, 2, 3, 4, 5, 7, 8, 9, 11, 13, 14, 17, 19, 23, 29$, and true for all other $c$ up to $58$. Then `Decide` says that the sentence $\forall c \, (c \leq 29 \vee \theta(c))$ is true, where $\theta$ is this formula. So all larger numbers have a solution, and the list is complete. The test `TestCombinations` does these steps.

By hand: for $c = 29$ the number $z$ must be odd, since $6x + 10y$ is even. So $z = 1$, and $6x + 10y = 14$ has no solution: $y = 0$ and $y = 1$ leave $14$ and $4$, which are not multiples of $6$. On the other side $30 = 5 \cdot 6$, $31 = 6 + 10 + 15$, $32 = 2 \cdot 6 + 2 \cdot 10$, $33 = 3 \cdot 6 + 15$, $34 = 4 \cdot 6 + 10$ and $35 = 2 \cdot 10 + 15$. Adding sixes gives all numbers from $30$ on.
:::

::: solution exr:qelm-lean
In the first case the equation gives the only candidate. In the second case an infinite type has an element outside each finite set.

```lean
import Mathlib.Data.Set.Finite.Basic

theorem exists_eq_and {X : Type*} (a : X) (s : Finset X) :
    (∃ x, x = a ∧ ∀ b ∈ s, x ≠ b) ↔ a ∉ s := by
  constructor
  · rintro ⟨x, rfl, h⟩ hx
    exact h x hx rfl
  · exact fun ha => ⟨a, rfl, fun b hb hab => ha (hab ▸ hb)⟩

theorem exists_forall_ne {X : Type*} [Infinite X] (s : Finset X) :
    ∃ x, ∀ b ∈ s, x ≠ b := by
  obtain ⟨x, hx⟩ := Infinite.exists_notMem_finset s
  exact ⟨x, fun b hb hxb => hx (hxb ▸ hb)⟩
```
:::
