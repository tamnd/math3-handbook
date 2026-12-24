---
title: Solutions
---

## Check yourself

::: answer chk:fnam-opening
1. The inner name $\{(\emptyset, a)\}$ has the value $1$ for $G_a$ and $0$ for $G_b$. So the values are $\{1\}$ and $\{0\} = 1$.
2. $\{(\{(\emptyset, \mathbb{1})\}, a)\}$.
3. There are $2$ names for one condition, $\emptyset$ and $\{(\emptyset, \mathbb{1})\}$, and $2^n$ names for $n$ conditions.
:::

::: answer chk:fnam-names
1. $\check{3} = \{(\check{0}, \mathbb{1}), (\check{1}, \mathbb{1}), (\check{2}, \mathbb{1})\}$. Its level is $3$.
2. $\dot{G} = \{(\check{\mathbb{1}}, \mathbb{1}), (\check{a}, a), (\check{b}, b)\}$. For $G_a$ the first two entries count, and the value is $\{\mathbb{1}, a\} = G_a$.
3. $\{(\check{n}, \{(n, 0)\}) : n \in \omega\}$. Since $g$ is defined at each $n$, either $\{(n, 0)\}$ or $\{(n, 1)\}$ is in $G$.
4. In part 2, since $\sigma \in \operatorname{dom}(\tau)$ must be in $M$, and in part 3, since $\alpha \le \operatorname{rank}(\tau) \in M$ must give $\alpha \in M$.
:::

::: answer chk:fnam-forcing
1. It forces $\check{1} \in \dot{c}$ and "$\dot{c}$ has at least two elements". It does not decide $\check{2} \in \dot{c}$. It decides $\dot{c} = \check{\omega}$, since it forces the negation: $c$ is not in $M$, and $\omega$ is.
2. Only $b$ forces $\tau = \check{0}$, and only $a$ forces $\tau = \check{1}$. The condition $\mathbb{1}$ forces neither.
3. A common extension $r$ would force $\varphi$ and $\neg \varphi$, by part 1 of @lem:fnam-forces-rules. This is against part 2.
:::

::: answer chk:fnam-star
1. Let $\sigma = \{(\emptyset, a)\}$ and $\tau = \{(\emptyset, b)\}$. Only $q = a$ satisfies $q \Vdash^* \emptyset \in \sigma$, and only $q = b$ satisfies $q \Vdash^* \emptyset \in \tau$. Below each $p$ there is $a$ or $b$, where the two disagree. So no $p$ satisfies the equation, and all $p$ satisfy its negation.
2. In clause 1 the two membership statements are the same for $\sigma = \sigma$. Let $(\sigma, r) \in \tau$ and $p \le r$. Each $q \le p$ satisfies $q \le r$ and $q \Vdash^* \sigma = \sigma$. So the set in clause 2 contains all $q \le p$.
3. $p \Vdash^* \neg \neg \varphi$ says that no $q \le p$ satisfies $q \Vdash^* \neg \varphi$. By part 3 of @lem:fnam-star-rules this gives $p \Vdash^* \varphi$. Conversely, if $p \Vdash^* \varphi$, then each $q \le p$ satisfies $\varphi$ and by part 4 not $\neg \varphi$.
:::

::: answer chk:fnam-theorem
1. The set is $D = \{p : p \Vdash^* \varphi \text{ or } p \Vdash^* \neg \varphi\}$. We need it when $\varphi$ is false in $M[G]$. Then no member of $G$ satisfies $\varphi$, and since $G$ meets $D$, some member satisfies $\neg \varphi$.
2. The value of $\{(\emptyset, a)\}$ for the filter $\{\mathbb{1}\}$ is $\emptyset$. So "$\{(\emptyset, a)\} = \check{0}$" is true for the values, and $\mathbb{1}$ does not force it, since $a$ forces the negation.
3. The second half: we need a generic filter that contains the condition $q$ with $q \Vdash^* \neg \varphi(\bar{\tau})$.
4. Yes. A common extension $r$ of $p$ and $q$ forces $\varphi$ and $\varphi \to \psi$, so it forces $\psi$.
:::

::: answer chk:fnam-zfc
1. No condition forces $\emptyset \ne \emptyset$, so there is no entry with $\emptyset$. The condition $a$ forces $\check{1} \in \tau \wedge \check{1} \ne \emptyset$. The conditions $b$ and $\mathbb{1}$ do not, since $\tau_{G_b} = \{\emptyset\}$. So $\nu = \{(\check{1}, a)\}$.
2. In general these names do not form a set in $M$. Take $\{\mathbb{1}, a, b\}$ and $\tau = \check{1}$. For each name $\mu$ the name $\{(\emptyset, \mathbb{1}), (\{(\mu, b)\}, a)\}$ has the value $\{\emptyset\}$ for both filters.
3. At the end. The name $\pi'$ in $S$ was chosen for the condition $p$ and not for $y$. Since $y$ is the only set with the property, $\pi'_G = y$.
4. All steps except the last one, for choice. So $M[G]$ is a countable transitive model of ZF.
:::

::: answer chk:fnam-working
1. $\{(\check{0}, q_0), (\check{0}, q_1), (\check{1}, q_1)\}$, where $q_0 = \{(0, 1)\}$ and $q_1 = \{(0, 0)\}$. The first entry comes from $\check{1}$ and the others come from $\check{2}$.
2. The value is $\emptyset$, since each condition in an entry of $\pi$ is below a member of $A$.
3. The antichains are $\emptyset$, $\{\mathbb{1}\}$, $\{a\}$, $\{b\}$ and $\{a, b\}$. So there are five nice names.
4. No, since the two conditions are compatible. The name $\{(\check{0}, \{(0, 1)\}), (\check{0}, \{(0, 0), (1, 1)\})\}$ is nice. For each generic filter it has the same value: $\{0\}$ if $g(0) = 1$ or $g(1) = 1$, and $\emptyset$ if not.
:::

::: answer chk:fnam-metatheory
1. The assumption is not needed. By @thm:fnam-consistency it is enough that ZFC is consistent, and without this ZFC proves everything. The proof uses models of finite lists of axioms, and ZFC proves that these models exist.
2. "$x$ is finite" is the same for $x \in M$: a bijection with a number $n$ is a finite set of pairs, so it is in $M$ if it is in $M[G]$. "$x$ is the set of all subsets of $\omega$" can be true in $M$ and false in $M[G]$, if there is a new subset.
3. $\lVert \check{0} \in \dot{c} \rVert = \{p : p(0) = 1\}$, the set of the conditions that contain the pair $(0, 1)$. The complement is $\{p : p(0) = 0\}$. The conditions without $0$ in the domain are in neither set.
4. It is not $\emptyset$, since otherwise $\mathbb{1} \Vdash \neg \varphi$. It is not $\mathbb{P}$, since it does not contain $\mathbb{1}$. So it is an element of $\mathbb{B}$ between $0$ and $1$.
:::

::: answer chk:fnam-computing
1. The value is $\{1, 2\}$. The codes of $1$ and $2$ are $1$ and $3$, so the code is $2^1 + 2^3 = 10$.
2. Only $a_1$. For the filter with $a_1$ the value is $\{0\} = 1$, for $a_2$ it is $\emptyset$, and for $b$ it is $\{1\}$.
3. The clauses ask only if one given set of conditions is dense below $p$. The program checks this for each such set directly.
:::

## Exercises

::: solution exr:fnam-level-three
The levels are $1$, $2$ and $3$.

*For $G_a$.* $\sigma_{G_a} = \emptyset = 0$. In $\rho$ both entries count, and both give the element $0$, so $\rho_{G_a} = \{0\} = 1$. In $\tau$ the entries with $\mathbb{1}$ and $a$ count, so $\tau_{G_a} = \{1, 0\} = 2$.

*For $G_b$.* $\sigma_{G_b} = \{\emptyset\} = 1$. In $\rho$ only the entry with $\mathbb{1}$ counts, so $\rho_{G_b} = \{1\}$. In $\tau$ the entries with $\mathbb{1}$ and $b$ count, so $\tau_{G_b} = \{\{1\}, 1\}$.
:::

::: solution exr:fnam-check-two
$\check{0} = \emptyset$ and $\check{1} = \{(\emptyset, \mathbb{1})\}$, so
$$ \check{2} = \{(\emptyset, \mathbb{1}), (\{(\emptyset, \mathbb{1})\}, \mathbb{1})\} . $$
The condition $\mathbb{1}$ occurs three times.
:::

::: solution exr:fnam-other-name
The name $\{(\emptyset, \mathbb{1}), (\emptyset, p)\}$ has the value $\{0\}$, since the first entry always counts. It is not $\check{1}$, since it has two entries. For $\{\mathbb{1}, a, b\}$ the name $\{(\emptyset, a), (\emptyset, b)\}$ has the value $\{0\}$ for both generic filters. For the filter $\{\mathbb{1}\}$, which is not generic, its value is $\emptyset$.
:::

::: solution exr:fnam-old-membership
Let $G$ be any generic filter. By @lem:fnam-check, $\check{x}_G = x$ and $\check{y}_G = y$. If $x \in y$, then $\check{x} \in \check{y}$ is true in $M[G]$, for each $G$. All generic filters contain $\mathbb{1}$, so $\mathbb{1} \Vdash \check{x} \in \check{y}$. If $x \notin y$, then $\check{x} \notin \check{y}$ is true in each $M[G]$, so $\mathbb{1}$ forces it.
:::

::: solution exr:fnam-dense-decision
$D$ is the union of $\{p : p \Vdash \varphi\}$ and $\{p : p \Vdash \neg \varphi\}$. By @thm:fnam-definability both sets are in $M$, and so is $D$. This is the only place where we need that theorem.

$D$ is open by part 1 of @lem:fnam-forces-rules. For the density let $p \in \mathbb{P}$, and take a generic filter $G$ with $p \in G$. One of $\varphi$ and $\neg \varphi$ is true in $M[G]$. By @thm:fnam-truth some $q \in G$ forces this statement. A common extension of $p$ and $q$ is in $D$.
:::

::: solution exr:fnam-or
1. If $p \in G$ and $p \Vdash \varphi$, then $\varphi$ is true in $M[G]$, and so is $\varphi \vee \psi$. The same holds for $\psi$.
2. Take $\{\mathbb{1}, a, b\}$, the condition $\mathbb{1}$ and the name $\tau = \{(\emptyset, a)\}$. Let $\varphi$ be $\tau = \check{0}$ and let $\psi$ be $\tau = \check{1}$. For each generic filter one of them is true, so $\mathbb{1} \Vdash \varphi \vee \psi$. But $\mathbb{1}$ does not force $\varphi$, because of $G_a$, and it does not force $\psi$, because of $G_b$.
3. Let $p \Vdash \varphi \vee \psi$. By rule 3 of @cor:fnam-rules some $q \le p$ forces one of the two, say $\varphi$. Let $r \le p$. Then $r$ and $q$ are compatible, and a common extension forces $\varphi$. So $\{s \le p : s \Vdash \varphi\}$ is dense below $p$, and $p \Vdash \varphi$ by rule 1.
:::

::: solution exr:fnam-union
1. Let $\tau = \{(\{(\emptyset, a)\}, \mathbb{1})\}$. The name in the proof is $\{(\emptyset, \mathbb{1})\}$ with the value $\{\emptyset\}$. But $\tau_{G_b} = \{\emptyset\}$ and $\bigcup \tau_{G_b} = \emptyset$.
2. Let $(\rho, p) \in \nu$ with $p \in G$, and take $(\sigma, r)$ and $(\rho, s)$ as in the definition. Then $r, s \in G$, since $G$ is closed upward. So $\rho_G \in \sigma_G \in \tau_G$, and $\nu_G \subseteq \bigcup \tau_G$. Conversely, let $y \in x \in \tau_G$. Then $x = \sigma_G$ with $(\sigma, r) \in \tau$ and $r \in G$, and $y = \rho_G$ with $(\rho, s) \in \sigma$ and $s \in G$. Let $p \in G$ be a common extension of $r$ and $s$. Then $(\rho, p) \in \nu$, and $y \in \nu_G$.

   In the example of part 1 we have $r = \mathbb{1}$ and $s = a$. With $p = r = s$ the name $\nu$ would be empty, but $\bigcup \tau_{G_a} = \{\emptyset\}$. The two conditions can be different, and one condition must speak for both.
:::

::: solution exr:fnam-ordinals
1. We use induction. Each element of $\tau_G$ is $\sigma_G$ with $\sigma \in \operatorname{dom}(\tau)$. By the induction hypothesis $\operatorname{rank}(\sigma_G) \le \operatorname{level}(\sigma) < \alpha$. The rank of $\tau_G$ is the least ordinal larger than the ranks of its elements, so it is at most $\alpha$.
2. The name $\check{\alpha}$ has the level $\alpha$: its domain is $\{\check{\beta} : \beta < \alpha\}$, and by induction these names have the levels $\beta < \alpha$. Let $\beta$ be an ordinal of $M[G]$, with $\beta = \tau_G$. The level is defined by recursion from absolute notions, so $\operatorname{level}(\tau) \in M$. By part 1, $\beta = \operatorname{rank}(\beta) \le \operatorname{level}(\tau)$, and $\beta \in M$. So the ordinals of $M[G]$ are those of $M$. Each of them is a level by the first sentence, and each level of a name in $M^{\mathbb{P}}$ is an ordinal of $M$.
3. The rank is absolute, so $V_\alpha^M = V_\alpha \cap M \subseteq V_\alpha \cap M[G] = V_\alpha^{M[G]}$. For $\alpha \le \omega$ both sets are $V_\alpha$, since every transitive model contains the hereditarily finite sets. For $\alpha > \omega$ the poset $\operatorname{Fn}(\omega, 2)$ gives a new set $c \subseteq \omega$ in $V_{\omega + 1} \subseteq V_\alpha$. So there is equality for every poset exactly when $\alpha \le \omega$.
:::

::: solution exr:fnam-old-filter
1. Use part 4 of @thm:fnam-extension with $N = M$. It is a transitive model of ZF with $M \subseteq N$ and $G \in N$, so $M[G] \subseteq M$. Part 1 of the theorem gives $M \subseteq M[G]$.
2. If $M[G] = M$, then $G \in M[G] = M$. The converse is part 1.
3. For such a poset $G \notin M$ by @prop:fpos-not-in-model. So $M[G] \ne M$ by part 2.
:::

::: solution exr:fnam-function
Let
$$ \dot{f} = \{(\operatorname{op}(\check{x}, \check{y}), q) : q \in C,\ x \in A,\ y = f_q(x)\} . $$
The family is in $M$, so $\dot{f} \in M$. The filter $G$ meets the maximal antichain $C$ in one condition $q$ (@prop:fpos-equivalent). The entries that count are those with this $q$. So the value is $\{(x, f_q(x)) : x \in A\} = f_q$.

In the second case let
$$ \dot{f} = \{(\operatorname{op}(\check{x}, \check{y}), q) : x \in A,\ q \in C_x,\ y = y_{x, q}\} . $$
For each $x$ there is exactly one $q \in C_x \cap G$. So $\dot{f}_G$ is the function on $A$ that sends $x$ to $y_{x, q}$ for this $q$. The value need not be in $M$. For $\operatorname{Fn}(\omega, 2)$, $A = \omega$ and $C_n = \{\{(n, 0)\}, \{(n, 1)\}\}$ with the values $0$ and $1$, the name is $\dot{g}$, and its value $g$ is not in $M$. In the first case the value is always in $M$, since one condition decides the whole function.
:::

::: solution exr:fnam-count-nice
1. A nice name for a subset of $\omega$ is given by a sequence $(C_n)_{n \in \omega}$ of antichains. Each antichain is a countable subset of $\mathbb{P}$. There are at most $\lambda^{\aleph_0}$ countable subsets, since each nonempty one is the range of a function from $\omega$ to $\mathbb{P}$. So there are at most $(\lambda^{\aleph_0})^{\aleph_0} = \lambda^{\aleph_0 \cdot \aleph_0} = \lambda^{\aleph_0}$ nice names.
2. Now we need sequences of length $\kappa$. There are at most $(\lambda^{\aleph_0})^\kappa = \lambda^{\aleph_0 \cdot \kappa} = \lambda^\kappa$ of them.
3. There are at most $2^\lambda$ antichains, since they are subsets of $\mathbb{P}$. So there are at most $(2^\lambda)^{\aleph_0} = 2^{\lambda \cdot \aleph_0} = 2^\lambda$ nice names.
:::

::: solution exr:fnam-trivial-poset
1. The only filter is $\{\mathbb{1}\}$. It meets the only dense set $\{\mathbb{1}\}$, so it is generic. It is in $M$, and $M[G] = M$ by @exr:fnam-old-filter. Then $\mathbb{1} \Vdash \varphi(\tau)$ means that $\varphi(\tau_G)$ is true in $M$.
2. Let $x = \tau_G$ for $G = \{\mathbb{1}\}$. Then $x \in M$, and $\tau_G = \check{x}_G$ for the only generic filter. So $\mathbb{1} \Vdash \tau = \check{x}$. For $y \ne x$ the values of $\check{y}$ and $\tau$ are different.
3. The whole set $\mathbb{P}$ is a filter, since any two conditions have a common extension. Let $G$ be generic. Then $G \subseteq \mathbb{P}$ and $G$ is generic, so $G = \mathbb{P}$ by part 3 of @prop:fpos-dense-below. So $G \in M$ and $M[G] = M$. There is only one generic filter. A statement is true in its extension or false there, and $\mathbb{1}$ forces it or its negation.
:::

::: solution exr:fnam-minimal
1. By part 4 of @thm:fnam-extension, $M[G] \subseteq N$. With the hypothesis $N \subseteq M[G]$ we get $N = M[G]$. In $N$ we need the axioms that prove that the recursion for the values has a solution, and that this solution is absolute (@thm:absm-recursion). These are finitely many axioms of ZF without the power set axiom.
2. In $N$ let $g$ be the characteristic function of $c$, and let $G' = \{p \in \mathbb{P} : p \subseteq g\}$. This set is in $N$ by separation, since $\mathbb{P} \in M \subseteq N$. By part 1 of @prop:fpos-generic-function we have $G' = G$. So $G \in N$ and $M[G] \subseteq N$. Hence $M[G]$ is the least transitive model of ZF that contains $M$ and $c$.
3. Let $b \in M$ with $b \subseteq \omega$. The set
$$ D_b = \{p \in \mathbb{P} : \text{there is an } n \text{ with } 2n \in \operatorname{dom}(p) \text{ and } (p(2n) = 1 \iff n \notin b)\} $$
is in $M$. It is dense, since each condition leaves some even number $2n$ free. So $G$ contains some $p \in D_b$, and $c_0 \ne b$. This is true for every $b \in M$, hence $c_0 \notin M$.
:::

::: solution exr:fnam-well-order
1. Each $x \in \tau_G$ is $(\sigma_\xi)_G$ for some $\xi < \alpha$, so $\xi(x)$ exists. If $\xi(x) = \xi(y)$, then $x = (\sigma_{\xi(x)})_G = y$. So $x \mapsto \xi(x)$ is a one-to-one map from $\tau_G$ into $\alpha$. The order $\prec$ is copied from the order of ordinals, so it is a well-order.
2. Let $\dot{f} = \{(\operatorname{op}(\check{\xi}, \sigma_\xi), \mathbb{1}) : \xi < \alpha\}$ be the name for the function $\xi \mapsto (\sigma_\xi)_G$. Let $\psi(\xi, f, t)$ be the formula "$f(\xi) \in t$ and $f(\zeta) \ne f(\xi)$ for all $\zeta < \xi$". In $M[G]$ it says of the values that $\xi = \xi(x)$ for $x = f(\xi)$. Let
$$ \dot{R} = \{(\operatorname{op}(\sigma_\xi, \sigma_\eta), p) : \xi < \eta < \alpha,\ p \in \mathbb{P},\ p \Vdash \psi(\check{\xi}, \dot{f}, \tau) \wedge \psi(\check{\eta}, \dot{f}, \tau)\} . $$
This name is in $M$ by @thm:fnam-definability. If an entry with $p \in G$ counts, then $\xi = \xi(x)$ and $\eta = \xi(y)$ for $x = (\sigma_\xi)_G$ and $y = (\sigma_\eta)_G$, and $x \prec y$. Conversely, let $x \prec y$, $\xi = \xi(x)$ and $\eta = \xi(y)$. The two statements are true in $M[G]$. By @thm:fnam-truth some $p \in G$ forces both, so the pair $(x, y)$ is in $\dot{R}_G$.

   Note that $\psi$ is one statement with a quantifier over $\zeta < \xi$. If we asked for conditions that force $\sigma_\zeta \ne \sigma_\xi$ for each $\zeta$ separately, we would get infinitely many conditions in $G$, and they need not have a common extension.
3. The forcing theorem holds for models of ZF, since its proof uses no choice in $M$. So parts 1 and 2 show that $\tau_G$ has a well-order in $M[G]$. If choice fails in $M[G]$, then the domains of some names have no well-order in $M$.
:::

::: solution exr:fnam-maximum-choice
For $I = \emptyset$ the empty function is a choice function, so part 3 needs only the case $I \ne \emptyset$. Each $i \in I$ is minimal in $\mathbb{P}$, so $q \le i$ only for $q = i$. Write $G_i = \{\mathbb{1}, i\}$. We first show for all names:
$$ i \Vdash^* \sigma = \rho \iff \sigma_{G_i} = \rho_{G_i} , \qquad i \Vdash^* \pi \in \rho \iff \pi_{G_i} \in \rho_{G_i} . $$
Below $i$ there is only $i$. So clause 2 says that $i \Vdash^* \pi \in \rho$ if and only if there is an entry $(\sigma, r) \in \rho$ with $r \in G_i$ and $i \Vdash^* \pi = \sigma$. With the first claim for $(\pi, \sigma)$ this says $\pi_{G_i} \in \rho_{G_i}$. Clause 1 says that $\pi_{G_i} \in \sigma_{G_i}$ if and only if $\pi_{G_i} \in \rho_{G_i}$, for all $\pi$ in the two domains. This is $\sigma_{G_i} = \rho_{G_i}$. So both claims follow by induction on the levels as in @eq:fnam-levels.

1. By part 3 of @lem:fnam-star-derived we need a dense set of conditions $q$ with $q \Vdash^* \nu \in \tau$ for some name $\nu$. The set $I$ is dense. For $i \in I$ there is an $x \in X_i$, and $(\check{x}, i) \in \tau$ gives $i \Vdash^* \check{x} \in \tau$. We do not need to choose the $x$ for all $i$ together: "there is a name" is enough.
2. We have $i \Vdash^* \pi \in \tau$, so $\pi_{G_i} \in \tau_{G_i} = X_i$. Let $x = \pi_{G_i}$. Then $i \Vdash^* \pi = \check{x}$, since $\check{x}_{G_i} = x$. For $y \ne x$ the claim gives that $i \Vdash^* \pi = \check{y}$ is false.
3. The maximum principle for this $\mathbb{P}$ and the formula $x \in y$ gives a name $\pi$ as in part 2. The function $i \mapsto \pi_{G_i}$ is defined by the one set $\pi$ with no further choice, and $\pi_{G_i} \in X_i$. So each family of disjoint nonempty sets has a choice function. For any family $(Y_i)_{i \in I}$ of nonempty sets use the disjoint sets $\{i\} \times Y_i$. This is the axiom of choice, and the base theory is ZF. We used the principle for one formula only.
:::

::: solution exr:fnam-delta-zero
A formula is $\Delta_0$ if its quantifiers are bounded. A quantifier can run over the pairs in a set, over the parts of a pair, or over the domain of a function that is given as a set. It can then be written with bounded quantifiers, as in @prop:absm-basic-notions. We use this without comment.

1. "$T$ is a transitive set of names" says: each element of each $\tau \in T$ is a pair $(\sigma, p)$ with $\sigma \in T$ and $p \in \mathbb{P}$. This is $\Delta_0$ in $T$ and $\mathbb{P}$. By induction along $\in$ all elements of such a $T$ are names. For $\pi, \tau \in T$ and a function $h$ on $T \times T$ let $m_h(p, \pi, \tau)$ be the formula
$$ \forall s \le p\ \exists q \le s\ \exists (\rho, r) \in \tau\ \bigl( q \le r \wedge q \in h(\pi, \rho) \bigr) . $$
This is clause 2 of @def:fnam-star, with $h$ in place of the question $\pi = \rho$. The condition for a table is: for all $\sigma, \tau \in T$ and $p \in \mathbb{P}$ we have $p \in h(\sigma, \tau)$ if and only if
$$ \forall \pi \in \operatorname{dom}(\sigma) \cup \operatorname{dom}(\tau)\ \forall q \le p\ \bigl( m_h(q, \pi, \sigma) \leftrightarrow m_h(q, \pi, \tau) \bigr) , $$
and $h(\sigma, \tau) \subseteq \mathbb{P}$. All quantifiers run over elements of $\mathbb{P}$ and $T$ and over entries of names in $T$. So this is a $\Delta_0$ formula. The function $h(\sigma, \tau) = \{p : p \Vdash^* \sigma = \tau\}$ satisfies it. If $h$ and $h'$ satisfy it, then they are equal, by induction on the maximum of the levels. The right side asks only for values of $h$ at pairs with a smaller maximum (@eq:fnam-levels).

2. Let the code of a formula be a tuple. It is $(0, x, y)$ for $x = y$, $(1, x, y)$ for $x \in y$, $(2, c)$ for the negation and $(3, c, d)$ for the conjunction. It is $(4, x, y, c)$ for $\forall x \in y$ with the formula of code $c$, where $x \ne y$. Variables are natural numbers. Let $C$ be a set of codes that contains with each code the codes in it. Let $v$ be the set of the variables that occur. Let $A$ be a nonempty set of functions from $v$ to $T$. For $s \in A$, $x \in v$ and $\sigma \in T$ let $s[x \mapsto \sigma]$ be the function with the value $\sigma$ at $x$ and the other values of $s$. We ask that $A$ contains all these functions. All these conditions are $\Delta_0$. A table for formulas is a function $k$ on $C \times A$ with values that are subsets of $\mathbb{P}$, such that for all $s \in A$ and $p \in \mathbb{P}$:

   - $k((0, x, y), s) = h(s(x), s(y))$;
   - $p \in k((1, x, y), s)$ if and only if $m_h(p, s(x), s(y))$;
   - $p \in k((2, c), s)$ if and only if no $q \le p$ is in $k(c, s)$;
   - $k((3, c, d), s) = k(c, s) \cap k(d, s)$;
   - $p \in k((4, x, y, c), s)$ if and only if $q \in k(c, s[x \mapsto \sigma])$ for each entry $(\sigma, r) \in s(y)$ and each $q$ with $q \le p$ and $q \le r$.

   In the last clause $\sigma \in T$, since $T$ is transitive. So $s[x \mapsto \sigma] \in A$. This is again a $\Delta_0$ condition on $k$, $h$, $C$, $v$, $A$, $T$, $\mathbb{P}$. By induction on the codes there is exactly one such $k$. A larger $T$ or $A$ gives the same values at the common arguments, by the same inductions.

3. Let $\Theta$ be the conjunction of the $\Delta_0$ conditions: $T$ is a transitive set of names, $h$ is a table for $T$, and $C, v, A, k$ are as in part 2, with $c \in C$. Let $\Theta$ also say that $t \in A$, that $t(x) = s(x)$ for $x \in v \cap \operatorname{dom}(s)$, and that $t(x) = \emptyset$ for all other $x \in v$. ZFC proves that such sets exist for all $c$ and $s$. Take $T$ with the name $\emptyset$, the names in $s$, the names in their domains, and so on. Take $A$ to be the set of all functions from $v$ to $T$. Whether $p \in k(c, t)$ holds does not depend on the choice. So $F$ is equivalent to each of
$$ \exists T, h, C, v, A, k, t\ \bigl( \Theta \wedge p \in k(c, t) \bigr) \qquad \text{and} \qquad \forall T, h, C, v, A, k, t\ \bigl( \Theta \to p \in k(c, t) \bigr) . $$
The first is $\Sigma_1$ and the second is $\Pi_1$. By @cor:absm-sigma-one the relation is absolute for transitive models of ZFC.

4. By induction on $\varphi$, with @cor:fnam-rules and @prop:fnam-bounded, the relation $p \Vdash_{M, \mathbb{P}} \varphi(\bar{\tau})$ satisfies the clauses of the table in $M$. So it is $F$ read in $M$. By part 3 this is the same as $F$ read in $\mathbf{V}$, which does not mention $M$.

5. For an unbounded quantifier the last clause becomes "for all names $\sigma$". Then $T$ would have to contain all names. This is a proper class, and no table is a set. For each fixed number of unbounded quantifiers we can write a formula that has these quantifiers in front. One formula for all is impossible by the argument with the poset $\{\mathbb{1}\}$ in Section 5.5.
:::

::: solution exr:fnam-behaviours
1. The domain of such a name is a set of the 8 names of level at most $1$, and there are 3 conditions. So there are $8 \cdot 3 = 24$ possible entries and $2^{24} = 16\,777\,216$ names.
2. Each value is one of the four sets $\emptyset$, $\{0\}$, $\{1\}$ and $\{0, 1\}$. So at most $4 \cdot 4 = 16$ pairs can occur. The program adds the 24 entries one after the other. It keeps a table that says for each pair of values how many names have it. An entry $e$ sends the pair $(u, v)$ to $(u \cup \{e\}_{G_a}, v \cup \{e\}_{G_b})$, where $\{e\}$ is the name with only this entry. So the table for $k + 1$ entries follows from that for $k$ entries in 16 steps. All 16 pairs occur. The test `TestBehavioursLevelTwo` in `examples/F9/names` does this.
3. One name has the values $(\emptyset, \emptyset)$, the empty name. Each entry has a condition $\mathbb{1}$, $a$ or $b$, so it counts for at least one of the filters. And $14\,804\,377$ names have the values $(2, 2)$. This is about 88 percent of all names.
:::

::: solution exr:fnam-lean
```lean
import Mathlib.SetTheory.ZFC.Basic

inductive Name (P : Type) : Type 1
  | mk (ι : Type) (name : ι → Name P) (cond : ι → P) : Name P

noncomputable def Name.value {P : Type} (G : Set P) : Name P → ZFSet.{0}
  | mk ι name cond => ZFSet.range fun i : {i : ι // cond i ∈ G} => (name i.1).value G

inductive Cond
  | one | a | b

def none' : Name Cond := ⟨Empty, Empty.elim, Empty.elim⟩

def nm (s : Set Cond) : Name Cond := ⟨s, fun _ => none', fun i => i⟩

theorem value_none (G : Set Cond) : none'.value G = ∅ := by
  ext x
  simp [none', Name.value]

theorem value_nm (s G : Set Cond) (h : (s ∩ G).Nonempty) : (nm s).value G = {∅} := by
  obtain ⟨p, hs, hG⟩ := h
  ext x
  simp only [nm, Name.value, ZFSet.mem_range, ZFSet.mem_singleton, value_none]
  exact ⟨fun ⟨_, hi⟩ => hi.symm, fun hx => ⟨⟨⟨p, hs⟩, hG⟩, hx.symm⟩⟩

theorem value_nm_empty (s G : Set Cond) (h : s ∩ G = ∅) : (nm s).value G = ∅ := by
  ext x
  simp only [nm, Name.value, ZFSet.mem_range, ZFSet.notMem_empty, iff_false]
  rintro ⟨⟨⟨p, hs⟩, hG⟩, -⟩
  exact (h ▸ ⟨hs, hG⟩ : p ∈ (∅ : Set Cond))

example : (nm {.a}).value {.one, .a} = {∅} := value_nm _ _ ⟨.a, by simp⟩

example : (nm {.a}).value {.one, .b} = ∅ := value_nm_empty _ _ (by ext x; cases x <;> simp)

example : (nm {.a, .b}).value {.one, .b} = {∅} := value_nm _ _ ⟨.b, by simp⟩
```

A name is a family of names with a condition for each index. The value of a name is the set of the values of those members whose condition is in $G$. Lean accepts the recursion, since each member is a smaller name. `none'` is the empty name, and `nm s` is the name with the entries $(\emptyset, p)$ for $p \in s$. The two lemmas give its value, and the three examples are rows of the table in Section 5.1. Two members of a family can be the same name with the same condition, so this type has more members than there are sets of pairs. For the values this makes no difference.
:::
