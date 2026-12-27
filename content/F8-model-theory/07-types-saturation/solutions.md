---
title: Solutions
---

## Check yourself

::: answer chk:mtyp-opening
1. Take the formulas $q < x$ for the rational $q < \pi$, and $x < r$ for the rational $r > \pi$. A finite part has a largest lower bound and a smallest upper bound, and a rational number lies between them. Since $\pi$ is not rational, for each rational $s$, one of the formulas $s < x$ and $x < s$ is in the set, and $s$ fails it.
2. For example $\{\underline{1} < x, \underline{2} < x, \underline{3} < x\}$, with the solution $4$. A solution of all of $\Pi$ would be a real number larger than each natural number, and the real numbers are Archimedean.
3. No. The finite part $\{0 < x, x < 1\}$ has no solution in $\mathbb{Z}$.
:::

::: answer chk:mtyp-types
1. By @ex:mtyp-sets-spaces there are three types: $\operatorname{tp}(a/A)$, $\operatorname{tp}(b/A)$, and the type $p_A$ of an element different from $a$ and $b$.
2. By @prop:mtyp-cuts there are five: $\operatorname{tp}(0/A)$, $\operatorname{tp}(1/A)$, and the types of the cuts $(\emptyset, \{0, 1\})$, $(\{0\}, \{1\})$ and $(\{0, 1\}, \emptyset)$. The numbers $-1$, $\frac{1}{2}$ and $2$ realize the three cuts.
3. The ideal $(x^3 - 2)$. The polynomial $x^3 - 2$ has no rational root, since a rational root would be one of $\pm 1, \pm 2$. A polynomial of degree $3$ without a root is irreducible, so $x^3 - 2$ generates the ideal of all $f$ with $f(\sqrt[3]{2}) = 0$. The other roots $\sqrt[3]{2} \, \omega$ and $\sqrt[3]{2} \, \omega^2$, with $\omega = \frac{1}{2}(-1 + \sqrt{-3})$, have the same ideal, and so the same type by @prop:mtyp-prime-ideals.
:::

::: answer chk:mtyp-space
1. By part 1 of @thm:mtyp-space, $[\varphi] \subseteq [\psi]$ means $[\varphi \wedge \neg \psi] = \emptyset$. If $b$ satisfies $\varphi \wedge \neg \psi$, then $\operatorname{tp}(b/A)$ lies in this set. If a type $p$ lies in it, then $\varphi \wedge \neg \psi \in p$ has a solution, since $p$ is a partial type. So the set is empty if and only if $\mathfrak{M}_A \models \forall x \, (\varphi \to \psi)$.
2. Yes. Let $\Sigma = \{x \neq a : a \in K\}$. Each $\operatorname{tp}(a/K)$ contains $x = a$, so $p_{\mathrm{gen}}$ is the only type that contains $\Sigma$. By part 4 of @thm:mtyp-space the set $[\Sigma] = \{p_{\mathrm{gen}}\}$ is closed.
3. By @ex:mtyp-sets-spaces the points are the types $\operatorname{tp}(a/A)$ with $a \in A$ and $p_A$. The formula $x = a$ isolates $\operatorname{tp}(a/A)$. The conjunction of the formulas $x \neq a$ with $a \in A$, or $x = x$ if $A = \emptyset$, isolates $p_A$, since each other type contains some $x = a$.
:::

::: answer chk:mtyp-separation
1. Yes. Then $p \cap \Delta = p$, so the assumption says that $p = q$ implies $p = q$. The theorem says that each formula is equivalent to a member of $\Delta$, for example to itself. It says nothing new.
2. In the end of the proof, when $k = 0$. A formula $\varphi$ is equivalent to $\bot_\Delta$ modulo $T$ if and only if no model of $T$ has a solution of $\varphi$.
3. The formula $x = 1 + 1$. It is quantifier-free, so the two quantifier-free types differ too.
:::

::: answer chk:mtyp-saturated
1. No. The set $A = \mathbb{N}$ is countable, and the type $p_{\mathbb{N}}$ of a new element is not realized in $\mathbb{N}$.
2. In the bound on the size of the new structure: $\lvert M'' \rvert \leq \lvert M' \rvert + \lvert \mathcal{L} \rvert + \lvert I \rvert$, and $\lvert \mathcal{L} \rvert \leq \kappa < 2^\kappa$. It is also used to count the formulas over a set $A$ of size at most $\kappa$: there are at most $\kappa$ of them.
3. A finite set has fewer than $\aleph_0$ elements. Apply part 2 of @lem:mtyp-one-variable with $\kappa = \aleph_0$ and $n = 2$.
:::

::: answer chk:mtyp-homogeneous
1. Let $\mathfrak{M}$ be an infinite set. By @thm:qelm-examples the theory $T_\infty$ eliminates quantifiers. So a map between subsets of $M$ is partial elementary if and only if it keeps the formulas $x = y$, that is, if and only if it is injective. Let $f \colon A \to M$ be injective with $\lvert A \rvert < \lvert M \rvert$, and $b \in M$. If $b \in A$, let $c = f(b)$. Otherwise choose $c \notin f(A)$, which exists since $\lvert f(A) \rvert < \lvert M \rvert$. Then $f \cup \{(b, c)\}$ is injective.
2. Universality gives elementary embeddings only for structures of size at most $\lvert M \rvert$. A larger $\mathfrak{N}$ has no injective map into $M$ at all.
3. Yes. The theory of dense orders without endpoints eliminates quantifiers (@thm:dfn-dlo-qe), so the maps that keep the order are partial elementary. The map $f$ keeps the order. Send $\frac{1}{2}$ to $6$ and $3$ to $8$; both extensions keep the order.
:::

::: answer chk:mtyp-big-model
1. The set $U$ is not small. Property 1 fails for it: $\mathbb{U}$ omits the type over $U$ of a new element.
2. The set $U \setminus A$, the set of the realizations of $p_A$, by part 1 of @thm:mtyp-automorphisms.
3. One step extends the map forth, so that its domain contains $M_\beta$, and the next extends it back, so that its range contains $M_{\beta + 1}$. The second step needs the target $\mathfrak{M}_{\beta + 2}$.
:::

::: answer chk:mtyp-examples
1. The algebraic closure of $\mathbb{F}_p(t)$ has the transcendence basis $\{t\}$, which is finite, so it is not saturated by @prop:mtyp-acf-saturated. The algebraic closure of $\mathbb{F}_p(t_1, t_2, \dots)$ has the infinite basis $\{t_1, t_2, \dots\}$, so it is saturated.
2. The set $\{n < x : n \in \mathbb{N}\}$ over $\mathbb{N}$. Each finite part has a solution, and no real number is larger than all natural numbers.
3. The number $\varepsilon^2$. The formula $x < 1$ is in $0^+$, so $0 < \varepsilon < 1$, and $\varepsilon^2 - \varepsilon^3 = \varepsilon^2 (1 - \varepsilon) > 0$.
:::

::: answer chk:mtyp-back-and-forth
1. Let $x = (0, 3)$ and $y = (0, 5)$. Then $S^k(x) = S^l(y)$ holds if and only if $k = l + 2$, and $S^k(x) < S^l(y)$ if and only if $k < l + 2$; for example $y = S^2(x)$ is in the type. For $(0, 3)$ and $(1, 2)$ the type says $S^k(x) < S^l(y)$ for all $k, l$. Each element of the second copy has the same quantifier-free type over $(0, 3)$, for example $d = (1, 7)$.
2. $\mathbb{Z} + \mathbb{Z}$ is not, since $\{0, 1\}$ has endpoints (part 3 of @thm:mtyp-discrete-orders). $\mathbb{R} \times \mathbb{Z}$ is, since $\mathbb{R}$ is dense without endpoints.
3. The formula $\exists z \, (x < z \wedge z < y)$ is not equivalent to a quantifier-free one. A quantifier-free formula in $x, y$ in the language $\{<\}$ is a Boolean combination of $x < y$, $y < x$ and $x = y$. The pairs $(0, 1)$ and $(0, 2)$ satisfy the same such formulas, but only the second satisfies the formula.
:::

## Exercises

::: solution exr:mtyp-empty-types
*An infinite set.* By @ex:mtyp-sets-spaces with $A = \emptyset$, the set $S_1(\emptyset)$ consists of the one type $p_\emptyset$. So all elements have the same type.

*The rational line.* By @prop:mtyp-cuts with $A = \emptyset$, the types over $\emptyset$ are the types $p_{L, U}$ of the cuts of $\emptyset$. The only cut is $(\emptyset, \emptyset)$, so there is exactly one type.
:::

::: solution exr:mtyp-naturals
A finite part mentions finitely many $n$, and $n_0 + 1$ satisfies it, where $n_0$ is the largest of them, or $0$ if there is none. So the set is a partial type over $\mathbb{N}$. An element $m \in \mathbb{N}$ fails the formula $m < x$, so $\mathbb{N}$ omits the type.
:::

::: solution exr:mtyp-successor
For $k \geq 0$ the type $\operatorname{tp}(k/\{0\})$ contains $x = S^k(0)$, and for $k < 0$ it contains $S^{-k}(x) = 0$. These types are all different, since $\mathbb{Z} \models S^k(0) \neq S^l(0)$ for $k \neq l$. We show that there is exactly one more type.

Let $\Sigma(x)$ be the set of the formulas $x \neq S^k(0)$ and $S^k(x) \neq 0$ for $k \geq 0$. A finite part has a solution, a large positive integer, so $\Sigma$ lies in a complete type over $\{0\}$. A type that contains no formula $x = S^k(0)$ and no formula $S^k(x) = 0$ contains $\Sigma$, since it is complete. So it remains to show that two types $p, q \supseteq \Sigma$ are equal.

By part 2 of @prop:mtyp-realize some $\mathfrak{N} \succcurlyeq (\mathbb{Z}, S)$ realizes $p$ by $b$ and $q$ by $c$. The sentences $\forall y \, \exists x \, S(x) = y$, $\forall x \, \forall y \, (S(x) = S(y) \to x = y)$ and $\forall x \, S^m(x) \neq x$ for $m \geq 1$ hold in $\mathbb{Z}$, so they hold in $\mathfrak{N}$. So $S$ is a bijection of $N$, and $N$ is the disjoint union of the chains $\{S^k(e) : k \in \mathbb{Z}\}$, each with $S^k(e) \neq S^l(e)$ for $k \neq l$. Since $b, c$ satisfy $\Sigma$, they do not lie in the chain of $0$.

Define $\sigma \colon N \to N$. If $c = S^m(b)$ for some $m \in \mathbb{Z}$, let $\sigma(S^k(b)) = S^{k + m}(b)$ on the chain of $b$. Otherwise let $\sigma(S^k(b)) = S^k(c)$ and $\sigma(S^k(c)) = S^k(b)$ on the two chains. Let $\sigma$ be the identity elsewhere. Then $\sigma$ is a bijection with $\sigma(S(y)) = S(\sigma(y))$, so an automorphism of $\mathfrak{N}$. It fixes $0$ and maps $b$ to $c$. An automorphism keeps the formulas over the points that it fixes, so $p = \operatorname{tp}(b/\{0\}) = \operatorname{tp}(c/\{0\}) = q$.
:::

::: solution exr:mtyp-finite
Let $M = \{m_1, \dots, m_r\}$, let $A \subseteq M$, and let $p \in S_1(A)$. Suppose that no $m_i$ realizes $p$. Choose $\varphi_i \in p$ with $\mathfrak{M} \models \neg \varphi_i(m_i)$. Then $\varphi_1 \wedge \dots \wedge \varphi_r$ is the conjunction of a finite part of $p$, and it has no solution in $M$. This contradicts the definition of a partial type. So each type over each $A \subseteq M$ is realized, and both conditions of @def:mtyp-saturated hold.
:::

::: solution exr:mtyp-finite-parameters
Let $A = \{a_1 < \dots < a_k\}$ and $p \in S_1(A)$. By @prop:mtyp-cuts, $p = \operatorname{tp}(a_i/A)$ for some $i$, or $p = p_{L, U}$ for a cut $(L, U)$ of $A$. In the first case $a_i$ realizes $p$. In the second case we find $c \in \mathbb{Q}$ that satisfies $\Sigma_{L, U}$. If $L$ and $U$ are not empty, take $c$ between $\max L$ and $\min U$, by density. If $L = \emptyset \neq U$, take $c < a_1$, and if $U = \emptyset \neq L$, take $c > a_k$; these exist since there are no endpoints. If $A = \emptyset$, take any $c$. Then $\operatorname{tp}(c/A)$ is a complete type that contains $\Sigma_{L, U}$, so it is $p_{L, U}$ by @prop:mtyp-cuts.
:::

::: solution exr:mtyp-count-cuts
By @prop:mtyp-cuts the elements of $S_1(\mathbb{Q})$ are the $\aleph_0$ types $\operatorname{tp}(q/\mathbb{Q})$ and one type for each cut $(L, U)$, and these are all different. A cut is fixed by $L \subseteq \mathbb{Q}$, so there are at most $2^{\aleph_0}$ cuts. So $\lvert S_1(\mathbb{Q}) \rvert \leq \aleph_0 + 2^{\aleph_0} = 2^{\aleph_0}$ (@prop:crd-max).

For each real number $r$ let $L_r = \{q \in \mathbb{Q} : q < r\}$ and $U_r = \mathbb{Q} \setminus L_r$. This is a cut. If $r < s$, a rational number lies between them, so it is in $L_s$ and not in $L_r$. So $r \mapsto (L_r, U_r)$ is injective, and there are at least $\lvert \mathbb{R} \rvert = 2^{\aleph_0}$ cuts (@prop:crd-continuum). So $\lvert S_1(\mathbb{Q}) \rvert = 2^{\aleph_0}$.
:::

::: solution exr:mtyp-closed-set
By @prop:mtyp-cuts, $0^+$ is the only type that contains $\Sigma_0$. So $\{0^+\} = [\Sigma_0]$, and it is closed by part 4 of @thm:mtyp-space. It is not open: @ex:mtyp-space-examples shows that each $[\varphi]$ with $\varphi \in 0^+$ contains the type over $\mathbb{Q}$ of a rational number, which is different from $0^+$.

Each realized type $\operatorname{tp}(q/\mathbb{Q})$ is isolated by $x = q$. So the set $D$ of the realized types is a union of open sets, and it is open. Let $O \neq \emptyset$ be open. It contains some nonempty basic set $[\varphi]$. A type $p \in [\varphi]$ is a partial type, so $\varphi$ has a solution $q \in \mathbb{Q}$. Then $\operatorname{tp}(q/\mathbb{Q}) \in [\varphi] \subseteq O$. So $O$ meets $D$, and $D$ is dense.
:::

::: solution exr:mtyp-one-point
We use the answer to the first question of @chk:mtyp-space: $[\varphi] \subseteq [\psi]$ if and only if $\mathfrak{M}_A \models \forall x \, (\varphi \to \psi)$.

Let $[\varphi] = \{p\}$, and let $\psi$ be a formula. If $\psi \in p$, then $[\varphi] \subseteq [\psi]$, so $\forall x \, (\varphi \to \psi)$ holds. If $\psi \notin p$, then $\neg \psi \in p$, and in the same way $\forall x \, (\varphi \to \neg \psi)$ holds.

Conversely, let $p, q \in [\varphi]$ and let $\psi$ be a formula. If $\forall x \, (\varphi \to \psi)$ holds, then $[\varphi] \subseteq [\psi]$, so $\psi \in p$ and $\psi \in q$. Otherwise $\forall x \, (\varphi \to \neg \psi)$ holds, and $\neg \psi$ lies in both. So $p$ and $q$ contain the same formulas, and $p = q$. With $[\varphi] \neq \emptyset$, the set $[\varphi]$ has exactly one point.
:::

::: solution exr:mtyp-constants
Let $A \subseteq M$ with $\lvert A \rvert < \kappa$, and let $p$ be a complete type over $A$ in $\mathfrak{M}_B$. Its formulas are $\mathcal{L}(B)$-formulas with parameters from $A$, that is, $\mathcal{L}$-formulas with parameters from $A \cup B$. Each finite part has a solution in $M$, and $p$ is complete over $A \cup B$. So $p \in S_1(A \cup B)$ in $\mathfrak{M}$. By @prop:crd-max, $\lvert A \cup B \rvert < \kappa$, since $\kappa$ is infinite. So $\mathfrak{M}$ realizes $p$.

The structure $(\mathbb{Q}, <)_{\mathbb{Q}}$ has $\aleph_0$ elements. Over $A = \emptyset$ it has the type $+\infty$ of @ex:mtyp-dlo-types, which says $q < x$ for each constant $q$. No rational number realizes it, so the structure is not saturated.
:::

::: solution exr:mtyp-vector-space
By @ex:mtyp-sets-spaces the types over $A$ are the types of the elements of $\langle A \rangle$, which are realized, and the type $q_A$, which is realized if and only if $\langle A \rangle \neq V$. So $V$ is saturated if and only if $\langle A \rangle \neq V$ for each $A \subseteq V$ with $\lvert A \rvert < \lvert V \rvert$.

Let $\dim V = \lvert V \rvert$, and let $\lvert A \rvert < \lvert V \rvert$. The span $\langle A \rangle$ has a basis inside $A$, so $\dim \langle A \rangle \leq \lvert A \rvert < \dim V$, and $\langle A \rangle \neq V$. So $V$ is saturated. Let $\dim V < \lvert V \rvert$. A basis $A$ of $V$ has $\lvert A \rvert < \lvert V \rvert$ and $\langle A \rangle = V$, so $V$ omits $q_A$ and is not saturated.

If $K$ is finite and $V$ is infinite, then $\dim V$ is infinite, since a space of finite dimension $d$ has $\lvert K \rvert^d$ elements. So $\lvert V \rvert = \max(\lvert K \rvert, \dim V) = \dim V$, and $V$ is saturated.
:::

::: solution exr:mtyp-ordered-field
Let $\Sigma(x) = \{0 < x\} \cup \{\underline{n} \cdot x < 1 : n \geq 1\}$, a set of formulas without parameters. A finite part mentions $n \leq N$ only. The element $c = 1/(2N)$ satisfies it, since $0 < c$ and $n c \leq \frac{1}{2} < 1$. So $\Sigma$ is a partial type over $\emptyset$, and by part 2 of @lem:mtyp-one-variable some $\varepsilon$ realizes it. Then $n \varepsilon < 1$, so $\varepsilon < 1/n$ for each $n \geq 1$.
:::

::: solution exr:mtyp-restriction
*$\pi$ is defined.* Each finite part of $\pi(p)$ is a finite part of $p$, so it has a solution, and the first $n$ coordinates of a solution solve it. For a formula $\varphi(x_1, \dots, x_n)$, one of $\varphi, \neg \varphi$ lies in $p$, so in $\pi(p)$. So $\pi(p) \in S_n(A)$.

*Continuous.* For a formula $\varphi(x_1, \dots, x_n)$ we have $\pi^{-1}([\varphi]) = \{p : \varphi \in p\}$, the basic set of $\varphi$ in $S_{n+1}(A)$.

*The image of a basic set.* Let $\varphi(x_1, \dots, x_{n+1})$ be a formula. If $\varphi \in p$, then $\exists x_{n+1} \, \varphi \in p$, since $\varphi \wedge \neg \exists x_{n+1} \, \varphi$ has no solution. So $\pi(p) \in [\exists x_{n+1} \, \varphi]$. Conversely, let $r \in S_n(A)$ contain $\exists x_{n+1} \, \varphi$. The set $r \cup \{\varphi\}$ is a partial type in $n + 1$ variables. A finite part follows from $\{\psi, \varphi\}$ with $\psi \in r$. The formula $\psi \wedge \exists x_{n+1} \, \varphi$ is in $r$, so it has a solution $b$, and some $c$ gives $\varphi(b, c)$. Then $(b, c)$ solves the finite part. A complete type $q \supseteq r \cup \{\varphi\}$ exists, as shown after @prop:mtyp-realize. Then $\pi(q) \supseteq r$, and two complete types with $\pi(q) \supseteq r$ are equal: a formula in $\pi(q) \setminus r$ would have its negation in $r \subseteq \pi(q)$. So $r = \pi(q)$ with $q \in [\varphi]$.

*Onto and open.* With $\varphi$ the formula $x_{n+1} = x_{n+1}$, the image of $S_{n+1}(A)$ is $[\exists x_{n+1} \, \varphi] = S_n(A)$. Each open set is a union of basic sets, and $\pi$ maps it to the union of their images, which are basic sets.
:::

::: solution exr:mtyp-algebraic-numbers
*Homogeneous.* The field $\overline{\mathbb{Q}}$ is countable (Section 7.8), so we must extend partial elementary maps $f$ with finite domain $A = \{a_1, \dots, a_m\}$. For $g \in \mathbb{Q}[y_1, \dots, y_m]$ the formula $g(a) = 0$ becomes a formula without parameters after we multiply by a common denominator, so $g(a) = 0$ if and only if $g(f(a)) = 0$. So $g(a) \mapsto g(f(a))$ is a well-defined isomorphism of rings from $\mathbb{Q}[a]$ onto $\mathbb{Q}[f(a)]$. It extends to the fields of fractions $\mathbb{Q}(a) \to \mathbb{Q}(f(a))$ (@thm:idom-fraction-field). By @thm:aclo-uniqueness, with $L = C = \overline{\mathbb{Q}}$, it extends to a homomorphism $\tau \colon \overline{\mathbb{Q}} \to \overline{\mathbb{Q}}$, and $\tau$ is an isomorphism, since $\overline{\mathbb{Q}}$ is algebraic over $\mathbb{Q}(f(a))$. For $b \in \overline{\mathbb{Q}}$ let $c = \tau(b)$. The map $f \cup \{(b, c)\}$ is a restriction of the automorphism $\tau$, so it is partial elementary.

*Not saturated.* This is the case $B = \emptyset$ of @prop:mtyp-acf-saturated. Directly: the set $\{g(x) \neq 0 : g \in \mathbb{Z}[x], g \neq 0\}$ is a partial type over $\emptyset$, since finitely many nonzero polynomials have finitely many roots. Each element of $\overline{\mathbb{Q}}$ is algebraic, so none realizes it.
:::

::: solution exr:mtyp-dense-aleph-one
Let $A \subseteq M$ be countable. The set $\{a < x : a \in A\}$ is a partial type over $A$: a finite part has a solution above its largest parameter, since $M$ has no last element. By part 2 of @lem:mtyp-one-variable with $\kappa = \aleph_1$, some element realizes it, and it is an upper bound of $A$.

Let $A, B$ be countable with $a < b$ for all $a \in A$ and $b \in B$. If $B = \emptyset$, use the first part. If $A = \emptyset$, use the first part for the reversed order. Otherwise let $\Sigma = \{a < x : a \in A\} \cup \{x < b : b \in B\}$. A finite part has a largest lower bound $a_0$ and a smallest upper bound $b_0$, with $a_0 < b_0$. Density gives an element between them, and it solves the finite part; if one kind of bound is missing, use that there are no endpoints. So $\Sigma$ is a partial type over the countable set $A \cup B$, and an element realizes it.
:::

::: solution exr:mtyp-definable-size
Let $\lambda = \lvert M \rvert$. By @prop:crd-max, $\lvert X \rvert \leq \lvert M^n \rvert = \lambda$. Suppose $\lvert X \rvert < \lambda$, and let $X$ be defined by $\varphi(x, e)$ with a tuple $e$ in $M$. Let
$$ \Sigma(x) = \{\varphi(x, e)\} \cup \{x \neq a : a \in X\} , $$
where $x \neq a$ stands for $x_1 \neq a_1 \vee \dots \vee x_n \neq a_n$. A finite part excludes finitely many points of the infinite set $X$, so it has a solution. The parameters are $e$ and the coordinates of the members of $X$. Since $X$ is infinite, they form a set of size at most $\lvert X \rvert < \lambda$. The model is saturated, so it is $\lambda$-saturated, and part 2 of @lem:mtyp-one-variable gives a realization $c$. Then $c \in X$ and $c \neq a$ for each $a \in X$, a contradiction.
:::

::: solution exr:mtyp-prime-cones
For $p \in S_n(R)$ let $P_p = \{f \in R[x] : (f(x) \geq 0) \in p\}$.

*$P_p$ is a prime cone.* Let $b$ realize $p$ in an elementary extension $S$ of $R$. Then $P_p = \{f : f(b) \geq 0\}$. The order of $S$ gives $P_p + P_p \subseteq P_p$, $P_p P_p \subseteq P_p$, $P_p \cup (-P_p) = R[x]$, $f^2 \in P_p$ and $-1 \notin P_p$. The set $P_p \cap (-P_p) = \{f : f(b) = 0\}$ is the kernel of the homomorphism $f \mapsto f(b)$ into the field $S$, so it is a prime ideal. For $c \in R$ the sentence $c \geq 0$ lies in $p$ if and only if it holds in $R$, so $P_p \cap R = R_{\geq 0}$.

*Injective.* An atomic formula over $R$ in $x$ says $f(x) = 0$ or $f(x) > 0$ for some $f \in R[x]$, after we move all terms to one side. Here $f(x) = 0$ lies in $p$ if and only if $f \in P_p \cap (-P_p)$, and $f(x) > 0$ lies in $p$ if and only if $f \notin -P_p$. By @thm:rcfm-tarski each formula over $R$ is equivalent in $R$ to a quantifier-free formula over $R$. So $P_p$ decides each formula of $p$, and $P_p = P_q$ implies $p = q$.

*Onto.* Let $P$ be a prime cone with $P \cap R = R_{\geq 0}$, and $\mathfrak{p} = P \cap (-P)$. In the domain $D = R[x]/\mathfrak{p}$ let $\bar{f} \geq 0$ mean $f \in P$. This does not depend on $f$: if $f \in P$ and $g - f \in \mathfrak{p} \subseteq P$, then $g \in P + P \subseteq P$. The positive elements $\bar{f} \neq 0$ with $f \in P$ are closed under $\cdot$, since $\mathfrak{p}$ is prime. They are closed under $+$ too: if $f, g \in P$ and $f + g \in \mathfrak{p}$, then $-f = g - (f + g) \in P$, so $f \in \mathfrak{p}$. Each $\bar{f}$ is positive, $0$ or negative, and exactly one holds. So $D$ is an ordered domain. On the field of fractions $F$ (@thm:idom-fraction-field) let $u / v > 0$ mean $u v > 0$. As in @ex:rcfm-infinite, this does not depend on $u$ and $v$, and it orders $F$. For $c \in R$, $c \in \mathfrak{p}$ gives $c \geq 0$ and $-c \geq 0$, so $c = 0$. So $R$ lies in $F$, and its order is the order of $F$ restricted, since $P \cap R = R_{\geq 0}$.

Let $S$ be a real closure of $F$ (@thm:rcfm-real-closure). Then $R \subseteq S$ are real closed, so $R \preccurlyeq S$ by part 2 of @cor:rcfm-decidable. Let $b = (\bar{x}_1, \dots, \bar{x}_n) \in S^n$ and $p = \operatorname{tp}(b/R)$, a type in $S_n(R)$ by @rem:mtyp-extension-types. Then $f(b) = \bar{f}$, so $f(b) \geq 0$ if and only if $f \in P$. So $P_p = P$.
:::

::: solution exr:mtyp-svenonius
1. Suppose that the theorem fails. Let $\Phi$ be the set of all $\mathcal{L}$-formulas in $x = (x_1, \dots, x_k)$, and let $\Gamma = T' \cup \{\neg \forall x \, (R(x) \leftrightarrow \varphi(x)) : \varphi \in \Phi\}$. A finite part of $\Gamma$ names finitely many $\varphi_1, \dots, \varphi_m$. Since the theorem fails for them, some model of $T'$ has no $\varphi_i$ that defines $R$, and it is a model of the finite part. By compactness $\Gamma$ has a model $\mathfrak{M}'$. Its theory $T''$ is complete and contains $T'$, so each model of $T''$ has the property of the assumption. In no model of $T''$ does an $\mathcal{L}$-formula define $R$.

2. Let $\mathfrak{N}'$ be a $\kappa$-saturated $\mathcal{L}'$-structure, $A \subseteq N$ with $\lvert A \rvert < \kappa$, and $p$ a complete type over $A$ in the reduct $\mathfrak{N}$. The formulas of $p$ are $\mathcal{L}'(A)$-formulas, and each finite part has a solution. So $p$ is a partial type in $\mathfrak{N}'$, and by part 2 of @lem:mtyp-one-variable some element realizes it. So $\mathfrak{N}$ is $\kappa$-saturated.

3. Let $\kappa \geq \lvert \mathcal{L}' \rvert$. Build $\mathfrak{U}' \succcurlyeq \mathfrak{M}'$ as in the proof of @thm:mtyp-big-model, as the union of a chain $(\mathfrak{M}'_\alpha)_{\alpha < \kappa^+}$ in which $\mathfrak{M}'_{\alpha + 1}$ is $\lvert M_\alpha \rvert^+$-saturated. The $\mathcal{L}$-reducts form an elementary chain with union $\mathfrak{U}'|_{\mathcal{L}}$, since each $\mathcal{L}$-formula is an $\mathcal{L}'$-formula. By step 2 the reduct of $\mathfrak{M}'_{\alpha + 1}$ is $\lvert M_\alpha \rvert^+$-saturated. The proof of property 2 uses only these facts, so it applies to the reducts. Each partial elementary map of $\mathfrak{U}'|_{\mathcal{L}}$ with a domain of size at most $\kappa$ extends to an automorphism of $\mathfrak{U}'|_{\mathcal{L}}$.

4. Suppose that no $a, b \in U^k$ have the same $\mathcal{L}$-type over $\emptyset$ with $R(a)$ and $\neg R(b)$. For each $a$ with $R(a)$, the set $\operatorname{tp}_{\mathcal{L}}(a) \cup \{\neg R(x)\}$ is not realized in $\mathfrak{U}'$. This $\mathfrak{U}'$ is $\kappa^+$-saturated, so by part 2 of @lem:mtyp-one-variable the set is not a partial type. So some $\theta_a \in \operatorname{tp}_{\mathcal{L}}(a)$ has $\mathfrak{U}' \models \forall x \, (\theta_a \to R(x))$. The set $\{R(x)\} \cup \{\neg \theta_a : \mathfrak{U}' \models R(a)\}$ is not realized either: a realization $c$ has $R(c)$ and $\neg \theta_c(c)$. So it is not a partial type, and $\mathfrak{U}' \models \forall x \, (R(x) \to \theta_{a_1} \vee \dots \vee \theta_{a_m})$ for some $a_1, \dots, a_m$. Then $\theta_{a_1} \vee \dots \vee \theta_{a_m}$ defines $R$ in $\mathfrak{U}' \models T''$, against step 1.

So there are such $a$ and $b$. The map $a \mapsto b$ is partial elementary in $\mathfrak{U}'|_{\mathcal{L}}$ with a finite domain, and by step 3 it extends to an automorphism $\sigma$ of $\mathfrak{U}'|_{\mathcal{L}}$. By the assumption $\sigma$ maps $R$ onto itself, so $R(a)$ gives $R(b)$, a contradiction.
:::

::: solution exr:mtyp-lean
By compactness `p` has a model `N`. The complete theory of `N` in the language with constants is a complete type that contains `p`, and Mathlib gives a model of `T` that realizes it. The proof was checked with Lean and Mathlib on our test machine.

```lean
import Mathlib.ModelTheory.Types

open FirstOrder FirstOrder.Language

universe u v w

theorem F8.mtyp_realize {L : Language.{u, v}} (T : L.Theory) {α : Type w}
    (p : L[[α]].Theory) (hT : (L.lhomWithConstants α).onTheory T ⊆ p)
    (hp : p.IsFinitelySatisfiable) :
    ∃ q : T.CompleteType α, p ⊆ (q : L[[α]].Theory) ∧
      ∃ M : Theory.ModelType.{u, v, max u v w} T, q ∈ T.realizedTypes M α := by
  have hs : p.IsSatisfiable := Theory.isSatisfiable_iff_isFinitelySatisfiable.2 hp
  let N := hs.some
  let q : T.CompleteType α :=
    ⟨L[[α]].completeTheory N,
      fun φ hφ => Theory.realize_sentence_of_mem p (hT hφ),
      completeTheory.isMaximal _ N⟩
  exact ⟨q, fun φ hφ => Theory.realize_sentence_of_mem p hφ,
    Theory.exists_modelType_is_realized_in T q⟩
```
:::
