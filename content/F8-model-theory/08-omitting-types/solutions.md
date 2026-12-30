---
title: Solutions
---

## Check yourself

::: answer chk:omty-opening
1. Let $\varphi(x)$ be $x = \bar{3}$. It has exactly one solution in each model of $T$. The sentence $\bar{2} < \bar{3}$ is true in $\mathfrak{N}$, so it lies in $T$, and $T \models \forall x \, (x = \bar{3} \to \bar{2} < x)$.
2. A finite part $\{x \neq \bar{n} : n \in F\}$ has a solution in $\mathfrak{N}$, a number outside the finite set $F$. By the remark after @def:omty-isolated, the set is a partial type of $T$. Each $n \in \mathbb{N}$ fails the formula $x \neq \bar{n}$, so $\mathfrak{N}$ omits the set.
3. Let $\psi(x_1, \dots, x_k)$ be any formula and $n_1, \dots, n_k \in \mathbb{N}$. Then $\mathfrak{N} \models \psi(n_1, \dots, n_k)$ if and only if the sentence $\psi(\bar{n}_1, \dots, \bar{n}_k)$ lies in $T = \operatorname{Th}(\mathfrak{N})$. Since $\mathfrak{M} \models T$ and $T$ is complete, this holds if and only if $\mathfrak{M} \models \psi(\bar{n}_1^{\mathfrak{M}}, \dots, \bar{n}_k^{\mathfrak{M}})$. So the map keeps all formulas, not only the atomic ones.
:::

::: answer chk:omty-isolated
1. By @thm:dfn-dlo-qe the type of an element over $\{0\}$ is fixed by its place: $x < 0$, $x = 0$ or $0 < x$. So $S_1(\{0\})$ has three points, and each of these three formulas isolates its type. In the same way each $n$-type over $\{0\}$ is isolated by the formula that describes the order of $x_1, \dots, x_n$ and $0$.
2. Not in general. Let $\mathfrak{M}$ have three disjoint parts: $\mathbb{N}$ with a name $d_n$ for each $n$, a countably infinite set $Y$, and the set of all bijections $f : Y \to \mathbb{N}$. The language has a predicate for each part and a relation for $f(y) = k$. Add constants $c_\alpha$ for $\alpha < \omega_1$. Let $T$ be the set of the sentences that hold in $\mathfrak{M}$ whenever the finitely many $c_\alpha$ in them name different elements of $Y$. A permutation of $Y$ extends to an automorphism of $\mathfrak{M}$, so the choice of the different elements does not matter, and $T$ is complete. Let $\Sigma(x)$ say that $x$ lies in the first part and $x \neq d_n$ for each $n$. In a model of $T$ some bijection maps the second part, which is uncountable, onto the first part. So each model realizes $\Sigma$. Suppose that $\varphi(x)$ isolates $\Sigma$. Then $\exists x \, \varphi \in T$, so in $\mathfrak{M}$, with different values in $Y$ for the $c_\alpha$ in $\varphi$, the formula $\varphi$ has a solution $n$ in the first part. But $\varphi$ implies $x \neq d_n$, a contradiction. So $\Sigma$ is not isolated. Section 8.3 adds that the answer is yes in a countable language: if $\Sigma$ were not isolated, @thm:omty-omitting-types would give a model that omits it.
3. Suppose that $\varphi(x)$ isolates the set. Then $\exists x \, \varphi \in T$, since $T$ is complete, so $\mathfrak{N} \models \varphi(n)$ for some $n$. Since $T \models \forall x \, (\varphi \to x \neq \bar{n})$, we get $\mathfrak{N} \models n \neq n$, which is false.
:::

::: answer chk:omty-theorem
1. By its definition $M$ is the set of the values $c^{\mathfrak{B}}$ with $c \in C$. The work in the proof is to show that this set is the universe of a substructure and that the substructure is elementary. This uses the witnesses of step $3k + 1$.
2. Yes, both are isolated, each by the conjunction of its formulas: $T$ has a model with three different elements. The theory $T$ is complete by @thm:qelm-examples, so each model realizes both sets by @prop:omty-isolated-realized. No model omits them. Indeed each model is infinite.
3. If $\Sigma$ were not isolated, then @thm:omty-omitting-types would give a countable model of $T$ that omits $\Sigma$. This contradicts the hypothesis.
:::

::: answer chk:omty-prime
1. The theory is complete (@prop:dfn-dlo-complete). Let $a$ be an $n$-tuple in $\mathbb{Q}$, and let $\theta(x)$ be the conjunction of the formulas $x_i < x_j$ and $x_i = x_j$ that $a$ satisfies. Let $\psi \in \operatorname{tp}(a)$. By @thm:dfn-dlo-qe, $\psi$ is equivalent modulo the theory to a formula without quantifiers, and its truth at a tuple depends only on the order of the entries. So $\theta$ implies $\psi$ modulo the theory, and $\theta$ isolates $\operatorname{tp}(a)$. So $\mathbb{Q}$ is countable and atomic, and it is prime by part 2 of @thm:omty-prime-atomic.
2. No and no. Both fields are uncountable, and a prime model in a countable language is countable by part 1 of @thm:omty-prime-atomic. The prime models are $\mathbb{R}_{\mathrm{alg}}$ and $\overline{\mathbb{Q}}$ (@ex:omty-prime-fields).
3. A countable model exists by @thm:mstr-downward, applied to any model, or by @thm:omty-omitting-types with no types to omit. No type in $S_1(T)$ is isolated, so no model is atomic, and no model is prime.
:::

::: answer chk:omty-small
1. Let $X$ be a set of primes, and let $\Sigma_X$ say that $\bar{p}$ divides $x$ for $p \in X$ and does not divide $x$ for the other primes $p$. A finite part of $\Sigma_X$ names primes $p_1, \dots, p_s \in X$ and some primes outside $X$. The product $p_1 \cdots p_s$ satisfies it in $\mathfrak{N}$, so $\Sigma_X$ is a partial type. Choose a complete type $q_X \supseteq \Sigma_X$ in $S_1(T)$. The type $q_X$ fixes $X$, so $X \mapsto q_X$ is injective, and $\lvert S_1(T) \rvert \geq 2^{\aleph_0}$.
2. The theory of an infinite set is $\aleph_0$-categorical: two countably infinite sets are in bijection. So the one countable model, a countably infinite set, is both prime and saturated.
3. Let $\mathfrak{K}$ be a countable model. By Chapter 7 the saturated model is universal, so there is an elementary embedding $h \colon \mathfrak{K} \to \mathfrak{M}_{\mathrm{sat}}$. Replace each $h(k)$ by $k$ and the other elements of $\mathfrak{M}_{\mathrm{sat}}$ by new objects outside $K$. This gives a copy of $\mathfrak{M}_{\mathrm{sat}}$ of which $\mathfrak{K}$ is an elementary substructure.
:::

::: answer chk:omty-ryll-nardzewski
1. The theory is complete by @exr:mstr-two-classes. Let $\mathfrak{M}$ be a countable model. A bijection of $M$ that maps classes onto classes is an automorphism. So two $n$-tuples lie in one orbit if they have the same equations $x_i = x_j$ and the same relations $E(x_i, x_j)$. There are finitely many such patterns, and statement 5 gives $\aleph_0$-categoricity. The $2$-types are the three orbits on $M^2$: $x_1 = x_2$; $x_1 \neq x_2$ in one class; $x_1, x_2$ in different classes.
2. The formulas $x = c_n$ for $n \in \mathbb{Z}$ lie in pairwise different $1$-types, so $S_1$ is infinite. By @thm:dfn-dlo-qe a $1$-type is fixed by the place of $x$: equal to $c_n$, between $c_n$ and $c_{n+1}$, above all $c_n$, or below all $c_n$. So there are $\aleph_0$ types.
3. With $P(k) = k!$ we get $1 \cdot 1 + 7 \cdot 2 + 6 \cdot 6 + 1 \cdot 24 = 75$.
:::

::: answer chk:omty-number
1. The element $1$, or any element above all $c_i$. Its type contains $q(x) = \{c_i < x : i \in \mathbb{N}\}$, and $\mathfrak{M}_a$ omits $q$.
2. By @thm:dfn-dlo-qe an embedding that keeps $<$ and the constants keeps all formulas. $\mathfrak{M}_a$ is prime, so it embeds into all three. $\mathfrak{M}_c$ embeds into the saturated model $\mathfrak{M}_b$, since a saturated model is universal. $\mathfrak{M}_b$ embeds into $\mathfrak{M}_c$ by the inclusion $\mathbb{Q} \setminus \{1\} \subseteq \mathbb{Q}$. Neither $\mathfrak{M}_b$ nor $\mathfrak{M}_c$ embeds into $\mathfrak{M}_a$: an elementary embedding maps a realization of $q$ to a realization of $q$.
3. $T_a$ is the theory of the structure $(\mathfrak{N}, a)$. For each sentence $\sigma$ of $\mathcal{L}(d)$, the structure satisfies $\sigma$ or $\neg \sigma$.
:::

::: answer chk:omty-vaught
1. Let $\mathcal{L} = \{P_0, P_1, \dots\}$ with unary relations and $T = \emptyset$. For $X \subseteq \mathbb{N}$ the structure with one element $b$ and $P_n = \{b\}$ exactly for $n \in X$ realizes a type that contains $P_n(x)$ exactly for $n \in X$. These types are pairwise different, so $\lvert S_1(T) \rvert \geq 2^{\aleph_0}$. Equality holds, since a type is a set of formulas. The sentence $\exists x \, P_0(x)$ is true in some models and false in others, so $T$ is not complete.
2. In the lower bound. A type $p$ is realized in a model $\mathfrak{N}$, which is infinite because $T$ is complete and has infinite models. So the countable elementary substructure is a countable infinite model of $T$, and it is isomorphic to one of the $\mathfrak{M}_i$.
3. Morley's theorem allows $I(T, \aleph_0) = \aleph_1$. If the continuum hypothesis fails, then $\aleph_0 < \aleph_1 < 2^{\aleph_0}$, and this value would contradict Vaught's conjecture.
:::

::: answer chk:omty-arithmetic
1. Yes, up to the identification of Section 8.1. A nonstandard model $\mathfrak{M}$ of true arithmetic contains the image of $\mathfrak{N}$ as an elementary substructure, it is an end extension by part 2 of @prop:pa-standard-initial, and it is proper. Conversely, let $\mathfrak{N} \preccurlyeq \mathfrak{N}'$ be proper. Then $\mathfrak{N}'$ is a model of true arithmetic, and $\bar{n}^{\mathfrak{N}'} = n$ for each $n$, so a new element is nonstandard.
2. Let $a = \bar{n}^{\mathfrak{M}}$ and $m_k = \bar{k}^{\mathfrak{M}}$ for $k < n$. By part 2 of @prop:pa-standard-initial the sentence $\forall x \, (x < a \to x = m_0 \vee \dots \vee x = m_{n-1})$ holds in $\mathfrak{M}_M$, so it lies in $T$. So the finite part $\{x < a, x \neq m_0, \dots, x \neq m_{n-1}\}$ of $\Sigma_a$ has no solution in a model of $T$.
3. Yes. $\mathfrak{M}_\alpha \preccurlyeq \mathfrak{M}$ by @thm:mstr-elementary-chain, and the last paragraph of the proof shows that each element below an element of $M_\alpha$ lies in $M_\alpha$.
:::

## Exercises

::: solution exr:omty-two-names
As in the proof of @prop:omty-ehrenfeucht, @thm:dfn-dlo-qe makes each formula with the constants $0, 1$ equivalent modulo $T$ to a formula without quantifiers. The truth of such a formula at $b$ depends only on the place of $b$. So $S_1(T)$ has the five types given by $x < 0$, $x = 0$, $0 < x < 1$, $x = 1$ and $1 < x$, and each of these formulas isolates its type. All are realized in $\mathbb{Q}$.
:::

::: solution exr:omty-naturals-order
Let $\delta_0(x)$ be $\forall y \, \neg (y < x)$, and let $\delta_{n+1}(x)$ be $\exists y \, (\delta_n(y) \wedge y < x \wedge \neg \exists z \, (y < z \wedge z < x))$. By induction, $0$ is the least element, and $n + 1$ is the only element that lies directly above $n$.

Let $a = (a_1, \dots, a_k)$ in $\mathbb{N}$ and $\theta(x) = \bigwedge_i \delta_{a_i}(x_i)$. Then $a$ is the only solution of $\theta$ in $\mathbb{N}$. So for each $\psi \in \operatorname{tp}(a)$ the sentence $\forall x \, (\theta \to \psi)$ holds in $\mathbb{N}$ and lies in $T$. Also $\exists x \, \theta \in T$. So $\theta$ isolates $\operatorname{tp}(a)$, and $\mathbb{N}$ is countable and atomic, hence prime by part 2 of @thm:omty-prime-atomic. The types of $0, 1, 2, \dots$ are pairwise different, since $\delta_n$ and $\delta_m$ have no common solution for $n \neq m$. So $S_1(T)$ is infinite.
:::

::: solution exr:omty-three-points
The theory is complete and eliminates quantifiers (@thm:qelm-examples). The only atomic formulas are equations, so the type of a triple is fixed by its pattern. The five types are given by $x_1 = x_2 = x_3$; $x_1 = x_2 \neq x_3$; $x_1 = x_3 \neq x_2$; $x_2 = x_3 \neq x_1$; and three different elements. The conjunction of the equations and inequations of a pattern isolates its type, and an infinite set realizes all five.
:::

::: solution exr:omty-bell
By Section 8.6 with one piece for each $k$, $B_n$ is the number of partitions of $\{1, \dots, n\}$. In a partition of $\{1, \dots, n + 1\}$ the class of $n + 1$ contains $n - k$ other places for some $k$. They can be chosen in $\binom{n}{n-k} = \binom{n}{k}$ ways, and the other $k$ places are split in $B_k$ ways. This gives the formula. Then $B_1 = 1$, $B_2 = 2$, $B_3 = 1 + 2 + 2 = 5$, $B_4 = 1 + 3 + 6 + 5 = 15$ and $B_5 = 1 + 4 + 12 + 20 + 15 = 52$.
:::

::: solution exr:omty-finite-acl
List $A$ as $a = (a_1, \dots, a_k)$, with $k = 0$ allowed. Let $b \in \operatorname{acl}(A)$, with a formula $\varphi(a, y)$ that has finitely many solutions, among them $b$. Let $p = \operatorname{tp}(a, b) \in S_{k+1}(T)$. If $\operatorname{tp}(a, b') = p$, then $\varphi(x, y) \in p$ gives $\mathfrak{M} \models \varphi(a, b')$. So the set of these $b'$ is finite.

Hence $\operatorname{acl}(A)$ is contained in a union of finite sets, one for each type in $S_{k+1}(T)$. By @thm:omty-ryll-nardzewski this space is finite, so $\operatorname{acl}(A)$ is finite. In $(\mathbb{Z}, S)$ we have $\operatorname{acl}(\{0\}) = \mathbb{Z}$ (@ex:mstr-closure-z). Its theory is complete with infinite models, so it is not $\aleph_0$-categorical.
:::

::: solution exr:omty-colors
1. Let $f$ be such a map with domain $D$, and let $a \in A \setminus D$ have the color $U_j$. The point $a$ lies below $D$, between two neighbors $d < d'$ in $D$, or above $D$. In the middle case choose $b \in U_j$ between $f(d)$ and $f(d')$. If $a$ lies below $D$, choose $e < \min f[D]$, which exists since $B$ has no endpoints, and then $b \in U_j$ between $e$ and $\min f[D]$. The other cases are alike, and if $D = \emptyset$ any $b \in U_j$ works. Then $f \cup \{(a, b)\}$ keeps the order and the colors. The step back is the same with $f^{-1}$. List $A$ and $B$, and extend in turn to the first missing element of $A$ and of $B$. The union is an isomorphism that keeps the colors.
2. Let $U_{j+1}$ be the set of the rationals $u/v$ in lowest terms, $v > 0$, such that the exponent of $2$ in $v$ is $t$ with $t \equiv j \pmod r$, for $j = 0, \dots, r - 1$. These sets split $\mathbb{Q}$. Let $x < y$ and $j$ be given. Choose $t \geq 1$ with $t \equiv j \pmod r$ and $2^t (y - x) > 2$. The interval $(2^t x, 2^t y)$ contains an odd integer $u$, and $u/2^t \in U_{j+1}$ lies between $x$ and $y$. So $T_r$ has a countable model. Its models are infinite, two countable models are isomorphic by part 1, and $T_r$ is complete by @thm:mstr-vaught.
3. Let $\mathfrak{M}$ be countable. If two $n$-tuples have the same pattern, the same order of their distinct entries and the same colors, then $a_i \mapsto b_i$ extends to an automorphism by part 1. Automorphisms keep these data, so the orbits match them. A pattern with $k$ classes, an order of the $k$ distinct entries and $k$ colors can be chosen in $S(n, k) \cdot k! \cdot r^k$ ways, and each choice occurs by density. By the remark after @thm:omty-ryll-nardzewski the number of orbits is $\lvert S_n(T_r) \rvert$. For $r = 2$ we get $\lvert S_1 \rvert = 2$ and $\lvert S_2 \rvert = 2 + 8 = 10$.
:::

::: solution exr:omty-groups
1. The theory of $G$ is complete, in a countable language, with infinite models. So $S_n$ is finite for each $n$ by @thm:omty-ryll-nardzewski. An element $a$ has order $m$ if and only if $\operatorname{tp}(a)$ contains $x^m = 1$ and $x^j \neq 1$ for $0 < j < m$. Suppose that some $a$ has infinite order. Then the elements $a^k$, $k \geq 1$, are pairwise different. So the types $\operatorname{tp}(a, a^k) \in S_2$ are pairwise different: $\operatorname{tp}(a, a^k)$ contains $y = x^k$, and $\operatorname{tp}(a, a^j)$ contains $y \neq x^k$ for $j \neq k$. This is a contradiction. So each order is finite, and it is fixed by one of the finitely many $1$-types. Hence the orders are bounded.
2. Let $K$ be an infinite field with an $\aleph_0$-categorical theory. The argument of part 1 uses only the multiplication, so it applies to the nonzero elements of $K$. They have finite orders with a common multiple $e$. Then each nonzero element is a root of $x^e - 1$, which has at most $e$ roots in a field. This contradicts that $K$ is infinite.
:::

::: solution exr:omty-integer-names
*Completeness.* Let $T_m$ be the theory with the constants $c_{-m}, \dots, c_m$. In a countable model they cut the order into $2m + 2$ open intervals, each a countable dense order without endpoints. By @thm:dfn-cantor two countable models are isomorphic piece by piece, so $T_m$ is complete by @thm:mstr-vaught. Each sentence lies in the language of some $T_m \subseteq T$.

*Nine models.* Let $\mathfrak{M}$ be countable, $U$ the set of the elements above all $c_i$ and $D$ the set of the elements below all $c_i$. Each other element lies in some $[c_i, c_{i+1})$. As in @prop:omty-ehrenfeucht, $U$ is empty, or not empty without a least element, or has a least element. In the same way $D$ is empty, or not empty without a greatest element, or has a greatest element. In each nonempty case the part of $U$ or $D$ without its end point is a countable dense order without endpoints. Two models in the same pair of cases are isomorphic piece by piece, and an isomorphism keeps the pair of cases.

All nine pairs occur. For $i \geq 1$ let $c_i = i$, or $c_i = 2 - 2^{-i}$ with the point $2$ removed, or $c_i = 2 - 2^{-i}$. For $i \geq 0$ let $c_{-i} = -i$, or $c_{-i} = -2 + 2^{-i}$ with the point $-2$ removed, or $c_{-i} = -2 + 2^{-i}$. The universe is $\mathbb{Q}$ less the removed points. Since $c_0 \leq 0 < 1 \leq c_1$, the constants increase. So $I(T, \aleph_0) = 9$.
:::

::: solution exr:omty-few-models
1. If $T$ has a finite model, all models are isomorphic to it, and each type is realized in it, so each $S_n(T)$ is finite. Otherwise let $\mathfrak{M}_i$, $i \in I$, be one model from each class of countable models, with $I$ countable. A type $p \in S_n(T)$ is realized by some $a$ in some model. By @thm:mstr-downward the tuple $a$ lies in a countable elementary substructure, which is isomorphic to some $\mathfrak{M}_i$. So $S_n(T)$ is the union of the countably many countable sets of the types realized in the $\mathfrak{M}_i$. It is countable by @thm:crd-union-bound.
2. $T$ says that $S$ is a bijection and that $S^m(x) \neq x$ for each $m \geq 1$. In a model, let $u \sim v$ if $v = S^m(u)$ for some $m \in \mathbb{Z}$. For $u$ in a class $C$ the map $m \mapsto S^m(u)$ is a bijection from $\mathbb{Z}$ onto $C$ that turns $m \mapsto m + 1$ into $S$, since there are no cycles. So a countable model is a union of $k$ copies, $1 \leq k \leq \aleph_0$. Models with the same $k$ are isomorphic, so $I(T, \aleph_0) \leq \aleph_0$, and $T$ is small by part 1.
3. For $m < 0$ let $S^m(x)$ mean the solution $y$ of $S^{-m}(y) = x$. By @cor:omty-no-prime-many and @thm:omty-small there are a prime model $\mathfrak{M}_{\mathrm{pr}}$ and a countable saturated model. Let $h \colon \mathfrak{M}_{\mathrm{pr}} \to \mathbb{Z}$ be elementary. If $u, v$ lay in different copies, then $h(v) = S^m(h(u))$ for some $m$, and elementarity would give $v = S^m(u)$. So $\mathfrak{M}_{\mathrm{pr}} \cong \mathbb{Z}$. For each $n$ the set of the formulas that say that $x_1, \dots, x_n$ lie in different copies, $x_j \neq S^m(x_i)$ for $i < j$ and $m \in \mathbb{Z}$, is a partial type: points far apart in $\mathbb{Z}$ satisfy each finite part. The saturated model realizes it by the lemma of Chapter 7 from one variable to many. So it has $\aleph_0$ copies.
:::

::: solution exr:omty-class-sizes
1. In a countable model each finite class is the one class of its size, and the other classes are infinite. Let $k$ be the number of infinite classes. Two countable models with the same $k$ are isomorphic: match the classes of equal finite size, match the infinite classes, and choose bijections between matched classes. An isomorphism keeps $k$.
2. Call a position $(a, b)$ good if $a_i \mapsto b_i$ keeps $=$ and $E$, and for each $i$ the classes of $a_i$ and $b_i$ have the same size or both have at least $m$ elements. The empty position is good. Let Spoiler play $c \in A$ in a good position with fewer than $m$ entries; the case $c \in B$ is the same.

    - If $c = a_l$, answer $b_l$.
    - If $c \in [a_i]$ is new, answer a new $d \in [b_i]$. It exists: if the two classes have the same finite size, the map matches their chosen elements and $[a_i]$ has the free element $c$; if both are large, fewer than $m$ elements are chosen.
    - If the class of $c$ has size $s < m$ and contains no $a_i$, answer an element of the class of size $s$ in $B$. It contains no $b_l$, since otherwise $[a_l]$ would have size $s$ and be the class of $c$.
    - If the class of $c$ has size at least $m$ and contains no $a_i$, answer an element of a class of size at least $m$ that contains no $b_l$. There are infinitely many such classes.

    Each answer keeps the position good. So Duplicator wins the game of $m$ rounds. By part 1 of @thm:dfn-ef all $\mathfrak{M}_j$ have the same sentences. Each model of $T$ is infinite and has a countable elementary substructure (@thm:mstr-downward). By part 1 this substructure is isomorphic to some $\mathfrak{M}_k$, so the model satisfies the sentences of $\mathfrak{M}_0$. So $T$ is complete, and $I(T, \aleph_0) = \aleph_0$ by part 1.
3. Let $a$ be a tuple in $\mathfrak{M}_0$, and let $\theta(x)$ give the equations and $E$-relations of $a$ and say that the class of $x_i$ has exactly $\lvert [a_i] \rvert$ elements. A solution of $\theta$ in $\mathfrak{M}_0$ lies in the same finite classes as $a$, so a bijection inside these classes maps $a$ to it. This bijection is an automorphism. So $\mathfrak{M}_0 \models \forall x \, (\theta \to \psi)$ for each $\psi \in \operatorname{tp}(a)$, and this sentence lies in the complete theory $T$. Hence $\mathfrak{M}_0$ is atomic, and prime by @thm:omty-prime-atomic. $T$ is small by @exr:omty-few-models, so its countable saturated model exists (@thm:omty-small). For each $n$ it realizes the partial type of $n$ elements in different classes that are not of any finite size. So it has $\aleph_0$ infinite classes and is $\mathfrak{M}_{\aleph_0}$.
:::

::: solution exr:omty-real-field
1. Each finite part of $p_\infty$ is satisfied by a large real number, so $p_\infty$ is a partial type. Each real number lies below some natural number, so $\mathbb{R}$ omits $p_\infty$. Since $T$ is complete and $\mathbb{R} \models T$, @prop:omty-isolated-realized shows that $p_\infty$ is not isolated.
2. If $b$ realizes $p_\infty$, then $b > 0$, and $\varepsilon = 1/b$ has $\varepsilon > 0$ and $\bar{n} \varepsilon < 1$, since $\bar{n} < b$. Conversely, if $\varepsilon > 0$ and $\bar{n} \varepsilon < 1$ for all $n \geq 1$, then $1/\varepsilon > \bar{n}$ for all $n$.
3. Let $K$ be an $\aleph_0$-saturated real closed field. Since $T$ is complete, each finite part of $p_\infty$ has a solution in $K$, so $p_\infty$ is a partial type over $\emptyset$ in $K$. By part 2 of @lem:mtyp-one-variable $K$ realizes it.
:::

::: solution exr:omty-singletons
1. A model of $T$ has at least $\aleph_1$ elements, the values of the $c_\alpha$. The sets $P_n$ together have at most $\aleph_0$ elements. So some element lies in no $P_n$, and it realizes $\Sigma$. Let $\varphi(x)$ have a solution $b$ in a model $\mathfrak{K}$ of $T$. If $b \in P_m$, then $\varphi$ does not imply $\neg P_m(x)$. Otherwise choose $N$ such that $P_N$ does not occur in $\varphi$, and change $P_N$ to $\{b\}$. The result is a model of $T$ in which $\varphi(b)$ and $P_N(b)$ hold. So $\varphi$ does not imply $\neg P_N(x)$, and $\varphi$ does not isolate $\Sigma$.
2. $T_0$ says that each $P_n$ has at most one element. The structure $\mathbb{N}$ with $P_n = \{n\}$ is a countable model that omits $\Sigma$. Each model of $T_0$ that omits $\Sigma$ is the union of the $P_n$, so it is countable. It cannot hold $\aleph_1$ different values of the constants.
:::

::: solution exr:omty-binary-space
1. Let the pattern of $a$ have the classes $C_1, \dots, C_k$, and let $b_l$ be the common value on $C_l$. Then $\sum_i \lambda_i a_i = \sum_l \big( \sum_{i \in C_l} \lambda_i \big) b_l$. So $\lambda \in W_a$ if and only if the vector of the sums over the classes lies in $W_b$. Hence the pattern and $W_b$ fix $W_a$, and so $\operatorname{tp}(a)$ by Section 8.6. If $e_i - e_j \in W_b$, then $b_i = b_j$, which is false.
2. $P(1) = 2$: both subspaces of $\mathbb{F}_2$. In $\mathbb{F}_2^2$ the vector $e_1 - e_2$ is $(1, 1)$, so $P(2) = 3$: $\{0\}$, $\langle e_1 \rangle$ and $\langle e_2 \rangle$. In $\mathbb{F}_2^3$ the forbidden vectors are $110$, $101$ and $011$. The good spaces are $\{0\}$ and the lines of $100$, $010$, $001$ and $111$. A plane is the kernel of some $f \neq 0$, and it misses the three vectors only if $f$ is $1$ on each. But their sum is $0$, and $1 + 1 + 1 = 1$, so no plane is good. Hence $P(3) = 5$. The sums are $2$, $2 + 3 = 5$ and $2 + 3 \cdot 3 + 5 = 16$. All subspaces of $\mathbb{F}_2^3$: $1 + 7 + 7 + 1 = 16$, since there are $7$ lines and $7$ kernels of nonzero linear forms.
:::

::: solution exr:omty-between
1. Monotone bijections keep $B$. Conversely let $f$ keep $B$. For $x \neq y$ let $s(x, y) = +$ if $x < y$ and $f(x) < f(y)$ agree, and $s(x, y) = -$ if not. If $x < y < z$, then $f(y)$ lies between $f(x)$ and $f(z)$, so $s(x, y) = s(y, z) = s(x, z)$. Let $x < y$ and $u < v$, and choose $w$ above $y$ and $v$. Triples give $s(x, y) = s(x, w)$, $s(u, v) = s(u, w)$, and $s(x, w) = s(u, w)$ by the triple of $x$, $u$ and $w$ if $x \neq u$. So $s$ is constant, and $f$ is increasing or decreasing.
2. $T$ is complete and has infinite models. The increasing bijections are automorphisms of $(\mathbb{Q}, B)$. By @thm:dfn-dlo-qe and the remark after @thm:omty-ryll-nardzewski, two $n$-tuples lie in one orbit of $\operatorname{Aut}(\mathbb{Q}, <)$ if and only if they have the same order pattern. There are $F_n$ such orbits. The orbits of $\operatorname{Aut}(\mathbb{Q}, B)$ are unions of them, so they are finitely many, and statement 5 of @thm:omty-ryll-nardzewski applies.
3. Let $\rho(x) = -x$. Each decreasing bijection is $\rho \circ g$ with $g$ increasing. So the orbit of $a$ under $\operatorname{Aut}(\mathbb{Q}, B)$ is $O \cup \rho(O)$, where $O$ is the orbit of $a$ under $\operatorname{Aut}(\mathbb{Q}, <)$, and $\rho(O)$ is the orbit with the reversed pattern. An ordered list of classes $K_1 < \dots < K_l$ equals its reverse only if $K_1 = K_l$, so only if $l = 1$. So one pattern stays and the other $F_n - 1$ come in pairs. This gives $1 + (F_n - 1)/2 = (F_n + 1)/2$ orbits, and by the remark after @thm:omty-ryll-nardzewski as many types.
:::

::: solution exr:omty-scott
1. Let $a, b$ be $0$-close. A value $0$ or $1$ has absolute value below $2$, so it is the same on both sides. Now $a_i = a_j$ means $\delta(a_i, a_j) = 0$, and $R(a_i, a_j)$ means $\delta(a_i, a_j) = 1$. So the map keeps $=$ and $R$.
2. Write $\delta(a_j, c) = \delta(a_j, a_i) + \delta(a_i, c)$, with $\infty$ plus a number equal to $\infty$. If $\lvert \delta(a_i, c) \rvert < 2^{k+1}$ for some $i$, let $c' = S^{\delta(a_i, c)}(b_i)$. For each $j$, either $\delta(a_j, a_i) = \delta(b_j, b_i)$, and then $\delta(a_j, c) = \delta(b_j, c')$; or both have absolute value at least $2^{k+2}$, and then both new values have absolute value at least $2^{k+2} - 2^{k+1} = 2^{k+1}$. Otherwise $c$ is far from each $a_i$. Choose $c' = S^N(b_1)$ with $N$ larger than $2^{k+1}$ plus all finite $\lvert \delta(b_1, b_i) \rvert$, or any $c'$ if the tuple is empty. Then all new values on both sides have absolute value at least $2^{k+1}$. A point $c \in B$ is handled in the same way.
3. By parts 1 and 2 and induction on $k$, Duplicator wins from $k$-close tuples with $k$ rounds left. The empty tuples are $k$-close for each $k$. By part 1 of @thm:dfn-ef any two models satisfy the same sentences of each rank. So all models of $T$, among them $(\mathbb{Z}, R)$, have the same theory, and $T$ is complete.
4. Follow a pair: points $u_1, u_2$ of $\mathfrak{A}$ with $\delta = \infty$ and points $v_1, v_2$ of $\mathfrak{B}$ with $\delta(v_1, v_2) = e$ finite, say $e > 0$. Spoiler plays $w = S^{\lfloor e/2 \rfloor}(v_1)$ in $\mathfrak{B}$. Duplicator answers some $w'$ in $\mathfrak{A}$. It lies in a different copy from $u_1$ or from $u_2$, which gives a new pair with $\delta = \infty$ on the side of $\mathfrak{A}$ and $\lvert \delta \rvert \leq \lceil e/2 \rceil$ on the side of $\mathfrak{B}$. After $m$ rounds the value on the side of $\mathfrak{B}$ is at most $\lceil \lvert d \rvert / 2^m \rceil \leq 1$. Then the map does not keep $=$ or $R$, so Duplicator loses.
:::

::: solution exr:omty-prime-divisors
1. A finite part names primes $p_1, \dots, p_s \in X$ and some primes outside $X$. The product $p_1 \cdots p_s$, or $1$ if $s = 0$, satisfies it in $\mathfrak{N}$.
2. Each $\Sigma_X$ is realized in some model, and by @thm:mstr-downward in a countable one. An element $b$ realizes $\Sigma_X$ only for the set $X$ of the primes that divide $b$. So a countable model realizes $\Sigma_X$ for countably many $X$, and isomorphic models realize the same $\Sigma_X$. The infinite set of primes has $2^{\aleph_0}$ subsets $X$, and each $\Sigma_X$ is realized in one of the chosen models of the classes. With countably many classes, the set of all $X$ would be a countable union of countable sets. This is false by @thm:crd-union-bound. So the number $\kappa$ of classes is infinite, and $2^{\aleph_0} \leq \kappa \cdot \aleph_0 = \kappa$ by @thm:crd-hessenberg. The count of structures on $\mathbb{N}$ gives $\kappa \leq 2^{\aleph_0}$.
3. A countable model other than $\mathfrak{N}$ is nonstandard by part 3 of @prop:pa-standard-initial. So its order is $\mathbb{N} + \mathbb{Q} \times \mathbb{Z}$ by @thm:pa-order-type. An isomorphism must keep $+$ and $\cdot$ too, and the order does not fix them.
4. The number $n \geq 1$ realizes $\Sigma_X$ for the finite set $X$ of its prime divisors, and $0$ realizes $\Sigma_X$ for the set of all primes. So $\mathfrak{N}$ realizes $\Sigma_X$ exactly when $X$ is finite or contains all primes. In these cases $x = \bar{n}$, with $n$ the product of $X$ or $n = 0$, isolates $\Sigma_X$. For the other $X$, $\Sigma_X$ is not isolated by @prop:omty-isolated-realized.
:::

::: solution exr:omty-exactly-n
*Completeness.* Let $T_m$ be $T_r$ with the constants $c_0 < \dots < c_m$ in $U_1$. In a countable model the constants cut the order into $m + 2$ open intervals. Each interval is a countable model of $T_r$: it is not empty, has no endpoints, and each color is dense in it. By part 1 of @exr:omty-colors the intervals of two models are isomorphic one by one, with the colors. Together with $c_i \mapsto c_i$ this gives an isomorphism, so $T_m$ is complete by @thm:mstr-vaught. Each sentence mentions finitely many constants, so $T$ is complete. The models below show that $T$ has a model.

*At most $n$ models.* Let $\mathfrak{M}$ be countable and $U$ the set of the elements above all $c_i$. Exactly one case holds: $U = \emptyset$; $U \neq \emptyset$ without a least element; $U$ has a least element $s$, and $s \in U_j$ for one $j \leq r$. This gives $2 + r = n$ cases. As in the proof of @prop:omty-ehrenfeucht, the constants cut the part outside $U$ into a sequence of intervals, each a model of $T_r$. So is $U$ in the second case and $U \setminus \{s\}$ in the third case. Two models in the same case are isomorphic piece by piece, with $s \mapsto s'$ of the same color. An isomorphism keeps the constants, so it keeps the case and the color of $s$.

*All $n$ cases occur.* Take the model of $\mathbb{Q}$ in part 2 of @exr:omty-colors. Choose $c_i \in U_1 \cap (i, i + 1)$ for the first case. Choose $c_i \in U_1$ increasing with limit $\sqrt{2}$ for the second case. For the color $U_j$ choose $s \in U_j$ and $c_i \in U_1 \cap (s - 2^{-i}, s - 2^{-i-1})$, so the least upper bound of the $c_i$ is $s$. So $I(T, \aleph_0) = n$. For $n = 3$ there is one color, which is all of the order, and $T$ is the theory of @prop:omty-ehrenfeucht.
:::

::: solution exr:omty-triangle-free
1. One graph on one point, and two on two points. On three points $8$ graphs, less the triangle, give $7$. On four points there are $2^6 = 64$ graphs, and four possible triangles. Each triangle lies in $2^3$ graphs, two triangles share one edge and lie together in $2$ graphs, and three or four triangles cover all edges. Inclusion and exclusion give $4 \cdot 8 - 6 \cdot 2 + 4 - 1 = 23$ graphs with a triangle, so $64 - 23 = 41$ without.
2. `CountTypes(n, TriangleFree)` gives $1, 3, 14, 98, 1004, 14967$ for $n = 1, \dots, 6$, and the test `TestTriangleFree` checks these values. By hand: $1$; $1 + 2 = 3$; $1 + 3 \cdot 2 + 7 = 14$; $1 + 7 \cdot 2 + 6 \cdot 7 + 41 = 98$. Under the assumptions each $S_n(T)$ is finite, and $T$ is complete with infinite models. So $T$ is $\aleph_0$-categorical by @thm:omty-ryll-nardzewski.
:::
