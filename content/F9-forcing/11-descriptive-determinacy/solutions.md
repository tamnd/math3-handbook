---
title: Solutions
---

## Check yourself

::: answer chk:dsdt-opening
1. Player I wins. She writes $1$, and she answers the bit of II with the opposite bit. Then there are two ones.
2. Player II wins. He answers with opposite bits, so there are two ones after four bits. After the last bit there are $2$ or $3$ ones.
3. Player II always writes $0$. Then no two consecutive bits are both $1$.
4. Player II chooses a list of $A$ before the game and keeps it. He need not tell it to I. But the list must not change during the game. Otherwise an element of $A$ could move back in the list again and again, and II would never treat it.
:::

::: answer chk:dsdt-classes
1. For each $m$ there is an $n$ such that $x_k \ne m$ for all $k > n$. For fixed $m$ and $n$ this is a closed condition. So the set is a countable intersection of $\boldsymbol{\Sigma}^0_2$ sets, and its level is $\boldsymbol{\Pi}^0_3$.
2. A set with one point is closed, and a countable set is a countable union of such sets.
3. With a real: there is a $p \in \mathcal{N}$ that is a permutation of $\omega$ with $y_n = x_{p(n)}$ for all $n$. Without one: for all $m$ and $k$ the number $m$ occurs at least $k$ times in $x$ exactly if it occurs at least $k$ times in $y$. "At least $k$ times" is a quantifier over finite sets of places, and these have codes in $\omega$. So the relation is arithmetical.
4. The set $D$ is a section, $D = U_a$ for some $a$. Then $a \in D \iff (a, a) \in U \iff a \in U_a$. This says only that $a \in D \iff a \in D$.
:::

::: answer chk:dsdt-trees
1. The nodes are the sequences $0 \cdots 0 1 \cdots 1$. A node of the length $n$ has $0, 1, \dots, n$ ones, so the level $n$ has $n + 1$ nodes.
2. $(0, 2, 7) <_{\mathrm{KB}} (0, 5) <_{\mathrm{KB}} (0) <_{\mathrm{KB}} (1) <_{\mathrm{KB}} \emptyset$.
3. The first step. A coanalytic set has no tree with pieces $A_{s, u}$ that get smaller and lead to a branch. So we cannot find the points $x$ and $x'$.
4. For the set $N$, the union of all countable pieces. If $N$ could be uncountable, we would not find the points $x, x' \in A_{s, u} \setminus N$.
:::

::: answer chk:dsdt-regularity
1. The set $O = \mathcal{C}$. The complement of $P$ is countable, and so it is meagre.
2. Property 2. For $z \in \mathcal{C}$ let $B_z$ be the set of the $x$ with $x_{2n} = z_n$ for all $n$. These sets are closed, disjoint and uncountable, and there are uncountably many of them. Property 1 is true, since a countable set is Borel.
3. As $A^*$ is a Borel set that contains $A$, the property of the envelope $\hat{A}$ gives $\hat{A} \setminus A^* \in \mathcal{I}$. In the same way $A^* \setminus \hat{A} \in \mathcal{I}$.
4. At two places. The union of the sets $B_{t^\frown n}$ must be a Borel set, and the union $N$ of the errors $N_t$ must be in $\mathcal{I}$. Both need that there are only countably many nodes $t$.
:::

::: answer chk:dsdt-absoluteness
1. Yes. It says: there is a program that stops for each input $n$ after finitely many steps with the output $x(n)$. This is arithmetical.
2. @thm:dsdt-mostowski, once for $M$ and once for $M[G]$. "The set $B$ is empty" means that each real $x$ is outside of $B$. Since $B$ is $\Delta^1_1(a)$ for a code $a$, this is $\Pi^1_1(a)$.
3. The least uncountable ordinal of $N$ can be greater than the one of $M$, and it need not even be an element of $M$. So "$\omega_1$" would mean different trees. The proof uses a fixed ordinal $\delta \in M$.
4. No. Suppose that ZFC proves that CH is equivalent to a $\Pi^1_2$ sentence $\psi$. ZFC with $\mathbf{V} = \mathbf{L}$ proves CH, so it proves $\psi$. By @cor:dsdt-arithmetic ZF proves $\psi$, and so ZFC proves CH. This is false if ZFC is consistent. The same proof works for a $\Sigma^1_2$ sentence $\psi$.
:::

::: answer chk:dsdt-reals-of-l
1. The conditions are not necessary any more. No stage $L_\kappa$ contains $x$, so there is no code $z$. That the conditions are sufficient is still true: if there is a code, then $x \in L_\delta$.
2. No. Each class is countable. If $A$ were countable, then $\mathcal{C}$ would be a countable union of countable sets.
3. Yes. For $z \in \mathcal{C}$ let $f(z)$ be the sequence $z_0, \ z_0, z_1, \ z_0, z_1, z_2, \ \dots$ of all initial segments one after another. If $z \ne z'$, then $f(z)$ and $f(z')$ differ at infinitely many places. The map $f$ is continuous and injective, so $f(\mathcal{C})$ is a perfect set.
4. No. It is a well-order of the set $\mathcal{N} \cap \mathbf{L}^{M[c]} = \mathcal{N} \cap M$. The real $c$ is not in this set.
:::

::: answer chk:dsdt-games
1. Player II wins: he writes any $x_1 \ne x_0 + 1$. So $\emptyset \notin W$, and the empty position has no rank.
2. Player II wins $G(\{a\})$. His first move is $x_1 = a(1) + 1$, and the other moves are free.
3. At the end of Case 2: from $x \in A$ we get an $n$ with $[x \restriction n] \subseteq A$. For the sequences with infinitely many ones no finite position guarantees the win. All positions are outside $W$, and still I can win.
4. Yes. After the end of a play let the players make moves without meaning. The set of the infinite plays that I wins is open, since the win is certain when the real play ends. The set of the possible moves needs a well-order. Then @thm:dsdt-gale-stewart applies. For each play the winner is known after finitely many moves, so the set is also closed.
:::

::: answer chk:dsdt-determinacy
1. Each strategy of I is a winning strategy, since each result is in $\mathcal{C}$.
2. Without this rule both players could write the empty sequence from some point on. Then there would be no infinite sequence $x$ and no winner.
3. The set $A$ does not have the property of Baire. Otherwise $A \mathbin{\triangle} O$ is meagre for an open $O$. If $O = \emptyset$, then $A$ is meagre and II wins. If not, then $[s] \subseteq O$ for some $s$, the set $[s] \setminus A$ is meagre, and I wins.
4. No. Let $X$ consist of all reals and all nonempty sets of reals. Player I must play a nonempty set of reals, and then II must play an element of it. Player I has no winning strategy, since her set has an element. A winning strategy of II is a choice function for all nonempty sets of reals. With it we can well-order the reals. So under $\mathsf{AD}$ this game is not determined.
:::

::: answer chk:dsdt-large-cardinals
1. The homogeneous set $H$. For $\omega_1$ the theorems of Section 10.3 do not apply. Since $\omega_1 \le 2^{\aleph_0}$, a coloring with $2^{\aleph_0}$ colors can give a different color to each finite subset of $\omega_1$. Then no set with two elements is homogeneous.
2. For each ordinal $\kappa$. An order-preserving map of $T_x$ into any ordinal proves that the order of $T_x$ is a well-order. But for a small $\kappa$ player II wins $G^*$ less often, and Case 2 becomes more frequent.
3. The entry "ZFC" in the row "Borel" and the column of the perfect set property. A Borel set is analytic, so @thm:dsdt-perfect-set proves it.
4. There is a strategy $\tau$ such that for all sequences $y$ of moves of II the play is in $A$. Strategies are coded by reals, and "the play is in $A$" is arithmetical in $\tau$, $y$ and the tree of $A$. So the statement is $\Sigma^1_2$ with a parameter in $M$. By @thm:dsdt-shoenfield $M$ and $M[G]$ agree.
:::

## Exercises

::: solution exr:dsdt-six-moves
Player II wins. He answers each bit of I with the opposite bit. Then there are exactly three ones, and $3$ is not divisible by $4$.

Let II begin. He still wins, but with another plan. He writes $0$, and then he answers each bit of I with the opposite bit. After five bits there are two ones. I writes the last bit, so there are two or three ones in the end.
:::

::: solution exr:dsdt-rationals
Each set $\{q\}$ is closed, and $\mathbb{Q}$ is a countable union of such sets. So $\mathbb{Q}$ is $\boldsymbol{\Sigma}^0_2$.

Suppose that $\mathbb{Q}$ is $\boldsymbol{\Pi}^0_2$. Then $\mathbb{R} \setminus \mathbb{Q} = \bigcup_i F_i$ with closed sets $F_i$. No $F_i$ contains an interval, since each interval contains a rational number. So each $F_i$ is nowhere dense. Together with the sets $\{q\}$ the sets $F_i$ cover $\mathbb{R}$. So $\mathbb{R}$ is a countable union of nowhere dense sets. This contradicts @thm:baire-category.
:::

::: solution exr:dsdt-finite-win
Let $A = \{a_0, \dots, a_{k - 1}\}$. One move is enough: II plays an $x_1$ that is greater than $a_0(1), \dots, a_{k - 1}(1)$. All other moves of II are free.

Let $A = \{a_0, a_1, \dots\}$. In his move number $n$ player II plays $x_{2n + 1} = a_n(2n + 1) + 1$. So $x \ne a_n$ for each $n$, and II wins. Here in general each move is important. If the set $A$ meets each $[s]$, then after finitely many moves it is never certain that II wins.
:::

::: solution exr:dsdt-singletons
Let $x \ne a$, and let $n$ be a place with $x_n \ne a_n$. Then the open set $[x \restriction (n + 1)]$ contains $x$ and not $a$. So the complement of $\{a\}$ is open.

The tree is $\{a \restriction n : n \in \omega\}$. It has exactly one node of each length.

This is also the general answer: $[T]$ has exactly one element if and only if $T$ has exactly one node of each length. If $T$ has this property, then the nodes extend each other, because the initial segment of length $m$ of a node is the only node of length $m$. So their union is the only branch. Conversely, let $T$ have exactly one branch $x$. Each node is an initial segment of a branch, so it is some $x \restriction n$, and all of these are in $T$.
:::

::: solution exr:dsdt-countable-operations
For $y \in \mathcal{N}$ let $y' = (y_1, y_2, y_3, \dots)$. Let
$$ F = \{(x, y) : (x, y') \in F_{y_0}\} , \qquad K = \{(x, y) : (x, (y)_i) \in F_i \text{ for all } i \in \omega\} . $$
*The union.* The set $F$ is closed. If $(x, y) \notin F$, then all points $(\tilde{x}, \tilde{y})$ near $(x, y)$ have the same first term $\tilde{y}_0 = y_0$, and $(\tilde{x}, \tilde{y}')$ is in the open complement of $F_{y_0}$. A real $x$ is in the projection of $F$ if and only if there are an $i$ and a $z$ with $(x, z) \in F_i$. So the projection is $\bigcup_i A_i$.

*The intersection.* The maps $(x, y) \mapsto (x, (y)_i)$ are continuous. So $K$ is an intersection of closed sets. If $x$ is in its projection, then $x \in A_i$ for all $i$. Conversely, let $x \in A_i$ for all $i$. For each $i$ we choose a $y^i$ with $(x, y^i) \in F_i$. This is the place where we need countable choice. The real $y$ with $(y)_i = y^i$ for all $i$ is a witness for $x$. (If only the sets $A_i$ are given, we also need countable choice for the sets $F_i$, in both parts.)
:::

::: solution exr:dsdt-no-universal-borel
Suppose that $U$ is such a set. The map $x \mapsto (x, x)$ is continuous, so $\{x : (x, x) \in U\}$ is a Borel set. Its complement $E$ is Borel too, so $E = U_a$ for some $a$. Then $a \in E \iff (a, a) \in U \iff a \notin E$, a contradiction.

@prop:dsdt-borel-strict gives a universal set $U^\alpha$ for each single level. No countable level contains all Borel sets. To put all the $U^\alpha$ together we would need $\omega_1$ steps, and the exercise shows that no Borel set does this.
:::

::: solution exr:dsdt-borel-continuum
The set $B$ is analytic by @prop:dsdt-closure. By @thm:dsdt-perfect-set it has a perfect subset, and this set contains the image of an injective map $\mathcal{C} \to \mathcal{N}$. So there is an injection from $\mathcal{C}$ into $B$. There is an injection from $\mathcal{N}$ into $\mathcal{C}$: write $x$ as $x_0$ ones, a zero, $x_1$ ones, a zero, and so on. So $\mathcal{N}$ injects into $B$, and $B \subseteq \mathcal{N}$. By the theorem of Cantor, Schröder and Bernstein there is a bijection.

*The number of Borel sets.* Each analytic set is the projection of $[T]$ for a tree $T$ on $\omega \times \omega$. Such a tree is a subset of a countable set, so there are at most $2^{\aleph_0}$ analytic sets, and at most as many Borel sets. The sets with one element show that there are at least $2^{\aleph_0}$. The number of all sets of reals is $2^{|\mathcal{N}|} = 2^{2^{\aleph_0}}$. By Cantor's theorem it is greater. So most sets of reals are not Borel.
:::

::: solution exr:dsdt-cantor-bendixson
1. We have $S' \subseteq S$, so the trees $T_\alpha$ decrease. Suppose that $T_\alpha \ne T_{\alpha + 1}$ for all $\alpha < \omega_1$. Let $s_\alpha$ be the first node, in a fixed list of $\omega^{<\omega}$, that is in $T_\alpha \setminus T_{\alpha + 1}$. For $\alpha < \beta$ we have $s_\beta \in T_\beta \subseteq T_{\alpha + 1}$, so $s_\alpha \ne s_\beta$. So $\alpha \mapsto s_\alpha$ is an injection from $\omega_1$ into a countable set, a contradiction.

2. Let $x \in [T_\alpha] \setminus [T_{\alpha + 1}]$. Then some node $s = x \restriction n$ is in $T_\alpha \setminus T_{\alpha + 1}$. So any two extensions of $s$ in $T_\alpha$ are comparable, and $x$ is the only branch of $T_\alpha$ that extends $s$. So $s$ determines $x$, and there are only countably many $s$.

3. As $F$ is closed, $F = [T]$. Let $\gamma < \omega_1$ be such that $T_\gamma = T_\infty$.

   *The case $T_\infty = \emptyset$.* Let $x \in [T]$, and let $\alpha$ be the least ordinal with $x \notin [T_\alpha]$. Then $\alpha \ne 0$. For a limit ordinal $\lambda$ we have $[T_\lambda] = \bigcap_{\alpha < \lambda} [T_\alpha]$, so $\alpha$ is no limit. So $\alpha = \beta + 1$ and $x \in [T_\beta] \setminus [T_{\beta + 1}]$. So $F$ is a union of countably many countable sets.

   *The case $T_\infty \ne \emptyset$.* We have $(T_\infty)' = T_\infty$, so each node $s \in T_\infty$ has two extensions in $T_\infty$ of which neither extends the other. So each node has a proper extension and is an initial segment of a branch. The set $[T_\infty] \subseteq F$ is closed and not empty. Let $x \in [T_\infty]$ and $n \in \omega$. One of the two extensions of $x \restriction n$ is not an initial segment of $x$. A branch through it is a point $y \ne x$ of $[T_\infty]$ with $y \restriction n = x \restriction n$. So $x$ is not isolated.

   *The example.* The nodes of $T$ are $0^n$ (this is $n$ zeros) and $0^n 1 0^k$. The node $0^n$ has the extensions $0^n 1$ and $0^{n + 1}$, so it is in $T_1$. All extensions of $0^n 1 0^k$ are comparable, so this node is not in $T_1$. So $T_1 = \{0^n : n \in \omega\}$, and $T_2 = \emptyset$. The set is countable: it consists of the zero sequence and the sequences with one $1$.
:::

::: solution exr:dsdt-codes-of-omega
A linear order of the infinite set $\omega$ has the type $\omega$ if and only if each element has only finitely many predecessors. So $x \in W$ if and only if $<_x$ is a linear order of $\omega$ and
$$ \text{for all } n \text{ there is an } m \text{ such that for all } k : \ \text{if } k <_x n, \text{ then } k \le m . $$
"The relation $<_x$ is a linear order" says something about all pairs and triples of numbers, and for each of them it looks at finitely many terms of $x$. So this is a closed set. For fixed $n$ and $m$ the condition "for all $k$" is closed too. With the union over $m$ we get $\boldsymbol{\Sigma}^0_2$, and with the intersection over $n$ we get $\boldsymbol{\Pi}^0_3$. So $W$ is a $\boldsymbol{\Pi}^0_3$ set.

The set $\mathrm{WO}$ is not a Borel set. To recognize one fixed type, numbers are enough. To recognize that $<_x$ is a well-order of *some* type, a quantifier over reals is necessary.
:::

::: solution exr:dsdt-other-first
In $G(A^+)$ the first move $x_0$ of I has no meaning. Let $y = (x_1, x_2, x_3, \dots)$. In the rest of the play II writes $y_0, y_2, \dots$, and I writes $y_1, y_3, \dots$. Player II wins if $y \in A$. So after the first move II has the role of the first player of $G(A)$.

- If $\tau$ is a winning strategy of I in $G(A)$, then II wins $G(A^+)$: he ignores $x_0$ and plays $y_{2k} = \tau(y \restriction 2k)$.
- If $\rho$ is a winning strategy of II in $G(A)$, then I wins $G(A^+)$: she plays $x_0 = 0$ and then $y_{2k + 1} = \rho(y \restriction (2k + 1))$.
- If $\rho^+$ is a winning strategy of II in $G(A^+)$, then I wins $G(A)$ with $\tau(p) = \rho^+(0^\frown p)$.
- If $\tau^+$ is a winning strategy of I in $G(A^+)$ with the first move $c$, then II wins $G(A)$ with $\rho(p) = \tau^+(c^\frown p)$.

So one game is determined if and only if the other one is, and different players win them.

For the last question let $A = \{x : x_0 = 0\}$. Player I wins $G(A)$ with $x_0 = 0$, and she wins $G(\mathcal{N} \setminus A)$ with $x_0 = 1$. So it is not enough to take the complement. The players must also change their roles.
:::

::: solution exr:dsdt-ad-no-wellorder
Suppose that the reals have a well-order, and let $\kappa$ be the least ordinal that is equinumerous with $\mathcal{C}$. A perfect set $P \subseteq \mathcal{C}$ has the form $[T]$, and the tree $T$ can be coded by a real. So there is a list $(P_\alpha)_{\alpha < \kappa}$ of all perfect subsets of $\mathcal{C}$. Each $P_\alpha$ contains an injective image of $\mathcal{C}$, so it is equinumerous with $\kappa$.

By recursion on $\alpha < \kappa$ let $a_\alpha$ be the least element of $P_\alpha$, in the given well-order, that is different from all $a_\beta$ and $b_\beta$ with $\beta < \alpha$. Let $b_\alpha$ be the least element of $P_\alpha$ that is different from $a_\alpha$ and from all $a_\beta$ and $b_\beta$ with $\beta < \alpha$. This is possible, since we avoid fewer than $\kappa$ points. Let $A = \{a_\alpha : \alpha < \kappa\}$. No $b_\alpha$ is in $A$.

Each perfect set $P_\alpha$ contains the point $b_\alpha \notin A$ and the point $a_\alpha \in A$. So neither $A$ nor $\mathcal{C} \setminus A$ has a perfect subset. By part 1 of @thm:dsdt-perfect-set-game I has no winning strategy in the perfect set games for $A$ and for $\mathcal{C} \setminus A$. By $\mathsf{AD}$ II has one in both games. By part 2 both sets are countable. So $\mathcal{C}$ is countable, a contradiction.
:::

::: solution exr:dsdt-ad-choice
In his first move I plays a number $n = x_0$. His later moves have no meaning. Player II wins if the real $(x_1, x_3, x_5, \dots)$ of his moves is in $A_n$.

Player I has no winning strategy. Suppose that $\tau$ is one, and let $n$ be its first move. The set $A_n$ has an element $y$. If II plays the terms of $y$, then he wins against $\tau$, a contradiction. By $\mathsf{AD}$ II has a winning strategy $\rho$. Let $f(n)$ be the real of the moves of II that $\rho$ gives if I plays $n, 0, 0, 0, \dots$. Then $f(n) \in A_n$. This defines $f$ without any further choice.

For a family with real indices I must play the real $x$ with infinitely many moves, one after another. Then II must give the first terms of his answer when he knows only finitely many terms of $x$. And I can adapt the later terms of $x$ to the answers of II. So the step "I has no winning strategy" fails: a strategy of I does not fix $x$ before II plays. If the sets $A_n$ do not consist of reals, then II cannot name an element of $A_n$ with countably many numbers.
:::

::: solution exr:dsdt-real-in-l
By @thm:dsdt-l-wellorder the set $\mathcal{N} \cap \mathbf{L}$ is $\Sigma^1_2$. So "$x \notin \mathbf{L}$" is a $\Pi^1_2$ statement about $x$, and "there is a real $x$ with $x \notin \mathbf{L}$" is $\Sigma^1_3$. The sentence "each real is in $\mathbf{L}$" is its negation, so it is $\Pi^1_3$.

Suppose that ZFC proves that this sentence $\varphi$ is equivalent to a sentence $\psi$ that is $\Sigma^1_2$ or $\Pi^1_2$. Suppose also that ZFC has a countable transitive model $N$. Then $M = \mathbf{L}^N$ is a countable transitive model of ZFC and $\mathbf{V} = \mathbf{L}$ (@thm:cstr-minimal, @thm:gchl-choice). Let $M[G]$ be the extension of @ex:dsdt-changes. It is a model of ZFC. So $\varphi$ and $\psi$ are equivalent in $M$ and in $M[G]$. By @ex:dsdt-changes $\varphi$ is true in $M$ and false in $M[G]$. But $M$ and $M[G]$ have the same ordinals, so by @thm:dsdt-shoenfield they agree on $\psi$. This is a contradiction.
:::

::: solution exr:dsdt-coanalytic-thin
1. Suppose that $t_\delta = t_\varepsilon$. So the same sentences are true in $L_\delta$ and in $L_\varepsilon$. Map the element of $L_\delta$ that the formula $\varphi$ defines to the element of $L_\varepsilon$ that $\varphi$ defines. "There is exactly one $v$ with $\varphi(v)$", "$\varphi$ and $\psi$ define the same element", and "the element of $\varphi$ is a member of the element of $\psi$" are sentences. So the map is well defined and an isomorphism from $(L_\delta, \in)$ to $(L_\varepsilon, \in)$. Isomorphic transitive sets are equal. So $L_\delta = L_\varepsilon$ and $\delta = \varepsilon$.

2. Suppose that $D$ is bounded below $\omega_1$, and let $\gamma < \omega_1$ be the least ordinal that is greater than all members of $D$. The stage $L_{\omega_2}$ satisfies $\sigma^+$ and the axioms of ZF without the power set axiom, and it contains all countable stages, all reals and $\omega_1$. So it defines the set $D$ correctly. The ordinal $\gamma$ is definable in $L_{\omega_2}$ without parameters.

   Let $K$ be the set of all elements of $L_{\omega_2}$ that are definable in it without parameters. If "there is a $v$ with $\varphi(v, a_1, \dots, a_n)$" is true in $L_{\omega_2}$ with $a_1, \dots, a_n \in K$, then the $<_{\mathbf{L}}$-least such $v$ is definable, since the $a_i$ are. So it is in $K$. By the test of Tarski and Vaught $K$ is an elementary submodel. It is countable, since there are only countably many formulas. By @thm:gchl-condensation its collapse $\pi$ maps it onto some $L_\eta$ with $\eta < \omega_1$. The sentence $\sigma^+$ is true in $L_\eta$. An element that $\varphi$ defines in $L_{\omega_2}$ goes to the element that $\varphi$ defines in $L_\eta$. So each element of $L_\eta$ is definable in $L_\eta$, and $\eta \in D$.

   We have $\gamma \in K$. The least surjection from $\omega$ to $\gamma$ (if $\gamma > 0$) and each number are in $K$, so $\gamma \subseteq K$. So $\pi(\gamma) = \gamma$, and $\gamma < \eta$. But $\eta \in D$ implies $\eta < \gamma$, a contradiction.

3. Let $t \in \mathcal{C}$. We call a sentence *$t$-true* if $t$ has the value $1$ at its number. Consider these conditions:

   - (a) $t$ has the value $0$ at each number that is not the number of a sentence, and the set of the $t$-true sentences is closed under proofs, contains exactly one of $\varphi$ and $\neg \varphi$ for each sentence $\varphi$, and contains $\sigma^+$ and the axiom of extensionality;
   - (b) for each formula $\varphi(v)$ the sentence "if there is a $v$ with $\varphi(v)$, then there is exactly one $\vartheta$-least $v$ with $\varphi(v)$" is $t$-true.

   Let $t$ satisfy them. Take the formulas $\varphi(v)$ for which "there is exactly one $v$ with $\varphi(v)$" is $t$-true. Call two of them equal if the sentence "they define the same element" is $t$-true, and take from each class the formula with the least number. Let $\varphi \mathrel{E} \psi$ if "the element of $\varphi$ is a member of the element of $\psi$" is $t$-true. This gives a structure $H_t$. Its domain is infinite, since each natural number is definable. We number the domain and get a structure on $\omega$ that is arithmetical in $t$. By induction on formulas a statement is true in $H_t$ about some elements exactly if the sentence that speaks about their definitions is $t$-true. In the step for "there is" condition (b) gives a definable example. So the sentences that are true in $H_t$ are the $t$-true ones, and each element of $H_t$ is definable in $H_t$.

   We claim: $t \in A$ if and only if (a), (b) and
   - (c) $H_t$ is well-founded.

   Let $t = t_\delta$ with $\delta \in D$. Then (a) holds. Condition (b) holds, since $<_{\mathbf{L}}$ well-orders $L_\delta$ and $\vartheta$ defines it there. And $H_t$ is isomorphic to $L_\delta$, so it is well-founded. Conversely, if (a), (b) and (c) hold, then the collapse of $H_t$ is a transitive set in which $\sigma$ is true. By @thm:cstr-recognition it is $L_\delta$ for some $\delta$. It is countable, so $\delta < \omega_1$. Each of its elements is definable, and $\sigma^+$ is true in it. So $\delta \in D$ and $t = t_\delta$.

   The conditions (a) and (b) are arithmetical. Condition (c) says that for each real $w$ there is an $n$ such that $w(n + 1) \mathrel{E} w(n)$ is false. So $A$ is $\Pi^1_1$.

4. A perfect set is uncountable. For each $\beta < \omega_1$ there are only countably many $t_\delta$ with $\delta < \beta$. So the ordinals $\delta$ with $t_\delta \in P$ are not bounded below $\omega_1$. Let $x$ be a real for which $<_x$ is a linear order of $\omega$. We claim: $x \in \mathrm{WO}$ if and only if some $t \in P$ and some real $h$ have this property: $h$ maps $\omega$ into the ordinals of $H_t$, and $m <_x n$ implies $h(m) \mathrel{E} h(n)$.

   Let there be such $t$ and $h$. As $t \in A$, the structure $H_t$ is well-founded. So $<_x$ has no infinite decreasing sequence. Conversely, let $x \in \mathrm{WO}$, and let $\varepsilon < \omega_1$ be the type of $<_x$. There is a $t_\delta \in P$ with $\delta > \varepsilon$. The ordinals of $L_\delta$ are the $\xi < \delta$. So the isomorphism from $<_x$ to $\varepsilon$ gives a map $h$ into the ordinals of $H_t$.

   The set $P$ is closed, and the other conditions are arithmetical in $x$, $t$ and $h$. So $\mathrm{WO}$ would be analytic. This contradicts @prop:dsdt-wo. So $A$ has no perfect subset, and it is uncountable by the parts 1 and 2.
:::

::: solution exr:dsdt-covering-game
1. We number the finite unions of basic sets. Player I plays any number, and its parity is the bit. Player II plays the number of $O_n$. He loses if the set with this number is larger than permitted. So I wins on a certain set $B \subseteq \mathcal{N}$, and this is a game $G(B)$.

2. Let $\rho$ be a winning strategy of II. For a sequence $s$ of $n + 1$ bits let $O_s$ be the answer of $\rho$ in the move number $n$ after I has played the bits of $s$. Let $O$ be the union of all $O_s$ for $s \ne \emptyset$. It is open, and there are $2^{n + 1}$ sequences of length $n + 1$. So
   $$ \mu(O) \le \sum_{n = 0}^{\infty} 2^{n + 1} \cdot \frac{\varepsilon}{4^{n + 1}} = \sum_{n = 0}^{\infty} \frac{\varepsilon}{2^{n + 1}} = \varepsilon . $$
   Let $x \in A$. If I plays the bits of $x$, then II wins with $\rho$. So $x \in O_{x \restriction (n + 1)}$ for some $n$. So $A \subseteq O$ and $\mu^*(A) \le \varepsilon$.

3. Let $\tau$ be a winning strategy of I. Let $Z$ be the set of all results $x \in \mathcal{C}$ of plays that follow $\tau$ and in which all moves of II are permitted. Then $Z \subseteq A$. We have $x \in Z$ if there is a real $y$, the list of the moves of II, such that all these moves are permitted and $\tau$ answers them with the bits of $x$. The set of the permitted moves can be coded in a real. So by @prop:dsdt-closure $Z$ is analytic.

   Suppose that $Z$ is a null set. Then $Z$ is contained in an open set $V$ with $\mu(V) \le \varepsilon / 4$. Write $V$ as a union of disjoint basic sets $[s_0], [s_1], \dots$. The sum of their measures is $\mu(V)$. For each $n \ge 0$ there is a $k_n$ such that the sets with the index $k_n$ or greater have a total measure of at most $\varepsilon / 4^{n + 1}$, where $k_0 = 0$ and $k_n \le k_{n + 1}$. In his move number $n$ let II play the union $O_n$ of the $[s_i]$ with $k_n \le i < k_{n + 1}$, where we take $k_{n + 1} > k_n$. This is permitted, and $V = \bigcup_n O_n$. Let I follow $\tau$. The result $x$ is in $Z \subseteq V$, so II wins. This is a contradiction. (If $V$ is a union of only finitely many basic sets, II plays all of them first and later the empty set.)

4. For each $n \ge 1$ choose an open set $V_n \supseteq A$ with $\mu(V_n) \le \mu^*(A) + 1/n$. Open sets are coded by reals, so @exr:dsdt-ad-choice permits these choices. Let $B = \bigcap_n V_n$. Then $B \supseteq A$ is a Borel set with $\mu(B) = \mu^*(A)$.

   Each Borel set $B' \supseteq A$ satisfies $\mu(B') \ge \mu^*(A)$, since we can cover $B'$ by open sets of almost the same measure. So $B$ is an envelope of $A$ for the null sets as in @lem:dsdt-envelope. We found it without Zorn's lemma. So under $\mathsf{AD}$ the proof of @thm:dsdt-baire-property works for the measure, and analytic sets are measurable.

   Suppose that $Z \subseteq B \setminus A$ is analytic and not a null set. Then $Z$ is measurable, and it contains a Borel set $C$ with $\mu(C) > 0$. The Borel set $B \setminus C$ contains $A$, and its measure is smaller than $\mu^*(A)$, a contradiction.

   Now consider the covering game for the set $B \setminus A$ and any rational $\varepsilon > 0$. By part 3 I has no winning strategy. By $\mathsf{AD}$ II has one, and $\mu^*(B \setminus A) \le \varepsilon$ by part 2. So $B \setminus A$ is a null set, and $A$ is measurable.
:::

::: solution exr:dsdt-delta-two
1. The empty position is in $S$, since $G(A)$ is not determined. Each initial segment of a member of $S$ is in $S$. Let $p \in S$, and let I have the move. If I had a winning strategy in $G(A, p^\frown m)$ for some $m$, she would have one in $G(A, p)$. If II had a winning strategy in $G(A, p^\frown m)$ for all $m$, he would have one in $G(A, p)$. Both are false. So for some $m$ the game $G(A, p^\frown m)$ is not determined, and $p^\frown m \in S$. If $p^\frown m \notin S$, then the game at $p^\frown m$ is determined, and I does not win it. So II wins it. In the same way, if II has the move in $p \in S$ and $p^\frown m \notin S$, then I wins at $p^\frown m$.

2. The set $[S]$ is closed in $\mathcal{N}$ and not empty, and so it is a complete metric space. As $A$ is $\boldsymbol{\Delta}^0_2$, both $A$ and its complement are countable unions of closed sets. So $[S]$ is a countable union of closed sets, each of which is contained in $A$ or in the complement of $A$. By @thm:baire-category one of them contains a nonempty open subset of $[S]$. This subset contains $[S] \cap [p]$ for some $p \in S$.

3. While the position is in $S$ and I has the move, she plays the least $m$ with $p'^\frown m \in S$. If the play stays in $S$ forever, then the result is in $[S] \cap [p] \subseteq A$, and I wins. If II makes a move that leaves $S$, then I has a winning strategy at the new position $q$ by step 1. From then on she uses it. (There are only countably many positions $q$. We choose one winning strategy for each of them before the game.) So I wins $G(A, p)$. But $p \in S$ says that this game is not determined.

4. If $[S] \cap [p] \cap A = \emptyset$, then II wins $G(A, p)$ by the same argument with the roles exchanged. So both cases of step 2 are impossible, and $G(A)$ is determined.

   For a $\boldsymbol{\Sigma}^0_2$ set $A$ the complement is only a countable intersection of open sets, and step 2 fails. For example, $[S]$ could be $\mathcal{C}$ and $A \cap [S]$ the set of the sequences with finitely many ones. Then no $[S] \cap [p]$ is contained in $A$ or in its complement. The proof for $\boldsymbol{\Sigma}^0_2$ sets removes more positions from the tree, in a recursion of transfinite length.
:::

::: solution exr:dsdt-ones-program
The function `OnesWinner(n, m, 0)` gives the winner. These are the lengths $n$ with $1 \le n \le 20$ for which I wins:

| $m$ | $n$ |
| --- | --- |
| $1$ | all $n$ |
| $2$ | all odd $n$ |
| $3$ | $1, 5, 7, 11, 13, 17, 19$ |
| $4$ | $1, 7, 9, 15, 17$ |
| $5$ | $1, 9, 11, 19$ |
| $6$ | $1, 11, 13$ |
| $7$ | $1, 13, 15$ |
| $8$ | $1, 15, 17$ |

*The rule.* Let $m \ge 2$. Player I wins if and only if $n = 2k + 1$ is odd and $m$ divides $k$ or $k + 1$.

*Odd length.* Let $n = 2k + 1$. If $m$ divides $k + b$ with $b \in \{0, 1\}$, then I writes $b$ first and then answers with opposite bits. There are $k + b$ ones, and she wins. If $m$ divides neither $k$ nor $k + 1$, then II answers with opposite bits. There are $k$ ones after $2k$ bits, and $k$ or $k + 1$ ones at the end. So II wins.

*Even length.* Let $n = 2k \ge 2$. If $m$ does not divide $k$, then II always answers with the opposite bit, and there are $k$ ones. If $m$ divides $k$, then II answers with opposite bits in the first $k - 1$ pairs, and he copies the last bit of I. There are $k - 1$ or $k + 1$ ones. As $m \ge 2$, neither number is divisible by $m$. So II wins.

The test of the package compares this rule with the program for all $m \le 8$, all $n \le 20$ and all remainders.
:::

::: solution exr:dsdt-lean
```lean
import Mathlib

/-- A finite game tree. At a leaf, `true` means that player I wins. -/
inductive GameTree
  | leaf (win : Bool)
  | node (n : Nat) (next : Fin (n + 1) → GameTree)

namespace GameTree

/-- Player I can force a win. The first argument says if I is to move. -/
def WinsI : Bool → GameTree → Prop
  | _, leaf w => w = true
  | true, node _ next => ∃ m, WinsI false (next m)
  | false, node _ next => ∀ m, WinsI true (next m)

/-- Player II can force a win. -/
def WinsII : Bool → GameTree → Prop
  | _, leaf w => w = false
  | true, node _ next => ∀ m, WinsII false (next m)
  | false, node _ next => ∃ m, WinsII true (next m)

theorem not_winsI (t : GameTree) : ∀ b, ¬ WinsI b t ↔ WinsII b t := by
  induction t with
  | leaf w => intro b; cases b <;> simp [WinsI, WinsII]
  | node n next ih => intro b; cases b <;> simp [WinsI, WinsII, ih]

/-- Exactly one of the two players can force a win. -/
theorem determined (b : Bool) (t : GameTree) :
    (WinsI b t ∨ WinsII b t) ∧ ¬ (WinsI b t ∧ WinsII b t) := by
  rw [← not_winsI t b]
  exact ⟨Classical.em _, fun h => h.2 h.1⟩

end GameTree
```

The type `Fin (n + 1)` has at least one element, so each node has a next tree. The first argument of `WinsI` and `WinsII` says if player I has the move. By induction on the tree, "I cannot force a win" is the same statement as "II can force a win". The negation of "for some move" is "for all moves not", and the induction hypothesis treats the next trees. Then the law of the excluded middle gives the claim.

Consider an infinite game in which the winner is known when the play leaves a finite tree. The set of the plays that I wins is open and closed. In the proof of @thm:dsdt-gale-stewart all ranks are then finite, and the recursion for the sets $W_\alpha$ is the recursion on the tree.
:::
