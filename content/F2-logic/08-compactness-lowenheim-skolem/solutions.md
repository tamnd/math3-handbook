---
title: Solutions
---

## Check yourself

::: answer chk:lsk-compactness
1. No. The finite subset $\{ \lambda_{100}, \neg \lambda_{100} \}$ has no model, so $T$ is not finitely satisfiable and has no model. The proof of @thm:lsk-compactness finds a derivation of $\bot$, and its open assumptions form such a finite subset.
2. A finite subset mentions finitely many constants $c_i$, and a structure with as many elements, with distinct values for them, is a model of it. So $T$ has a model. One model is $\mathbb{N}$ with $c_i$ interpreted as $i$.
3. A model of $T$ is a model of its subset $T_0$, so it satisfies $\sigma$.
:::

::: answer chk:lsk-uses
1. It gives an infinite linear order, for example $(\mathbb{N}, <)$, which we knew before.
2. Yes. In a field of characteristic $0$, $1 + 1 \neq 0$ has an inverse, and $x + x = (1 + 1) \cdot x = 0$ gives $x = 0$. The same holds in $\mathbb{F}_p$ for $p > 2$. In $\mathbb{F}_2$ the element $x = 1$ satisfies $x + x = 0$ and $x \neq 0$. So $\sigma$ holds for all $p > 2$, as @prop:lsk-char-p predicts with $N = 2$.
3. The sentence $\forall x \, (x < x + x \vee x = x + x)$ is true in $\mathfrak{N}$, so $c \leq c + c$ in $\mathfrak{M}$, and $c + c$ is above all numerals. The sentence $\forall x \, \exists y \, (y + y = x \vee S(y + y) = x)$ is true in $\mathfrak{N}$, so such a $d$ exists in $\mathfrak{M}$.
:::

::: answer chk:lsk-ultraproducts
1. Let $U$ be an ultrafilter on $I$. Then $I = \{0\} \cup \{1\} \cup \{2\}$ lies in $U$, so by the property of unions one of the sets $\{i\}$ lies in $U$, and $U$ is the principal ultrafilter of $i$.
2. Either the set of even columns or the set of odd columns lies in $U$. In the first case the element equals $\bar{0}^{\mathfrak{M}}$, in the second $\bar{1}^{\mathfrak{M}}$. The sentence $\forall x \, (x < \bar{2} \to (x = \bar{0} \vee x = \bar{1}))$ is true in $\mathfrak{N}$, and the element lies below $\bar{2}$ in each column, so by @thm:lsk-los it is one of the two.
3. The ultraproduct by the principal ultrafilter of $\Delta$ is isomorphic to $\mathfrak{A}_\Delta$, which is a model of $\Delta$ but need not be a model of $T$. That ultrafilter does not contain $X_\sigma$ for $\sigma \notin \Delta$.
:::

::: answer chk:lsk-elementary
1. No. The sentence $\exists x \, \forall y \, (x = y \vee x < y)$ is true in $(\mathbb{N}, <)$ and false in $(\mathbb{Z}, <)$.
2. Let $A = \{ a_1, \dots, a_n \}$. The formula $\exists y \, (\neg y = x_1 \wedge \dots \wedge \neg y = x_n)$ is false in $\mathfrak{A}$ at $a_1, \dots, a_n$, so it is false in $\mathfrak{B}$ there. So each $b \in B$ equals some $a_i$, and $B = A$.
3. The interval $(1, 2)$. Let $h(x) = x$ outside $[1, 2]$, $h(x) = 1 + \frac{x - 1}{2 (\sqrt{2} - 1)}$ on $[1, \sqrt{2}]$ and $h(x) = \tfrac{3}{2} + \frac{x - \sqrt{2}}{2 (2 - \sqrt{2})}$ on $[\sqrt{2}, 2]$.
:::

::: answer chk:lsk-downward
1. Each $a_i$ lies in some stage $A_{k_i}$. Let $k$ be the largest $k_i$. Since the stages increase, all $a_i$ lie in $A_k$.
2. The set $\mathbb{Q} \cup \{ \sqrt{2} \}$ with the order. For a finite set $F$ of its elements and a real $b$, a map as in @ex:lsk-q-in-r, with break points in $F$, fixes $F$ and sends $b$ to a rational. So the Tarski-Vaught test holds, as in @exr:lsk-automorphisms.
3. Only $(\mathbb{N}, <)$. Let $\mathfrak{A} \preccurlyeq (\mathbb{N}, <)$. The formula $\forall z \, \neg (z < y)$ has the one witness $0$, so the test puts $0$ into $A$. For $a \in A$, the formula $a < y \wedge \forall z \, \neg (a < z \wedge z < y)$ has the one witness $a + 1$, so $a + 1 \in A$. By induction $A = \mathbb{N}$.
:::

::: answer chk:lsk-upward
1. A finite subset may contain many sentences $\neg d_k = d_l$, and their constants need distinct values in $A$. If $A$ has $m$ elements, $\operatorname{Th}(\mathfrak{A}_A)$ contains a sentence that says "exactly $m$ elements", and with $m + 1$ distinct constants $d_k$ the set $\Sigma$ has no model.
2. If $A$ has $m$ elements, $\mathfrak{A}$ satisfies the sentence $\lambda_m \wedge \neg \lambda_{m + 1}$. So $\mathfrak{B}$ satisfies it, $B$ has $m$ elements, and $A \subseteq B$ gives $A = B$.
3. Yes to both. @thm:lsk-upward gives an uncountable model. For a countable model, add constants $c$ and $d$, and the sentences $c < d$ and "there are at least $n$ elements between $c$ and $d$" for each $n$. Each finite part has a model $(\mathbb{Z}, <)$, so by @thm:lsk-compactness and @cor:henk-countable-model there is a countable model. It is not isomorphic to $(\mathbb{Z}, <)$, where only finitely many elements lie between two elements.
:::

::: answer chk:lsk-limits
1. $c_0 = 3$, $c_1 = 2$, $c_2 = 1$ and $c_3 = 0$.
2. Yes. Add to the axioms of linear orders the sentence $\exists x \, \forall y \, (x = y \vee x < y)$.
3. The step from "no model" to "inconsistent". It uses the completeness theorem, and @sec:lsk-limits shows that second-order logic has no proof system with finite derivations that is complete.
:::

## Exercises

::: solution exr:lsk-small-claims
1. Suppose not. Then for each $n$ the set $T \cup \{ \neg \sigma, \lambda_n \}$ has a model. So each finite subset of $T \cup \{ \neg \sigma \} \cup \{ \lambda_n : n \geq 1 \}$ has a model, and by @thm:lsk-compactness the whole set has one. This is an infinite model of $T$ in which $\sigma$ is false.
2. Add constants $c, c_0, c_1, \dots$ and the sentences $c_i < c$ and $\neg c_i = c_j$ for $i \neq j$. A finite part is satisfied in $(\mathbb{N}, <)$ with distinct small values for the $c_i$ and a large value for $c$. A model of all of it, without the constants, is a model of $\operatorname{Th}(\mathbb{N}, <)$, and the value of $c$ has infinitely many elements below it.
3. Add constants $c_i$ and the sentences $P(c_i)$ and $\neg c_i = c_j$ for $i \neq j$. A finite part mentions $m$ constants and is satisfied in a model of $T$ in which $P$ has $m$ elements. By compactness the whole set has a model, and in it $P$ is infinite.
:::

::: solution exr:lsk-q-substructures
$(\mathbb{Z}, <)$ is not: $\exists y \, (x_1 < y \wedge y < x_2)$ is true in $\mathbb{Q}$ at $0, 1$ and false in $\mathbb{Z}$. The set $\{0\}$ is not: $\exists y \, (y < x)$ is true in $\mathbb{Q}$ at $0$. The positive rationals and the rationals in $(0, 1)$ are. Let $F$ be a finite set of elements of the substructure and $b \in \mathbb{Q}$. A map that is linear on finitely many intervals, with rational break points and rational values at them, is an isomorphism from $(\mathbb{Q}, <)$ onto itself. Choose such a map that fixes $F$ and sends $b$ into the substructure, as in @ex:lsk-q-in-r. If $F$ is empty, the translation $x \mapsto x - b + \tfrac{1}{2}$ works. Then apply @exr:lsk-automorphisms.
:::

::: solution exr:lsk-finite-filters
Let $G$ be a proper filter on $I$. It has finitely many members, so the intersection $X$ of all of them lies in $G$, and $X \neq \emptyset$ since $G$ is proper. Each superset of $X$ lies in $G$, and each member of $G$ contains $X$. So $G$ is the principal filter of $X$. Conversely each nonempty $X$ gives a proper filter. So there are $2^n - 1$ proper filters, and $G$ is an ultrafilter exactly when $X$ has one element, which gives $n$ ultrafilters. For $I = \{0, 1, 2\}$ the seven filters are those of $\{0\}$, $\{1\}$, $\{2\}$, $\{0, 1\}$, $\{0, 2\}$, $\{1, 2\}$ and $I$, and the first three are the ultrafilters.
:::

::: solution exr:lsk-finite-ultrapower
Let $a \colon I \to A$, with values $v_1, \dots, v_m$. Then $I$ is the union of the sets $a^{-1}(v_j)$, so one of them lies in $U$, and $a \sim_U$ the constant function $v_j$. So the diagonal map is onto. It is injective since it is an elementary embedding (@prop:lsk-diagonal). An elementary embedding that is onto is an isomorphism.
:::

::: solution exr:lsk-finite-variants
1. Such a set would have models with $2m$ elements for each $m$, so by @prop:lsk-large-finite-models it would have an infinite model.
2. A structure satisfies all $\lambda_n$ exactly when it has at least $n$ elements for each $n$. If finitely many sentences had the infinite structures as models, their conjunction would be one such sentence, which @prop:lsk-finite-not-axiomatizable excludes.
:::

::: solution exr:lsk-char-zero
Suppose that a finite set does, and let $\sigma$ be the conjunction of its members. Then $\sigma$ is true in each field of characteristic $0$. By @prop:lsk-char-p it is true in $\mathbb{F}_p$ for each large prime $p$. But $\mathbb{F}_p$ does not have characteristic $0$, so it is not a model of the set.
:::

::: solution exr:lsk-shifted-n
The map $n \mapsto n - 1$ is a bijection from $\mathbb{N} \setminus \{0\}$ onto $\mathbb{N}$ and keeps the order, so it is an isomorphism, and $\mathfrak{A} \equiv \mathfrak{B}$ by @thm:fol-isomorphism-invariance. Let $\varphi(x) = \neg \exists y \, (y < x)$ and $a = 1$. Then $\mathfrak{A} \models \varphi[1]$, since $1$ is the least element of $A$, and $\mathfrak{B} \models \varphi[1]$ fails, since $0 < 1$. The test misses the witness $0$ of $\exists y \, (y < x)$ at $1$.
:::

::: solution exr:lsk-char-p-converse
Suppose that $\sigma$ is false in each field of characteristic $0$. Then $\neg \sigma$ is true in each of them, and by @prop:lsk-char-p there is $N$ such that $\neg \sigma$ is true in each field of characteristic $p > N$. This contradicts the hypothesis for a prime $p > N$ in the infinite set. For the example take $\sigma = \exists x \, (x \cdot x = 1 + 1)$. It is false in $\mathbb{Q}$ and true in $\mathbb{R}$. If $2$ is a square in $\mathbb{F}_p$, then it is a square in each field of characteristic $p$, which contains a copy of $\mathbb{F}_p$. There are infinitely many such $p$: given primes $p_1, \dots, p_k$, let $P$ be their product and $q$ a prime factor of $2 P^2 - 1$. Then $q$ is odd, differs from each $p_i$, and $2 \equiv (P^{-1})^2$ modulo $q$.
:::

::: solution exr:lsk-compute
For the primes $p < 200$ there are $46$ primes. The data:

- $\neg (1 + 1 = 0)$ fails only at $p = 2$.
- $\exists x \, (x \cdot x = 1 + 1)$ fails at $25$ primes, among them $3, 5, 11, 13$ and $197$.
- $\exists x \, (x \cdot x + 1 = 0)$ fails at $24$ primes, among them $3, 7, 11, 19$ and $199$.
- $\exists x \, (x \cdot x + 1 + 1 = 0)$ fails at $25$ primes, among them $5, 7, 13, 23$ and $199$.
- The disjunction of the last three holds at all $46$ primes.
- $\exists x \, \exists y \, (x \cdot x + y \cdot y + 1 = 0)$ holds at all $46$ primes.
- $\forall x \, (x \cdot x \cdot x = x)$ holds only at $2$ and $3$.
- $\forall x \, \exists y \, (y \cdot y \cdot y = x)$ fails at $21$ primes, exactly at the primes $p$ with $p \equiv 1 \pmod 3$ in the range, from $7$ to $199$.
- The sentence on inverses holds at all $46$ primes.

The sentences that hold for all large $p$ in the data are $\neg (1 + 1 = 0)$, the disjunction, the sentence with $x \cdot x + y \cdot y + 1$, and the sentence on inverses. Of these, $\neg (1 + 1 = 0)$ and the sentence on inverses hold in $\mathbb{Q}$. The disjunction and the sentence with $x \cdot x + y \cdot y + 1$ fail in $\mathbb{Q}$, so they show again that the converse of @prop:lsk-char-p fails. The disjunction holds in $\mathbb{F}_p$ since the product of two elements that are not squares is a square there, and $(-1) \cdot 2 = -2$. The cube map $x \mapsto x^3$ is a bijection of $\mathbb{F}_p$ exactly when $3$ does not divide $p - 1$, a fact of algebra, and this explains the pattern.
:::

::: solution exr:lsk-ultrapower-order
In column $i$, $d(i) + d(i) = 2i = e(i)$, so $d + d = e$ holds in all columns. $d(i) < e(i)$ holds for $i \geq 1$, and this set has a finite complement, so it lies in $U$. By @thm:lsk-los, $d$ satisfies $\exists y \, (y + y = x)$ in $\mathfrak{M}$ exactly when the set of the columns $i$ with $i$ even lies in $U$. Otherwise the set of odd $i$ lies in $U$, and $d$ satisfies $\exists y \, (S(y + y) = x)$.
:::

::: solution exr:lsk-los-forall
Write $X = \| \psi[\vec{a}] \|$ and $Y = \| \chi[\vec{a}] \|$. Then $\| (\psi \to \chi)[\vec{a}] \| = (I \setminus X) \cup Y$. By the property of unions and part 4, it lies in $U$ exactly when $X \notin U$ or $Y \in U$, which by the hypothesis of the induction says that $\psi$ fails or $\chi$ holds in the ultraproduct. For $\leftrightarrow$ the set is $(X \cap Y) \cup ((I \setminus X) \cap (I \setminus Y))$, which lies in $U$ exactly when $X$ and $Y$ both lie in $U$ or both do not. For $\forall y \, \psi$, let $Z$ be the set of $i$ such that $\psi$ holds at $\vec{a}(i)$ and each $b \in A_i$. If $Z \in U$, then for each $b$ in the product $\| \psi[\vec{a}, b] \| \supseteq Z$ lies in $U$, so $\psi$ holds at $[b]$ for each $[b]$. If $Z \notin U$, then $I \setminus Z \in U$. Choose $b(i) \in A_i$ with $\psi$ false at $\vec{a}(i), b(i)$ for $i \notin Z$, and any $b(i)$ for $i \in Z$. Then $\| \psi[\vec{a}, b] \|$ does not meet $I \setminus Z$, so it is not in $U$, and $\psi$ fails at $[b]$. The cases $\neg$, $\to$, $\leftrightarrow$ and $\forall$ use part 4, and they fail for a filter that is not an ultrafilter.
:::

::: solution exr:lsk-automorphisms
Let $\mathfrak{B} \models \varphi[a_1, \dots, a_n, b]$ with $a_i \in A$ and $b \in B$. Let $h$ fix $F = \{ a_1, \dots, a_n \}$ with $h(b) \in A$. By @thm:fol-isomorphism-invariance, $\mathfrak{B} \models \varphi[a_1, \dots, a_n, h(b)]$, so the Tarski-Vaught test holds. @ex:lsk-q-in-r constructs such maps $h$ for $(\mathbb{Q}, <) \subseteq (\mathbb{R}, <)$, and the solution of @exr:lsk-q-substructures does it for subsets of $\mathbb{Q}$.
:::

::: solution exr:lsk-elementary-union
Each tuple of $A$ lies in one $A_k$, so $\mathfrak{A}$ is well defined, and $\mathfrak{A}_k \subseteq \mathfrak{A}$. By @prop:lsk-elementary-chain, $\mathfrak{A}_k \preccurlyeq \mathfrak{A}_m$ for $k \leq m$. Prove the claim for all $k$ at the same time, by induction on $\varphi$. Atomic formulas follow from @prop:fol-substructure-qf, and the connectives from the hypothesis of the induction. Let $\varphi = \exists y \, \psi$ and $\vec{a}$ in $A_k$. A witness in $A_k$ for $\mathfrak{A}_k$ is a witness for $\mathfrak{A}$ by the hypothesis. If $\mathfrak{A} \models \psi[\vec{a}, b]$ with $b \in A_m$, $m \geq k$, then $\mathfrak{A}_m \models \psi[\vec{a}, b]$ by the hypothesis, so $\mathfrak{A}_m \models \varphi[\vec{a}]$, and $\mathfrak{A}_k \models \varphi[\vec{a}]$ since $\mathfrak{A}_k \preccurlyeq \mathfrak{A}_m$. The case $\forall$ follows in the same way with $\neg \exists y \, \neg \psi$.
:::

::: solution exr:lsk-finite-below
Suppose that $T$ is such a set. Then $(\mathbb{N}, <)$ is a model of $T$. Add constants $c, c_0, c_1, \dots$ and the sentences $c_i < c$ and $\neg c_i = c_j$ for $i \neq j$. A finite part has a model $(\mathbb{N}, <)$ with a large value for $c$. A model of the whole set has an element with infinitely many elements below it, a contradiction. A linear order in which each element has finitely many elements below it is a well-order. In a nonempty subset take an element $x$. The least of the finitely many elements of the subset at or below $x$ is least in the subset. The converse fails: $\mathbb{N}$ with one element added above all numbers is a well-order, and the new element has infinitely many elements below it.
:::

::: solution exr:lsk-connected
Suppose that $T$ has the connected graphs as its models. Let $\delta_0$ be $\neg c = d$, $\delta_1$ be $\neg E(c, d)$, and for $n \geq 2$ let $\delta_n$ be
$$ \neg \exists x_1 \cdots \exists x_{n - 1} \, (E(c, x_1) \wedge E(x_1, x_2) \wedge \dots \wedge E(x_{n - 1}, d)) . $$
A finite subset of $T \cup \{ \delta_n : n \geq 0 \}$ contains $\delta_n$ only for $n \leq m$. Take the path with vertices $0, 1, \dots, m + 1$ and edges between $i$ and $i + 1$, with $c = 0$ and $d = m + 1$. It is connected, and a walk of length $n$ from $0$ moves at most $n$ steps, so it does not reach $m + 1$ for $n \leq m$. By compactness the whole set has a model. It is a connected graph by the hypothesis, but no walk joins $c$ and $d$, a contradiction.
:::

::: solution exr:lsk-los
The formulas $(\psi \vee \chi)$, $(\psi \to \chi)$, $(\psi \leftrightarrow \chi)$ and $\forall y \, \psi$ are equivalent to $\neg (\neg \psi \wedge \neg \chi)$, $\neg (\psi \wedge \neg \chi)$, the conjunction of two implications, and $\neg \exists y \, \neg \psi$. Equivalent formulas have the same sets $\| \cdot \|$ and the same truth in the ultrapower. So it suffices to prove the claim for formulas built with $\neg$, $\wedge$ and $\exists$, and the proof of @thm:lsk-los treats these three cases. For the ultrapower each column is $\mathfrak{B}$, so the sets are $\{ i : \mathfrak{B} \models \varphi[a_1(i), \dots, a_n(i)] \}$.
:::

::: solution exr:lsk-skolem
Let $J_0 = \mathbb{N}$. If $J_k \cap S_k$ is infinite, let $J_{k + 1} = J_k \cap S_k$, and otherwise let $J_{k + 1} = J_k \setminus S_k$, which is infinite. Choose $j_k \in J_{k + 1}$ with $j_k > j_{k - 1}$, and let $J = \{ j_0, j_1, \dots \}$. For each $k$, the elements $j_m$ with $m \geq k$ lie in $J_{k + 1}$, so all but finitely many elements of $J$ lie in $S_k$ or all but finitely many lie outside it. Call a set in the list large when it contains all but finitely many elements of $J$. For the sets in the list, exactly one of a set and its complement is large, and the intersection of two large sets is large. The proof of @thm:lsk-los uses these properties. It needs that the list contains each set $\| \varphi[f_1, \dots, f_n] \|$ that the induction meets, and that the witnesses of the case $\exists$ can be chosen among the functions. Least witnesses give such functions, and only countably many formulas and functions occur.
:::

::: solution exr:lsk-lowenheim
Let $C = \{ b_0, g(b_0), g(g(b_0)), \dots \}$. It is countable, as the image of $\mathbb{N}$. The language has only relation symbols, so $C$ is the universe of a substructure $\mathfrak{C}$. For $c \in C$, also $g(c) \in C$, and $\mathfrak{B} \models \varphi[c, g(c)]$. Since $\varphi$ has no quantifiers, $\mathfrak{C} \models \varphi[c, g(c)]$ by @prop:fol-substructure-qf. So $\mathfrak{C} \models \sigma$. For $\forall x \, \forall y \, \exists z \, \varphi$ take $g \colon B^2 \to B$ and the stages $C_0 = \{ b_0 \}$ and $C_{k + 1} = C_k \cup \{ g(c, c') : c, c' \in C_k \}$. The union is countable and the same argument applies. In the same way each sentence $\forall x_1 \cdots \forall x_n \, \exists y \, \varphi$ with $\varphi$ quantifier-free, and each finite conjunction of such sentences, has a countable model if it has a model.
:::
