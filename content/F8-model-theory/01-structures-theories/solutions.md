---
title: Solutions
---

## Check yourself

::: answer chk:mstr-opening
1. The formula $\nu(x, y)$ with the pair $(0, 3)$. In $(3\mathbb{Z}, <)$ the point $3$ is the next point after $0$, and in $(\mathbb{Z}, <)$ it is not.
2. Yes. $(\mathbb{Q} \setminus \{0\}, <)$ is a dense linear order without endpoints. By quantifier elimination each formula is equivalent in $\operatorname{DLO}$ to a formula without quantifiers, and such a formula has the same truth value in a structure and in a substructure. The missing point leaves no trace that a formula can find.
3. No. Both orders are models of the complete theory $\operatorname{DLO}$.
:::

::: answer chk:mstr-expansions
1. No, because a reduct has the same universe. $(\mathbb{Q}, <)$ is a substructure of $(\mathbb{R}, <)$, and this order is the reduct.
2. All subsets with exactly one element. The formula $x = c_a$ defines $\{a\}$.
3. No. The constant $c$ is new, so by @lem:mstr-new-constants the question is the same as $T \models \forall x \, (x \cdot x = 1)$. This sentence is false in the group with three elements.
:::

::: answer chk:mstr-diagrams
1. There are eight atomic sentences, and the diagram contains each of them or its negation. It contains $c_0 < c_1$, $c_0 = c_0$ and $c_1 = c_1$. It contains the negations of $c_1 < c_0$, $c_0 < c_0$, $c_1 < c_1$, $c_0 = c_1$ and $c_1 = c_0$.
2. The structures that are isomorphic to $\mathfrak{M}_M$. For a model $\mathfrak{N}'$ the map $h$ of @prop:mstr-diagram is an elementary embedding. If $\mathfrak{M}$ has $n$ elements, then so has $\mathfrak{N}$, since a sentence says this. So $h$ is onto, and it is an isomorphism that respects the names.
3. The atomic diagram, if $c_a$ has the value $a$. The field $\mathbb{R}$ is no model of the elementary diagram, for any values of the constants. The diagram contains the sentence $\neg \exists x \, (x \cdot x = c_2)$, and it forces $c_2$ to have the value $2$.
:::

::: answer chk:mstr-partial-maps
1. Yes. It is a restriction of the isomorphism $x \mapsto x / 2$, and an isomorphism keeps all formulas.
2. In Step 4. The formula $\exists y \, \psi(a, y)$ starts with a quantifier, also when $\psi$ has none.
3. No. If there is one, then $\mathfrak{M} \equiv \mathfrak{N}$. But a sentence says that $\mathfrak{N}$ has exactly $n$ elements, and it is false in $\mathfrak{M}$.
:::

::: answer chk:mstr-chains
1. It is $\mathfrak{M}_m$, because each $M_i$ is a subset of $M_m$.
2. Yes. The three orders are dense and have no endpoints. By quantifier elimination each inclusion between models of $\operatorname{DLO}$ is elementary.
3. A union of many small sets can be larger than each of them. For example, the orders $\alpha \times \mathbb{Q}$ with the lexicographic order, for $0 < \alpha < \omega_1$, form an elementary chain of countable models of $\operatorname{DLO}$. The union $\omega_1 \times \mathbb{Q}$ is uncountable.
:::

::: answer chk:mstr-sizes
1. In the bound for $\lvert X_{i + 1} \rvert$. There is one Skolem function for each formula, so a step can add $\lvert \mathcal{L} \rvert \cdot \kappa$ elements, and this product is $\kappa$ if $\lvert \mathcal{L} \rvert \leq \kappa$.
2. Yes, by @thm:mstr-downward, since $\lvert \mathcal{L} \rvert = \aleph_0 \leq \aleph_1 \leq 2^{\aleph_0} = \lvert \mathbb{R} \rvert$.
3. Then $\kappa = \lvert M \rvert$ and $\mathfrak{N} = \mathfrak{M}$, so it says nothing new.
:::

::: answer chk:mstr-vaught
1. $T_{\mathbb{Q}}$ has one, because $\aleph_2 > \aleph_0$. If $\lvert \mathbb{R} \rvert = \aleph_2$, then $\alpha = 2$ in part 3 of @prop:mstr-spectra, and $T_{\mathbb{R}}$ has $\aleph_0 + 2 = \aleph_0$ models of size $\aleph_2$.
2. Part 2, for $K = \mathbb{F}_2$. In such a group $x + y + x + y = 0$ gives $x + y = y + x$, so the group is a vector space over $\mathbb{F}_2$. The multiplications by the scalars $0$ and $1$ are definable from $+$, so the two theories have the same models up to the choice of the language.
3. The condition $\kappa \geq \lvert \mathcal{L}_K \rvert = \aleph_1$ is not true. In fact $T_K$ has no model of size $\aleph_0$.
:::

::: answer chk:mstr-closure
1. All of $\mathbb{Q}$. The numbers $0$ and $1$ are definable without parameters. The number $p / q$ with $q \geq 1$ is the only $x$ for which the sum of $q$ copies of $x$ is $p$. For negative $p$ write this as the equation $q x + \lvert p \rvert = 0$. The parameter $2$ is not needed.
2. All of $\mathbb{Z}$. By @ex:mstr-named-zero each integer is definable from $0$.
3. It fixes $b$, because $b$ is the only point that is left as a value. If we demand that all points of $A = M \setminus \{b\}$ are fixed, no automorphism moves $b$, although $b \notin \operatorname{acl}(A)$. So the example fixes only a finite set $A_0$ and uses finite character.
:::

::: answer chk:mstr-imaginaries
1. The formula $x = y$ for single variables. Its classes are the sets $\{a\}$, and $\pi_E$ is a bijection from $M$ onto $P_E$.
2. Six, because $(25 - 1) / 4 = 6$. The codes are $(1, 0)$, $(1, 1)$, $(1, 2)$, $(1, 3)$, $(1, 4)$ and $(0, 1)$.
3. The map $x \mapsto -x$ is an automorphism that maps $\{v, -v\}$ onto itself. So it fixes each entry $u$ of a code, and $u = -u$ gives $u = 0$ over $\mathbb{F}_3$. Only the empty tuple and tuples of zeros remain. But each automorphism fixes these tuples, and some automorphism moves $v$ to a vector different from $v$ and $-v$. So there is no code.
:::

## Exercises

::: solution exr:mstr-named-successor
The formula $\nu(x, y)$ of @ex:mstr-even-integers defines the graph $y = S(x)$ in $(\mathbb{Z}, <)$. Let $\varphi$ be a formula with the symbol $S$. By adding quantifiers we can bring it into a form in which $S$ occurs only in atomic formulas $S(x) = y$. For example, $S(S(x)) < z$ becomes $\exists u \, \exists v \, (S(x) = u \wedge S(u) = v \wedge v < z)$. Now replace each $S(x) = y$ by $\nu(x, y)$. The new formula has the same free variables and defines the same set. So a set that is definable in $(\mathbb{Z}, <, S)$ is definable in $(\mathbb{Z}, <)$ with the same parameters. The converse holds for each expansion.
:::

::: solution exr:mstr-even-group
The sum of two even numbers is even, so $(2\mathbb{Z}, +)$ is a substructure. The map $x \mapsto x / 2$ is an isomorphism onto $(\mathbb{Z}, +)$, so the structures are equivalent. The formula $\exists y \, (y + y = x)$ is true for $x = 2$ in $(\mathbb{Z}, +)$, with $y = 1$. It is false for $x = 2$ in $(2\mathbb{Z}, +)$, where $y + y$ is a multiple of 4.
:::

::: solution exr:mstr-additive-reduct
1. Let $\lambda = p / q$ with $q \geq 1$. First let $p \geq 0$. For a number $n \geq 1$ let $n x$ be the term $x + \dots + x$ with $n$ letters $x$. In a vector space over $\mathbb{Q}$, $w = \lambda v$ holds if and only if $q w = p v$. For $p \geq 1$ this is an equation between terms. For $p = 0$ the formula $w + w = w$ says $w = 0$. For $p < 0$ write $q w + \lvert p \rvert v = u$ and $u + u = u$, with a quantifier $\exists u$.
2. Complex conjugation $\sigma$ is an automorphism of $(\mathbb{C}, +)$. If the graph $X = \{(v, iv) : v \in \mathbb{C}\}$ were definable without parameters, then $\sigma$ would map $X$ onto itself (@thm:dfn-automorphism). But $\sigma$ sends $(1, i) \in X$ to $(1, -i)$, and this pair is not in $X$.
:::

::: solution exr:mstr-closure-of-one
In $(\mathbb{N}, S)$ both closures are $\mathbb{N}$. The number $0$ is the only $x$ with $S(x) = 1$, and each $n \geq 1$ is the value of a term $S(\cdots S(1) \cdots)$. So $\mathbb{N} \subseteq \operatorname{dcl}(\{1\}) \subseteq \operatorname{acl}(\{1\})$.

In $(\mathbb{Q}, <)$ both closures are $\{1\}$. Let $b \neq 1$. First let $b > 1$. For each rational number $t > 0$ the map with $x \mapsto 1 + t(x - 1)$ for $x > 1$ and $x \mapsto x$ for $x \leq 1$ is an automorphism that fixes $1$. It sends $b$ to $1 + t(b - 1)$, and these numbers are all rational numbers above $1$. So a set that is definable over $\{1\}$ and contains $b$ is infinite, and $b \notin \operatorname{acl}(\{1\})$. The case $b < 1$ is the same with the order reversed.
:::

::: solution exr:mstr-uncountable-language
Let $\mathcal{L}$ have one constant $c_r$ for each $r \in \mathbb{R}$ and no other symbol, and let $T$ be the set of the sentences $c_r \neq c_s$ for $r \neq s$. The set $\mathbb{R}$, where $c_r$ has the value $r$, is a model. In each model the values of the constants are different, so the model has at least $2^{\aleph_0}$ elements, and it is not countable. The corollary speaks only about sizes $\kappa \geq \lvert \mathcal{L} \rvert$. Here $\lvert \mathcal{L} \rvert = 2^{\aleph_0}$, so it says nothing about countable models.
:::

::: solution exr:mstr-union-groups
1. Let $G$ be the union of the chain $(G_i)_{i \in I}$ of groups. If $G_i \subseteq G_j$, then $G_i$ is a subgroup of $G_j$: the neutral element $e$ of $G_i$ satisfies $e \cdot e = e$, and the neutral element of $G_j$ is the only element of $G_j$ with this property. So all $G_i$ have the same neutral element $1$. Three elements $a$, $b$, $c$ of $G$ lie in one $G_i$. There $(ab)c = a(bc)$ and $a1 = 1a = a$ hold, and $a$ has an inverse. The products in $G$ are the ones in $G_i$, so the same is true in $G$.
2. Let $U_n$ be the group of the complex numbers $z$ with $z^{2^n} = 1$. It has $2^n$ elements, and $U_n \subseteq U_{n + 1}$. The union is infinite. A chain of finite groups with an infinite union is never elementary. If it were, each $G_i$ would be an elementary substructure of the union by @thm:mstr-elementary-chain. But a sentence says that there are exactly $\lvert G_i \rvert$ elements.
:::

::: solution exr:mstr-sum-of-orders
The order $N$ is a model of $\operatorname{DLO}$. Between two points of one copy there is a point of this copy. Between $q$ in the first copy and $r$ in the second one lies the point $q + 1$ of the first. A least point of $N$ would be a least point of $\mathbb{Q}$, and a greatest point would be one of $\mathbb{R}$. So there are no endpoints.

Let $\varphi(x)$ be a formula. By @thm:dfn-dlo-qe there is a formula $\varphi'(x)$ without quantifiers that is equivalent to $\varphi(x)$ in all models of $\operatorname{DLO}$. (For a sentence $\varphi$ use that $\operatorname{DLO}$ is complete.) The orders $\mathbb{Q}$, $\mathbb{R}$ and $N$ are such models. Let $a$ be a tuple in the first copy. The formula $\varphi'(a)$ has the same truth value in the copy and in $N$, since the copy is a substructure. So $\varphi(a)$ has the same truth value in the copy and in $N$. The same argument works for the second copy.
:::

::: solution exr:mstr-same-size
*Step 1.* Add the names $c_a$ for $a \in M$ and one more constant $c$. *Step 2.* Let $\Sigma$ be $\operatorname{Diag}_{\mathrm{el}}(\mathfrak{M})$ with all sentences $c \neq c_a$ for $a \in M$. *Step 3.* A finite part of $\Sigma$ contains only finitely many of the sentences $c \neq c_a$. *Step 4.* The structure $\mathfrak{M}_M$ is a model of this part if $c$ gets a value different from these finitely many $a$. There is one, because $M$ is infinite.

By compactness and @prop:mstr-diagram there is an elementary extension $\mathfrak{N}_1$ of $\mathfrak{M}$ with an element $e \notin M$, the value of $c$. Let $X = M \cup \{e\}$ and $\kappa = \lvert M \rvert$. Then $\lvert X \rvert + \lvert \mathcal{L} \rvert = \kappa \leq \lvert N_1 \rvert$. By @thm:mstr-downward there is $\mathfrak{N} \preccurlyeq \mathfrak{N}_1$ of size $\kappa$ with $X \subseteq N$. From $\mathfrak{M} \preccurlyeq \mathfrak{N}_1$, $\mathfrak{N} \preccurlyeq \mathfrak{N}_1$ and $\mathfrak{M} \subseteq \mathfrak{N}$ we get $\mathfrak{M} \preccurlyeq \mathfrak{N}$ (@prop:lsk-elementary-chain).

If $\mathfrak{M}$ has exactly $n$ elements, a sentence says so. It is true in each elementary extension, so an extension has no new element.
:::

::: solution exr:mstr-one-bijection
Let $(M, f)$ be a model. Call two points equivalent if finitely many steps with $f$ or its inverse lead from one to the other. Each class is infinite in both directions, because no $f(\cdots f(x) \cdots)$ is $x$. So a class with $f$ is isomorphic to $(\mathbb{Z}, S)$. A model is a union of $\delta \geq 1$ such chains, and conversely each such union is a model. Two models with the same $\delta$ are isomorphic, and an isomorphism maps chains to chains, so $\delta$ is determined by the model. The size of the model is $\aleph_0 \cdot \delta = \max(\aleph_0, \delta)$.

The size $\aleph_0$ belongs to $\delta = 1, 2, 3, \dots$ and $\delta = \aleph_0$, so $I(T, \aleph_0) = \aleph_0$. An uncountable size $\kappa$ belongs to $\delta = \kappa$ only, so $I(T, \kappa) = 1$. $T$ has models, all of them are infinite, and the language is countable. By @thm:mstr-vaught with $\kappa = \aleph_1$, $T$ is complete.
:::

::: solution exr:mstr-two-classes
A model is determined by the sizes $\lambda$ and $\mu$ of its two classes. There is an isomorphism between two models if and only if the pairs of sizes agree up to the order. The size of the model is $\max(\lambda, \mu)$. For the size $\aleph_\alpha$ one class has size $\aleph_\alpha$, and the other one has size $\aleph_\beta$ with $\beta \leq \alpha$. So $I(T, \aleph_\alpha)$ is the number of ordinals $\beta \leq \alpha$. This is $\alpha + 1$ for finite $\alpha$ and $\lvert \alpha \rvert$ for infinite $\alpha$.

In particular $I(T, \aleph_0) = 1$. $T$ has no finite models and a countable language, so it is complete by @thm:mstr-vaught.
:::

::: solution exr:mstr-finite-dcl
If $b \in \operatorname{dcl}(A)$, then $\{b\}$ is definable over $A$, and an automorphism that fixes each element of $A$ maps $\{b\}$ onto itself (@thm:dfn-automorphism).

Conversely, suppose $b \notin \operatorname{dcl}(A)$. Since $M$ is finite, only finitely many subsets of $M$ are definable over $A$. Let $X$ be the intersection of those that contain $b$. It is definable over $A$, so $X \neq \{b\}$. Choose $c \in X$ with $c \neq b$. If $\psi(x)$ is a formula over $A$ that is true for $b$, then $X \subseteq \psi(\mathfrak{M})$, so $\psi$ is true for $c$. If $\psi$ is false for $b$, the same argument with $\neg \psi$ shows that $\psi$ is false for $c$. So the map $f$ on $A \cup \{b\}$ that fixes each element of $A$ and sends $b$ to $c$ is a partial elementary map from $\mathfrak{M}$ to $\mathfrak{M}$. By @thm:mstr-extend-map it extends to an elementary embedding $g$ of $\mathfrak{M}$ into an elementary extension $\mathfrak{M}^*$ of $\mathfrak{M}$. Since $\mathfrak{M}$ is finite, $\mathfrak{M}^* = \mathfrak{M}$, and $g$ is an injective map from a finite set to itself, so it is onto. So $g$ is an automorphism that fixes each element of $A$ and moves $b$ to $c$.
:::

::: solution exr:mstr-order-acl
1. Let $b \in \operatorname{acl}(A)$. Then $b$ is one of exactly $k$ solutions of a formula $\varphi(x)$ over $A$. The order puts the $k$ solutions into a list. Let $b$ be the $i$-th one. Then $\{b\}$ is defined by the formula that says: $\varphi(x)$ is true, and there are exactly $i - 1$ solutions of $\varphi$ below $x$. It is a formula over $A$, because the order is definable without parameters. So $b \in \operatorname{dcl}(A)$. The other inclusion always holds.
2. By @ex:mstr-closure-field the number $i$ is in $\operatorname{acl}(\emptyset)$ and not in $\operatorname{dcl}(\emptyset)$ for the field $\mathbb{C}$. By part 1 this is impossible if a linear order is definable without parameters.
:::

::: solution exr:mstr-finite-models
1. Let $\lambda_n$ be the sentence of @prop:fol-at-least-n, which says that there are at least $n$ elements, and let $T = \{ \lambda_2 \to \lambda_n : n \geq 2 \}$. The models of $T$ are the sets with one element and the infinite sets. For each infinite $\kappa$ there is one model of size $\kappa$ up to isomorphism. But $\lambda_2$ is true in the infinite models and false in the model with one element. So $T$ is not complete.
2. Let $T' = T \cup \{\lambda_n : n \geq 1\}$. The models of $T'$ are the infinite models of $T$. As $T$ has a model of size $\kappa$, $T'$ has a model, and it has no finite models. It is $\kappa$-categorical, because it has the same models of size $\kappa$ as $T$. By @thm:mstr-vaught, $T'$ is complete. Let $\sigma$ be a sentence. Then $T' \models \sigma$ or $T' \models \neg \sigma$. In the first case $T' \cup \{\neg \sigma\}$ has no model. By compactness a finite part of it has none, so there is an $n$ such that $T \cup \{\lambda_1, \dots, \lambda_n, \neg \sigma\}$ has no model. Hence $\sigma$ is true in all models of $T$ with at least $n$ elements. In the second case the same argument shows that $\sigma$ is false in all of them, for some $n$.
:::

::: solution exr:mstr-automorphisms-eq
*One extension exists.* Let $\sigma$ be an automorphism of $\mathfrak{M}$. Put $\hat\sigma(a) = \sigma(a)$ for $a \in M$ and $\hat\sigma(a / E) = \sigma(a) / E$ for the classes. This is well defined and injective, because $\varepsilon$ has no parameters, so $\varepsilon(a, a')$ is true if and only if $\varepsilon(\sigma(a), \sigma(a'))$ is. It is onto, because $a / E = \hat\sigma(\sigma^{-1}(a) / E)$. It maps each sort onto itself, and it respects $\pi_E$ on real tuples. It respects the symbols of $\mathcal{L}$ on $M$, since $\sigma$ does. If an argument of a function is not real, the value is the first argument, and $\hat\sigma$ respects this rule too. A relation of $\mathcal{L}$ is false for such arguments and for their images. So $\hat\sigma$ is an automorphism of $\mathfrak{M}^{\mathrm{eq}}$.

*There is only one.* Let $\tau$ be an automorphism of $\mathfrak{M}^{\mathrm{eq}}$ that extends $\sigma$. Then $\tau(a / E) = \tau(\pi_E(a)) = \pi_E(\tau(a)) = \pi_E(\sigma(a)) = \sigma(a) / E$. Each element of $\mathfrak{M}^{\mathrm{eq}}$ is real or a class, so $\tau = \hat\sigma$.

*The groups.* An automorphism of $\mathfrak{M}^{\mathrm{eq}}$ maps $P$ onto $P$, and its restriction to $M$ is an automorphism of $\mathfrak{M}$. This restriction is a homomorphism of groups. By the two parts above it is onto and injective.
:::

::: solution exr:mstr-dense-codes
We use the test of @lem:mstr-codes.

1. Let $a$ be an $n$-tuple with $k$ different entries, and let $d = (d_1, \dots, d_k)$ be the list of these in increasing order. Let $\psi(x, w)$ say that $w_1 < \dots < w_k$, that each $x_i$ is equal to some $w_j$, and that each $w_j$ is equal to some $x_i$. The solutions of $\psi(x, d)$ are the tuples with the set of entries $\{d_1, \dots, d_k\}$, and this is the class of $a$. If $\psi(x, w)$ defines the same class, then $a$ is a solution. So $w$ is the increasing list of the entries of $a$, and $w = d$.
2. By @prop:dfn-dlo-definable, $X$ is a finite union of points and intervals. Call $p \in \mathbb{Q}$ a *boundary point* of $X$ if each open interval around $p$ contains points of $X$ and points outside $X$. Only the points and the ends of the intervals can be boundary points, so there are finitely many. Let $d = (d_1, \dots, d_m)$ be their increasing list. On an open interval without boundary points, $X$ contains all points or none. Otherwise the interval has points $u < v$ such that exactly one of them is in $X$. The points and ends of the first sentence divide the interval from $u$ to $v$ into finitely many parts on which $X$ does not change. At one of these points it changes, and this is a boundary point.

   So $X$ is given by $d$ and by a *pattern* $s$. The pattern says for each point $d_j$ and for each of the $m + 1$ open intervals between, below and above these points if it belongs to $X$. For each $j$ the pattern is not the same at $d_j$ and on the two intervals beside it, since $d_j$ is a boundary point. Let $\psi(w', w)$ say that $w_1 < \dots < w_m$, and that $\varphi(\mathbb{Q}, w')$ is the set with the pattern $s$ for the points $w_1, \dots, w_m$. For $w = d$ the solutions $w'$ are the tuples with $\varphi(\mathbb{Q}, w') = X$, and this is $b / E$. Suppose that $\psi(w', w)$ defines the same class. Then $b$ is a solution, so $X$ has the pattern $s$ for the points of $w$. By the property of $s$, each $w_j$ is a boundary point of $X$, and no other point is one. So $w = d$. If $m = 0$, then $X$ is $\emptyset$ or $\mathbb{Q}$, and the empty tuple is a code.
:::

::: solution exr:mstr-sums-of-z
Write $\delta$ for the distance, and let $\infty$ be greater than each number. For $x < y < z$ we have $\delta(x, z) = \delta(x, y) + \delta(y, z)$, with $\infty + t = \infty$. Indeed, if $x$ and $z$ lie in one copy, then so does $y$.

1. Suppose that the condition holds for neighbors, and let $i < j$. Then $\delta(a_i, a_j)$ is the sum of the distances of neighbors from $a_i$ to $a_j$. If all these distances agree on the two sides, the sums agree. If not, one of them is at least $2^n$ on both sides, and so both sums are.

2. By symmetry let $c \in L \times \mathbb{Z}$. If $c = a_i$, take $c' = b_i$, and the tuples do not become longer. If the tuples are empty, take any point $c'$. In the other cases it is enough by part 1 to look at the new neighbors.

   - *$c < a_1$.* If $\delta(c, a_1) < 2^n$, let $c'$ be the point of the copy of $b_1$ that lies $\delta(c, a_1)$ below $b_1$. If not, let $c'$ lie $2^n$ below $b_1$. The case that $c$ is above the last $a_i$ is the same.
   - *$a_i < c < a_{i + 1}$ and $\delta(a_i, c) < 2^n$.* Let $c'$ lie $t = \delta(a_i, c)$ above $b_i$. Let $D = \delta(a_i, a_{i + 1})$ and $D' = \delta(b_i, b_{i + 1})$. If $D = D'$ is finite, then $c' < b_{i + 1}$ and the distances from $c$ and $c'$ to the next points are both $D - t$. If not, then $D$ and $D'$ are at least $2^{n + 1}$. So $c' < b_{i + 1}$, and both distances are greater than $2^{n + 1} - 2^n = 2^n$.
   - *$a_i < c < a_{i + 1}$ and $\delta(c, a_{i + 1}) < 2^n$.* This is the same from the other end.
   - *$a_i < c < a_{i + 1}$, and both distances are at least $2^n$.* Then $D \geq 2^{n + 1}$. If $D = D'$ is finite, let $c'$ lie $\delta(a_i, c)$ above $b_i$, and both new distances agree. If not, then $D' \geq 2^{n + 1}$. Let $c'$ lie $2^n$ above $b_i$. The distance from $c'$ to $b_{i + 1}$ is $D' - 2^n \geq 2^n$.

3. Let $a$ be a tuple in $L \times \mathbb{Z}$, in increasing order and without repetition. Since $L \subseteq L'$, the distances of its points in $L' \times \mathbb{Z}$ are the same. So $a$ and $a$ are $n$-close for each $n$. In the game with $n$ rounds Duplicator answers by part 2, and after each round the two tuples are $r$-close, where $r$ is the number of rounds that are left. At the end the two tuples have the same order, so Duplicator wins. By @thm:dfn-ef the formulas $\varphi(a)$ of rank at most $n$ have the same truth value in both orders. Each formula has some rank. Repetitions and another order of the entries only rename the variables, and the empty tuple is included. So $L \times \mathbb{Z} \preccurlyeq L' \times \mathbb{Z}$.

4. The order $\mathbb{Z} + \mathbb{Z}$ is $L' \times \mathbb{Z}$ for an order $L'$ with two points. The two copies are $L \times \mathbb{Z}$ for the two suborders $L$ with one point. By part 3 both are elementary substructures. Each of them is isomorphic to $(\mathbb{Z}, <)$, so $(\mathbb{Z}, <) \equiv \mathbb{Z} + \mathbb{Z}$.
:::

::: solution exr:mstr-many-orders
The theory is $\operatorname{DLO}$. By Cantor's theorem it has one countable model. For $S \subseteq \omega_1$ let $L_S$ be the order of the hint.

*$L_S$ is a model of size $\aleph_1$.* The order $W$ is dense and has no endpoints, as in the proof of @prop:mstr-spectra, and so are $W^*$ and $\mathbb{Q}$. In $D_\alpha$ there are points between $w \in W$ and $p_\alpha$, since $W$ has no greatest point, and points between $p_\alpha$ and a point above it, since $W^*$ and $\mathbb{Q}$ have no least point. $D_\alpha$ has no endpoints. So the order $L_S$, which puts the $D_\alpha$ one after the other, is dense and has no endpoints. Its size is $\aleph_1 \cdot \aleph_1 = \aleph_1$.

*Finding the points $p_\alpha$.* Say that a point $p$ is *far from the left* if each countable set of points below $p$ has an upper bound that is also below $p$. Each countable subset of $W$ has an upper bound in $W$: the first coordinates of its points are bounded by some $\beta < \omega_1$ (@ex:crd-omega-one-limit), and $(\beta + 1, 0)$ is an upper bound. The points of the earlier $D_\beta$ lie below $W$. So $p_\alpha$ is far from the left. No other point is. If $p = (\beta, q)$ lies in a copy of $W$, the points $(\beta, q - 1/n)$ for $n \geq 1$ have no upper bound below $p$. The same holds for $q - 1/n$ in a copy of $\mathbb{Q}$, and for $(\beta, q + 1/n)$ in a copy of $W^*$, where the order is reversed.

*Finding $S$.* Say that $p$ is *far from the right* if each countable set of points above $p$ has a lower bound above $p$. If $\alpha \in S$, the points above $p_\alpha$ start with a copy of $W^*$, and the later $D_\beta$ lie above it. By the argument above in the reversed order, $p_\alpha$ is far from the right. If $\alpha \notin S$, the points above $p_\alpha$ start with a copy of $\mathbb{Q}$. The numbers $-1, -2, -3, \dots$ in it have no lower bound above $p_\alpha$. So $p_\alpha$ is not far from the right.

*Different sets give different orders.* Let $h \colon L_S \to L_{S'}$ be an isomorphism. It maps the points that are far from the left onto the points that are far from the left. In both orders these points are $p_0 < p_1 < \cdots$, in the order type $\omega_1$. The only isomorphism of $\omega_1$ onto itself is the identity, so $h$ maps $p_\alpha$ to the point $p_\alpha$ of the other order. An isomorphism keeps the property "far from the right". So $\alpha \in S$ if and only if $\alpha \in S'$, and $S = S'$. There are $2^{\aleph_1}$ sets $S$, so there are at least $2^{\aleph_1}$ models of size $\aleph_1$.

*There are no more.* Let $\mathcal{L}$ be countable. Each structure of size $\aleph_1$ is isomorphic to one with the universe $\omega_1$. An $n$-ary relation is a subset of $\omega_1^n$, so there are $2^{\aleph_1}$ of them. An $n$-ary function on $\omega_1$ is a subset of $\omega_1^{n + 1}$, so there are at most $2^{\aleph_1}$, and a constant has $\aleph_1$ possible values. The language has at most $\aleph_0$ symbols, so there are at most $(2^{\aleph_1})^{\aleph_0} = 2^{\aleph_1 \cdot \aleph_0} = 2^{\aleph_1}$ structures with this universe.
:::

::: solution exr:mstr-lean-chain
```lean
import Mathlib.ModelTheory.ElementarySubstructures

open FirstOrder Language

theorem union_isElementary {L : Language} {M : Type*} [L.Structure M]
    {ι : Type*} [Nonempty ι] (S : ι → L.ElementarySubstructure M)
    (hS : Directed (· ≤ ·) fun i => (S i).toSubstructure) :
    (⨆ i, (S i).toSubstructure).IsElementary := by
  apply Substructure.isElementary_of_exists
  intro n φ x a ha
  choose j hj using fun k => (Substructure.mem_iSup_of_directed hS).1 (x k).2
  obtain ⟨i, hi⟩ := hS.finite_le j
  let y : Fin n → S i := fun k => ⟨x k, hi k (hj k)⟩
  have h : φ.ex.Realize (default : Empty → S i) y := by
    rw [← (S i).subtype.map_boundedFormula, Subsingleton.elim (_ ∘ default) default]
    exact BoundedFormula.realize_ex.2 ⟨a, ha⟩
  obtain ⟨b, hb⟩ := BoundedFormula.realize_ex.1 h
  refine ⟨⟨b, le_iSup (fun i => (S i).toSubstructure) i b.2⟩, ?_⟩
  rw [← (S i).subtype.map_boundedFormula, Subsingleton.elim (_ ∘ default) default,
    Fin.comp_snoc] at hb
  exact hb
```

The lines `choose` and `obtain` find a member $\mathfrak{N}_i$ that contains all parameters, and `y` is the tuple of the parameters in $N_i$. The step `h` says that $\exists z \, \varphi(y, z)$ is true in $\mathfrak{N}_i$, because it is true in $\mathfrak{M}$ and $\mathfrak{N}_i \preccurlyeq \mathfrak{M}$. So there is a witness $b$ in $N_i$. The last lines carry the truth of $\varphi(y, b)$ back to $\mathfrak{M}$, and $b$ lies in the union.
:::
