---
title: Solutions
---

## Check yourself

::: answer chk:dfn-definable
1. The formula $\exists y \, (y < x \wedge \forall z \, (z < x \to z = y))$ says that exactly one element lies below $x$. It defines $\{1\}$.
2. The set $\{0\}$ is defined by $x + x = x$. The set $\{1\}$ is not definable without parameters: the automorphism $x \mapsto -x$ maps $1$ to $-1$, so by @thm:dfn-automorphism a definable set that contains $1$ contains $-1$.
3. The language is countable, so there are countably many formulas (@lem:henk-formulas-countable). Each definable element $a$ is defined by some formula $\varphi(x)$, and a formula defines at most one element in this way. So there are at most countably many definable elements, and the uncountable set $A$ has an element that is not definable.
:::

::: answer chk:dfn-theories
1. No. The sentence $\forall x \, (x = x)$ is true in each structure, so $\emptyset \models \forall x \, (x = x)$, but it is not in $\emptyset$. The set $\operatorname{Cn}(\emptyset)$ is the set of sentences of $\mathcal{L}$ that are true in all $\mathcal{L}$-structures.
2. $\operatorname{Th}(\mathbb{Z}, <)$ is complete by @prop:dfn-th-complete. The theory of linear orders is not: it decides neither $\exists x \, \forall y \, (x = y \vee x < y)$ nor its negation.
3. $\operatorname{Cn}(T) \subseteq \operatorname{Cn}(T')$ since $T \subseteq T'$. Let $T' \models \sigma$. If $T \not\models \sigma$, then $T \models \neg \sigma$ by completeness, so $T' \models \neg \sigma$ and $T'$ has no model. So $T \models \sigma$.
:::

::: answer chk:dfn-categoricity
1. Nothing lies between $0$ and $1$. The density axiom $\forall x \, \forall y \, (x < y \to \exists z \, (x < z \wedge z < y))$ fails.
2. Yes, by @thm:dfn-cantor. Both are countable models of $\mathrm{DLO}$.
3. A structure is a nonempty set, and any bijection between two sets is an isomorphism. So two models of the same infinite size are isomorphic. The sentence $\forall x \, \forall y \, (x = y)$ is true in a set with one element and false in a set with two, so $T$ decides neither it nor its negation. The hypothesis that fails is that $T$ has no finite models.
:::

::: answer chk:dfn-ef-games
1. The rank is $1 + \max(1, 2) = 3$.
2. Spoiler wins. In round $1$ he plays the middle point $2$ of $L_3$. If Duplicator answers $1$ in $L_2$, Spoiler plays $1$ in $L_3$, below $2$, and $L_2$ has nothing below $1$. If Duplicator answers $2$, Spoiler plays $3$ in $L_3$, and $L_2$ has nothing above $2$.
3. After one round the map $\{(a, b)\}$ has one point. The conditions $a = a$, $b = b$ hold, and $a < a$ and $b < b$ both fail, so it is a partial isomorphism.
:::

::: answer chk:dfn-qe
1. A model of $\mathrm{DLO}$ has no least element, and below the smaller of $x$ and $z$ there is an element. So the formula is equivalent to $\neg \bot$. The algorithm gives the same: there are no upper bounds of $y$, so no condition remains.
2. No. The formula is false at $(0, 1)$ and true at $(0, 2)$. An atomic formula in $x, y$ is one of $x < y$, $y < x$, $x = y$, $x < x$, $y < y$, $x = x$, $y = y$, and each has the same truth value at $(0, 1)$ and at $(0, 2)$. So each formula without quantifiers does too.
3. The even numbers are defined by $\exists y \, (y + y = x)$. The set of powers of $2$ is not periodic from any point on, since the gap between $2^k$ and $2^{k + 1}$ grows. By @prop:dfn-presburger-periodic it is not definable.
:::

::: answer chk:dfn-interpretations
1. The pairs $(a, b)$ with $a - b = -2$, that is, $(0, 2), (1, 3), (2, 4)$ and so on.
2. Each complex number is $a + i b$ for exactly one pair $(a, b)$ of real numbers, so the map $h$ is injective on $\mathbb{R}^2$.
3. With $\delta$ equal to $x_1 = x_1$ and the formula for the order from @ex:dfn-z-in-n, the translation is
$$
\forall y_1 \, \forall y_2 \, \big( y_1 = y_1 \to \exists z_1 \, \exists z_2 \, ( z_1 = z_1 \wedge \exists w \, (\neg (w = w + w) \wedge y_1 + z_2 + w = y_2 + z_1) ) \big) .
$$
:::

::: answer chk:dfn-ax-grothendieck
1. If $a < b$ then $a^3 < b^3$, so the map is injective. Suppose $(p / q)^3 = 2$ with $p, q$ integers without a common prime factor. Then $p^3 = 2 q^3$, so $p$ is even, $8$ divides $2 q^3$, and $q$ is even, a contradiction. So $2$ is not in the image. The field $\mathbb{Q}$ is not algebraically closed, so it is not a model of $\mathrm{ACF}_0$, and the step from $\mathrm{ACF}_0$ to a field fails.
2. The monomials of degree at most $2$ in one variable are $1, x, x^2$, so
$$
\forall c_1 \, \forall c_2 \, \forall c_3 \, \big( \forall x \, \forall y \, (c_1 + c_2 x + c_3 x x = c_1 + c_2 y + c_3 y y \to x = y) \to \forall z \, \exists x \, (c_1 + c_2 x + c_3 x x = z) \big) .
$$
3. In the proof of @lem:dfn-lefschetz, in the step from (2) to (3), through @cor:lsk-compactness-consequence. The step from (4) to (2) uses it again through the step from (2) to (3).
:::

## Exercises

::: solution exr:dfn-small-definable
1. The element $0$ is defined by $\forall y \, \neg (y < x)$, and each element by $\delta_k$ of @ex:dfn-n-order. A set $\{a_1, \dots, a_r\}$ is defined by $\delta_{a_1}(x) \vee \dots \vee \delta_{a_r}(x)$, and $\emptyset$ by $\neg (x = x)$.
2. The rotation $i \mapsto i + 1$ modulo $4$ is an automorphism of $C_4$. By @thm:dfn-automorphism a definable set $X$ is mapped onto itself. If $X$ contains a vertex, it contains all four.
3. The automorphisms that fix $0$ are the identity and the map that exchanges $1$ and $3$. So a definable set with parameter $0$ is a union of the sets $\{0\}$, $\{2\}$ and $\{1, 3\}$. Each such union is definable: $\{0\}$ by $x = c$, $\{1, 3\}$ by $E(x, c)$, $\{2\}$ by $\neg (x = c) \wedge \neg E(x, c)$, and unions by disjunctions. So there are $8$ such sets.
:::

::: solution exr:dfn-which-complete
1. Complete, by @prop:dfn-th-complete.
2. Not complete: a least element exists in $(\mathbb{N}, <)$ and not in $(\mathbb{Z}, <)$.
3. Complete: its models are the sets with one element, any two of them are isomorphic, so they are elementarily equivalent, and @prop:dfn-complete-iff-equivalent applies.
4. Not complete, by @chk:dfn-categoricity.
5. Complete, by @prop:dfn-acf-complete.
6. Not complete: $\exists x \, (x \cdot x = 1 + 1)$ is true in $\mathbb{R}$ and false in $\mathbb{Q}$.
:::

::: solution exr:dfn-two-rounds
1. In round $1$ Duplicator answers any point. In round $2$, if Spoiler plays the point chosen before, Duplicator answers its partner. If Spoiler plays below it, Duplicator answers any point below the partner, and above in the same way. Neither order has endpoints, so the answer exists, and the two pairs form a partial isomorphism.
2. Spoiler plays $0$ and then $1$ in $\mathbb{Z}$. Duplicator must answer with rationals $q < q'$, or she has lost. In round $3$ Spoiler plays $(q + q') / 2$ in $\mathbb{Q}$. Duplicator needs an integer strictly between $0$ and $1$, and there is none.
3. The density sentence $\forall x \, \forall y \, (x < y \to \exists z \, (x < z \wedge z < y))$ has rank $3$. It is true in $\mathbb{Q}$ and false in $\mathbb{Z}$. Spoiler's first two moves are values of $x$ and $y$ that make it false in $\mathbb{Z}$, and his third move is a value of $z$ in $\mathbb{Q}$ that has no partner.
:::

::: solution exr:dfn-real-order
$\{0\}$ is defined by $x + x = x$, and $\{1\}$ by $x \cdot x = x \wedge \neg (x + x = x)$. Since a real number is $\geq 0$ if and only if it is a square, $a \leq b$ holds if and only if $\exists z \, (b = a + z \cdot z)$ holds at $(a, b)$. By @thm:dfn-automorphism with $n = 2$, an automorphism $\pi$ satisfies $a \leq b$ if and only if $\pi(a) \leq \pi(b)$.
:::

::: solution exr:dfn-evens-z
The map $x \mapsto x + 1$ is an automorphism of $(\mathbb{Z}, <)$. It maps the even numbers onto the odd numbers, so by @thm:dfn-automorphism the set of even numbers is not definable without parameters. In $(\mathbb{Z}, +)$ the formula $\exists y \, (y + y = x)$ defines it. The automorphisms $x \mapsto x + c$ show that $\emptyset$ and $\mathbb{Z}$ are the only subsets of $\mathbb{Z}$ that are definable in $(\mathbb{Z}, <)$ without parameters.
:::

::: solution exr:dfn-infinite-sets
A model of $T$ is an infinite set. Two sets of the same size are in bijection, and in the empty language a bijection is an isomorphism. So $T$ is categorical in each infinite size. It has a model, $\mathbb{N}$, and no finite model. The language is countable, so $T$ is complete by @thm:dfn-vaught. By @prop:dfn-complete-iff-equivalent, $\operatorname{Th}(\mathbb{N}) = \operatorname{Cn}(T) = T$.
:::

::: solution exr:dfn-z-plus-z
Let $d(u, v)$ be the distance in $\mathbb{Z}$, and in $\mathbb{Z} + \mathbb{Z}$ let $d(u, v)$ be the distance when $u$ and $v$ lie in the same copy and $\infty$ otherwise. Duplicator keeps the property of the proof of @prop:dfn-linear-orders-rank after round $i$: chosen points are in the same order as their partners, and the distances agree or are both at least $2^{n - i}$. No sentinels are needed. If Spoiler plays $x$ between the nearest chosen points $u < v$, Duplicator answers as in that proof. If $x$ lies below all chosen points, she answers at the same distance below the least partner if $x$ is nearer than $e = 2^{n - i - 1}$ to it, and at distance $e$ below it otherwise. Both orders have no endpoints, so these points exist. Distances in $\mathbb{Z} + \mathbb{Z}$ between the copies are $\infty$, which is at least each bound, so the case analysis goes through. After round $n$ the chosen points form a partial isomorphism. By @thm:dfn-ef, $(\mathbb{Z}, <) \equiv_n \mathbb{Z} + \mathbb{Z}$ for each $n$, and each sentence has some rank $n$. So $(\mathbb{Z}, <) \equiv \mathbb{Z} + \mathbb{Z}$.
:::

::: solution exr:dfn-finite-structure
Let $A = \{a_1, \dots, a_m\}$ with the $a_i$ distinct. Let $\Delta(x_1, \dots, x_m)$ be the conjunction of the following formulas that hold in $\mathfrak{A}$ at $a_1, \dots, a_m$. They are $R(x_{i_1}, \dots, x_{i_r})$ or its negation for each relation symbol $R$; $f(x_{i_1}, \dots, x_{i_r}) = x_j$ for each function symbol $f$; and $c = x_j$ for each constant $c$. Since $\mathcal{L}$ and $m$ are finite, there are finitely many such formulas. Let
$$
\sigma = \exists x_1 \cdots \exists x_m \, \Big( \textstyle\bigwedge_{i < j} \neg (x_i = x_j) \wedge \forall y \, \textstyle\bigvee_{i} y = x_i \wedge \Delta \Big) .
$$
$\mathfrak{A} \models \sigma$ with $x_i = a_i$. If $\mathfrak{B} \models \sigma$ with witnesses $b_1, \dots, b_m$, then $a_i \mapsto b_i$ is a bijection, and $\Delta$ says that it keeps relations, functions and constants. So $\mathfrak{B} \cong \mathfrak{A}$. Each model of $\operatorname{Th}(\mathfrak{A})$ satisfies $\sigma$, so it is isomorphic to $\mathfrak{A}$. If $\mathfrak{B} \equiv \mathfrak{A}$ is finite, then $\mathfrak{B} \models \sigma$ and $\mathfrak{B} \cong \mathfrak{A}$.
:::

::: solution exr:dfn-z-not-categorical
By @exr:dfn-z-plus-z, $\mathbb{Z} + \mathbb{Z}$ is a model of $\operatorname{Th}(\mathbb{Z}, <)$, and it is countable. In $\mathbb{Z}$ only finitely many elements lie between any two elements. In $\mathbb{Z} + \mathbb{Z}$ infinitely many lie between $(0, 0)$ and $(1, 0)$. An isomorphism keeps this property, so the two orders are not isomorphic. There is no contradiction: @thm:dfn-vaught says that categoricity gives completeness, not the converse.
:::

::: solution exr:dfn-compute
The program prints the table of the largest number of rounds that Duplicator wins, with $4$ on the diagonal. Off the diagonal the entry is $1$ when $\min(m, k) \leq 2$, it is $2$ when $3 \leq \min(m, k) \leq 6$, and it is $3$ when $\min(m, k) \geq 7$. So for $m \neq k$ the entry is the largest $n$ with $\min(m, k) \geq 2^n - 1$, that is, $\lfloor \log_2 (\min(m, k) + 1) \rfloor$. The upper bound is @exr:dfn-linear-orders-sharp, and the lower bound is @prop:dfn-linear-orders-rank. On the path with $4$ vertices and $C_4$, Duplicator wins $2$ rounds: in both graphs each vertex has a neighbour and a different vertex that is not a neighbour. Spoiler wins $3$ rounds by an end of the path, which has one neighbour, and the sentence $\exists x \, \exists y \, (E(x, y) \wedge \forall z \, (E(x, z) \to z = y))$ of rank $3$ shows this. The tests of examples/F2/efgame check both results.
:::

::: solution exr:dfn-embed-q
List $A$ as $a_0, a_1, a_2, \dots$. Define $h(a_k)$ by recursion on $k$. The map $\{(a_i, h(a_i)) : i < k\}$ keeps the order. $\mathbb{Q}$ is dense and has no endpoints, so there is a rational $q$ with the same position relative to $h(a_0), \dots, h(a_{k - 1})$ as $a_k$ has relative to $a_0, \dots, a_{k - 1}$. This is the forth half of the proof of @lem:dfn-extension, which uses only these properties of the order on the right. Let $h(a_k) = q$. Then $h$ keeps the order, and since the order is strict, $h$ is injective.
:::

::: solution exr:dfn-dlo-completions
1. Let $M$ be a countable model, and let $M'$ be $M$ without its endpoints. If $a < b$ in $M$, there is an element between them, and it is not an endpoint, so $M' \neq \emptyset$. $M'$ is dense. It has no least element: below $m \in M'$ there is the least element of $M$, if it exists, and density gives an element of $M'$ in between. If $M$ has no least element, an element below $m$ is in $M'$. In the same way $M'$ has no greatest element. By @thm:dfn-cantor, $M' \cong \mathbb{Q} \cap (0, 1)$. Extend the isomorphism by mapping the least element of $M$ to $0$ and the greatest to $1$, when they exist.
2. Let $\lambda$ say that there is a least element and $\gamma$ that there is a greatest. Let $T_{\pm \pm}$ be $\operatorname{Cn}(T_0 \cup \{\pm \lambda, \pm \gamma\})$ for the four choices of signs. Each has a model by part 1, no finite model, and is countably categorical by part 1. By @thm:dfn-vaught each is complete. They are different, since they differ on $\lambda$ or $\gamma$. A complete extension $T'$ of $T_0$ decides $\lambda$ and $\gamma$, so it contains one $T_{\pm \pm}$, and by @chk:dfn-theories it equals it. So there are exactly four.
:::

::: solution exr:dfn-linear-orders-sharp
We prove the claim of the hint. The game inside the intervals means that the ends are matched, and a point played outside an interval by Spoiler is never needed. If Duplicator answers inside an interval with a point outside the matching interval, or on an end, she loses at once.

For $n = 0$ there is nothing to prove, since $g, g' \geq 1$. Let the claim hold for $n$, and let $g < g'$ with $g < 2^{n + 1}$. If $g < 2^n$, Spoiler wins in $n$ rounds by the claim for $n$. Otherwise $2^n \leq g < g'$, and Spoiler plays the point $u' + 2^n$ of the longer interval. It lies inside, since $g' > 2^n$. Duplicator answers $u + s$ with $1 \leq s \leq g - 1$.

- If $s < 2^n$, the left parts have lengths $s \neq 2^n$ with $\min = s < 2^n$.
- If $s \geq 2^n$, the right parts have lengths $g - s$ and $g' - 2^n$. Here $g - s \leq g - 2^n < g' - 2^n$ and $g - s \leq 2^{n + 1} - 1 - 2^n < 2^n$.

In both cases Spoiler wins the remaining $n$ rounds by the claim for $n$, played in those parts.

For the exercise, add $0$ and $m + 1$ to $L_m$, and $0$ and $k + 1$ to $L_k$. The lengths $m + 1 \neq k + 1$ satisfy $m + 1 < 2^n$, so Spoiler wins $n$ rounds.
:::

::: solution exr:dfn-infinite-sets-qe
By @lem:dfn-qe-one it suffices to treat $\exists y \, \psi$ with $\psi$ a conjunction of literals. Literals without $y$ move out of the scope of $\exists y$. A literal $y = y$ can be dropped, and $\neg (y = y)$ makes $\psi$ equivalent to $\bot$. If some conjunct is $y = x_i$, then $\exists y \, \psi$ is equivalent to the formula $\psi$ with $x_i$ put for $y$. Otherwise $\psi$ is a conjunction of formulas $\neg (y = x_i)$, and in an infinite set such a $y$ always exists, so $\exists y \, \psi$ is equivalent to $\neg \bot$. So $T$ has quantifier elimination. A formula without quantifiers in $x$ with parameters $c_1, \dots, c_k$ is built from $x = c_i$, $c_i = c_j$ and truth values. So it defines a Boolean combination of the sets $\{c_i\}$, which is finite or has finite complement. Conversely, $\{c_1, \dots, c_k\}$ is defined by $x = c_1 \vee \dots \vee x = c_k$ and its complement by the negation.
:::

::: solution exr:dfn-ax-frobenius
1. The sentence $1 + 1 = 0$.
2. In characteristic $p$ the binomial coefficients $\binom{p}{i}$ with $0 < i < p$ are $0$, so $(a - b)^p = a^p - b^p$. If $a^p = b^p$, then $(a - b)^p = 0$, and a field has no nonzero element with a power equal to $0$, so $a = b$. The map is a polynomial map of degree $p$ in one variable. By @lem:dfn-ax-closure it is surjective, so each element of $K_p$ is a $p$-th power.
3. Injectivity holds as in part 2. Suppose $t = (g / h)^p$ with polynomials $g$ and $h \neq 0$. Then $t \cdot h^p = g^p$. The degree on the left is $1 + p \deg h$, which leaves the remainder $1$ when divided by $p$, and the degree on the right is $p \deg g$, which leaves the remainder $0$. This is a contradiction.
:::

::: solution exr:dfn-vaught
Vaught's test asks for a theory with no finite models that is categorical in some infinite size at least the size of the language. For a countable language this is @thm:dfn-vaught. For the theory $T$ of the exercise, take a finite partial isomorphism $p$ that keeps $<$ and $P$, and a new point $a$. Let $a$ lie between two points of the domain. The matching interval of the other model contains a point with $P$ and a point without $P$. Take one with the same value of $P$ as $a$. Let $a$ lie above all points of the domain. The other model has no endpoints, so it has a point above the image of the largest one, and between them there are points with and without $P$. The case below is the same. So the extension step of @lem:dfn-extension holds for $T$, and the proof of @thm:dfn-cantor gives that $T$ is countably categorical. $T$ has a model: $\mathbb{Q}$ with $P$ the set of rationals whose denominator is a power of $2$. The models of $T$ are infinite, so $T$ is complete by @thm:dfn-vaught.
:::

::: solution exr:dfn-ehrenfeucht
1. Let $\mathfrak{A}$ and $\mathfrak{B}$ be models of $\mathrm{DLO}$. By @lem:dfn-extension Duplicator can extend each finite partial isomorphism by any point of either side, so she wins the game of $n$ rounds for each $n$. By @thm:dfn-ef, $\mathfrak{A} \equiv_n \mathfrak{B}$ for each $n$, so $\mathfrak{A} \equiv \mathfrak{B}$.
2. Use the strategy of @exr:dfn-z-plus-z with one sentinel: the least element $0$ of $\mathbb{N}$ is matched with the least element of $\mathbb{N} + \mathbb{Z}$ before the game. The distance between a point of $\mathbb{N}$ and a point of the copy of $\mathbb{Z}$ is $\infty$. Both orders have no greatest element, so answers above all chosen points exist, and below the least chosen point the sentinel bounds the gap as in @prop:dfn-linear-orders-rank. So Duplicator wins $n$ rounds for each $n$, and @thm:dfn-ef gives $(\mathbb{N}, <) \equiv \mathbb{N} + \mathbb{Z}$.
:::

::: solution exr:dfn-langford
Terms are variables and the constants $b$ and $e$. By @lem:dfn-qe-one and the normal form of @alg:dfn-dlo-qe, it suffices to remove $\exists y$ from a conjunction of formulas $u < y$, $y < v$ and $y = w$, where $u, v, w$ are variables or constants other than $y$. A conjunct $y < y$ gives $\bot$. If some conjunct is $y = w$, put $w$ for $y$. Otherwise let $U$ be the set of lower bounds $u$ and $V$ the set of upper bounds $v$. Then $\exists y \, \psi$ is equivalent in $T$ to
$$
\textstyle\bigwedge_{u \in U, \, v \in V} u < v \ \wedge \ \textstyle\bigwedge_{u \in U} u < e \ \wedge \ \textstyle\bigwedge_{v \in V} b < v .
$$
If $U$ and $V$ are both nonempty, density gives $y$ between the largest $u$ and the least $v$. If $V$ is empty, $y = e$ works when each $u < e$, and no $y$ exists when some $u$ equals $e$. The case of $U$ empty is the same with $b$. So $T$ has quantifier elimination.

Without the constants, an atomic formula whose only variable is $x$ is $x = x$ or $x < x$, so a formula without quantifiers in $x$ defines $\emptyset$ or the whole universe. The formula $\forall y \, (x = y \vee x < y)$ defines the set whose only element is the least element, which is neither in a model with at least two elements.
:::
