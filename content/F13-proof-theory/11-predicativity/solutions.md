---
title: Solutions
---

## Check yourself

::: answer chk:pdic-opening

1. $\omega^{\varepsilon_0 \cdot 2 + 1} = \omega^{\varepsilon_0} \cdot \omega^{\varepsilon_0} \cdot \omega = \varepsilon_0^2 \cdot \omega$.
2. All members are equal to $\varepsilon_0$, since $\omega^{\varepsilon_0} = \varepsilon_0$. One has to begin above the fixed point, for example with $\varepsilon_0 + 1$.
3. An ordinal $\varepsilon_\alpha$ is a power of $\omega$. But $\varepsilon_0 \cdot 2 = \omega^{\varepsilon_0} \cdot 2$ has two terms in the normal form of Cantor. One can also compute $\omega^{\varepsilon_0 \cdot 2} = \varepsilon_0^2 > \varepsilon_0 \cdot 2$.
:::

::: answer chk:pdic-veblen

1. $\varphi_0(\varphi_2(3)) = \varphi_2(3) < \varphi_1(\varphi_2(3) + 1)$. The first two are equal, since $\varphi_0$ does not move the values of $\varphi_2$. The third one is larger than $\varphi_1(\varphi_2(3)) = \varphi_2(3)$.
2. $\varphi_1(\varphi_2(\beta)) = \varphi_2(\beta)$. So these are the values $\varphi_2(\beta)$ that are below $\varphi_3(0)$. They are the $\varphi_2(\beta)$ with $\beta < \varphi_3(0)$, because $\varphi_2(\varphi_3(0)) = \varphi_3(0)$.
3. $\varepsilon_{\omega} = \varphi_1(\omega)$ is below $\Gamma_0$, and so is $\varepsilon_{\omega} + 5$. By @prop:pdic-gamma-closed the value of $\varphi$ at these two ordinals is below $\Gamma_0$ too.
:::

::: answer chk:pdic-codes

1. The first one is $\varphi_1(1 + 1 + 1)$, since $\varphi_0$ does not move it. $\varepsilon_0^2 = \omega^{\varepsilon_0 \cdot 2}$ has the code $\varphi_0(\varphi_1(0) + \varphi_1(0))$. The third one is a code already: $\varphi_2(\varphi_1(1 + 1 + 1 + 1 + 1))$. The argument is a single term, but its index 1 is smaller than 2.
2. The first one breaks rule 1, since the argument is a single term with a larger index. The second one breaks rule 2: it is $1 + \omega$, and the terms go up.
3. The indices are $1 < 2$. So compare $\varphi_0(\varphi_2(0) + 1)$ with $\varphi_2(1)$. The indices are $0 < 2$. So compare $\varphi_2(0) + 1$ with $\varphi_2(1)$. The first terms have the same index, and $0 < 1$. The answer is $<$.
:::

::: answer chk:pdic-girard-hirst

1. The numbers 1, 3 and 4 are true at the stage 4. The order is $0 < 2 < 4 < 3 < 1$.
2. $a_3 = \omega^T \cdot 2 + \omega^{(1, 0)} \cdot 2 + \omega^{(3, 1)}$ and $a_4 = \omega^T \cdot 2 + \omega^{(1, 0)} \cdot 2 + \omega^{(3, 0)} \cdot 6 + \omega^{(4, 1)}$.
3. "The number $n$ is true" speaks of all later stages. It is a $\Pi^0_1$ formula, and $\mathsf{RCA}_0$ need not have the set of the true numbers. So one cannot walk through them in the theory. The falling sequence comes from the principle, by way of $\omega^{X'}$.
:::

::: answer chk:pdic-ramified

1. The largest index is 3, so the level is 3. The part $\exists Y^1 \, \neg Y^1(1)$ has the rank $\omega$, and with $\vee$ we get $\omega + 1$. The whole formula has the rank $\max(\omega \cdot 3, \omega + 2) = \omega \cdot 3$.
2. All sets of a finite level. The rank is $\max(\omega \cdot \omega, 1) = \omega^2$.
3. $B$ was defined by a quantifier over the sets of level 0, and $B$ has level 1. So it does not speak about itself. The quantifier $\exists Y^2$ comes later, and it ranges over things that were there before.
:::

::: answer chk:pdic-elimination

1. $\omega \cdot 2 = \omega + \omega^1$. So two steps with $\gamma = 1$ give the height $\varphi_1(\varphi_1(\varepsilon_0)) = \varepsilon_{\varepsilon_{\varepsilon_0}}$.
2. In the last lines, for the height after the cut. There $\varphi_{\delta}(\varphi_{\gamma}(\alpha)) = \varphi_{\gamma}(\alpha)$ is used. The index $\delta$ depends on the rank of the cut, and it can be any ordinal below $\gamma$.
3. An instance $F(A)$ with a set $A$ of level $\delta$ can have a rank of $\omega \cdot \delta$ or more, and this can be as large as the rank of $\forall X^{\delta} F$ or larger. Then the new cut is not allowed.
:::

::: answer chk:pdic-gamma

1. $\rho = \omega = 0 + \omega^1$. The height without cuts is $\varphi_1(\varepsilon_0) = \varepsilon_{\varepsilon_0}$, and the type is at most $2^{\varepsilon_{\varepsilon_0}} = \varepsilon_{\varepsilon_0}$.
2. The set $\{ x : X(x) \}$ has level 0. So @eq:pdic-inversion gives $\vdash^{\alpha}_{\rho} \mathrm{TI}_\sqsubset(X)$ with the same $\alpha$ and $\rho$, and property 2 of the definition applies.
3. No. The theorem of Feferman and Schütte is about their own systems, and reachable ordinals are defined in another way. It would show that our model is weaker than their systems.
:::

::: answer chk:pdic-kruskal

1. Yes, in two ways. The root must go to the root, because no other node has two nodes below it. The other two nodes then go to one of the two branches, in their order.
2. A root with five leaves has the ordinal $F_4(0, 0) = \varphi_0(0) = 1$. The second tree has the ordinal $1 + 1 = 2$.
3. The letters of the words $w_0, w_1, \dots$ come from different trees $T_i$. The lemma of Higman needs one well-quasi-order that contains all these letters.
:::

::: answer chk:pdic-computing

1. $\varepsilon_0$, $\varepsilon_1$, $\varphi_2(0)$, $\varphi_{\omega}(0)$ and $\varphi_{\varepsilon_0}(0)$: the codes that are one term with an index above 0.
2. The value $E(x, y)$ uses $E(x, d)$ for the children $d$ of $y$, and $E(c, d)$ for children of both nodes. All these values must be there when $E(x, y)$ is filled in.
3. Let both trees be the root with a leaf and a branch of two nodes. If the leaf comes first in $S$ and the branch comes first in $T$, then the leaf takes the branch, and nothing is left for the branch of $S$.
:::

## Exercises

::: solution exr:pdic-sort
$\omega^{\varepsilon_0 + 1} < \varepsilon_0^2 < \varepsilon_1 < \varphi_2(0)$. The codes are $\varphi_0(\varphi_1(0) + 1)$, $\varphi_0(\varphi_1(0) + \varphi_1(0))$, $\varphi_1(1)$ and $\varphi_2(0)$. The first two are powers of $\omega$ with exponents $\varepsilon_0 + 1 < \varepsilon_0 \cdot 2$. The exponent of the second one is below $\varepsilon_1$, so the power is too. And $\varphi_1(1) < \varphi_1(\varphi_2(0)) = \varphi_2(0)$.
:::

::: solution exr:pdic-normal-forms

1. $\omega^{\omega^{\varepsilon_2}} = \varepsilon_2$, with the code $\varphi_1(1 + 1)$.
2. $\omega^{\varepsilon_0} = \varepsilon_0$, and $\omega$ vanishes before $\varepsilon_0$. The code is $\varphi_1(0) + \varphi_1(0)$.
3. Let $c$ be $\varphi_1(\varphi_3(1) + \varphi_1(0))$. This is a term, since its argument is a sum of two terms. It is a fixed point of $\varphi_0$, so the product with $\omega$ is $\omega^{c + 1}$, with the code $\varphi_0(c + 1)$.
:::

::: solution exr:pdic-tree-pairs

1. Yes. The leaf goes to the leaf. The child with two leaves goes to the grandchild with two leaves. An edge of $S$ becomes a path with two edges.
2. No. If the root of $S$ goes to the root of $T$, then the two branches of $S$ must go to different child subtrees of $T$. A branch has two nodes and does not fit into the leaf. If the root of $S$ goes below the root of $T$, then $S$ lies in the star with three leaves. Below its centre there are no paths with an edge, so no branch fits.
:::

::: solution exr:pdic-rank
Only $x = 0$ satisfies $C$. If $x \ne 0$, then the set $\{ x \}$ contains $x$ and not 0. The formula $C(x)$ has the rank $\omega$. The arrow adds 1 and $\forall x$ adds 1, so the sentence has the rank $\omega + 2$. For $x = 5$ take $A = \{ y : y = 5 \}$. The instance is $5 = 5 \rightarrow 0 = 5$, which is false, and it has the rank 1. The set $\{ x : C(x) \}$ has level 1, so it may not stand in the place of $X^1$. It may stand in the place of $X^2$.
:::

::: solution exr:pdic-epsilon-table
By induction on $\beta$. The function $\varphi_1$ lists the fixed points of $\xi \mapsto \omega^\xi$. The first one is $\varepsilon_0 = e_0$ (@prop:oar-epsilon-zero).

Let $\varphi_1(\beta) = e_\beta$. The tower over $e_\beta + 1$ rises strictly, because $e_\beta + 1 < \omega^{e_\beta + 1}$ and powers keep $<$. Since powers are continuous, its limit is a fixed point, and it is larger than $e_\beta$. If $\xi > e_\beta$ is any fixed point, then $\xi \ge e_\beta + 1$, so $\xi = \omega^\xi \ge \omega^{e_\beta + 1}$, and so on. So $\xi$ is at least the limit. The limit is the next fixed point $\varphi_1(\beta + 1)$.

For a limit $\lambda$ we have $\varphi_1(\lambda) = \sup_{\beta < \lambda} \varphi_1(\beta) = e_\lambda$, since $\varphi_1$ is normal (@thm:pdic-veblen-normal).
:::

::: solution exr:pdic-gamma-normal
*Strictly increasing.* Let $\alpha < \gamma$. Then $0 < \varphi_{\gamma}(0)$, so $\varphi_{\alpha}(0) < \varphi_{\alpha}(\varphi_{\gamma}(0)) = \varphi_{\gamma}(0)$.

*Continuous.* Let $\lambda$ be a limit and $\delta = \sup_{\alpha < \lambda} \varphi_{\alpha}(0)$. For $\gamma < \lambda$ it is enough to take the supremum over $\gamma < \alpha < \lambda$. Since $\varphi_{\gamma}$ is continuous, $\varphi_{\gamma}(\delta) = \sup_{\gamma < \alpha < \lambda} \varphi_{\gamma}(\varphi_{\alpha}(0)) = \delta$. So $\delta$ is a common fixed point of all $\varphi_{\gamma}$ with $\gamma < \lambda$, and $\varphi_{\lambda}(0) \le \delta$. The other direction follows from the first part.

By @thm:tfr-fixed-point there are fixed points above each ordinal. After $\Gamma_0$ take $\Gamma_0 + 1$, $\varphi_{\Gamma_0 + 1}(0)$, and so on, always $\varphi_{\alpha}(0)$ for the last ordinal $\alpha$. The limit is a fixed point. Each fixed point $\xi > \Gamma_0$ is at least $\Gamma_0 + 1$, so $\xi = \varphi_{\xi}(0) \ge \varphi_{\Gamma_0 + 1}(0)$, and so on. So the limit is the next one.
:::

::: solution exr:pdic-two-powers
$\mathsf{ACA}_0$ proves by @thm:pdic-girard-hirst: if $X$ is a well-order, then $\omega^X$ is one. Apply the same to the order $\omega^X$. So $\omega^{\omega^X}$ is a well-order.

Now assume the statement for $\omega^{\omega^X}$, and let $X$ be a well-order. Suppose that $t_0 > t_1 > \dots$ is a falling sequence in $\omega^X$. Then the sums $\omega^{t_0} > \omega^{t_1} > \dots$ with one term each are a falling sequence in $\omega^{\omega^X}$, and $\mathsf{RCA}_0$ proves that it exists. This is against the assumption. So $\omega^X$ is a well-order, for each well-order $X$. By @thm:pdic-girard-hirst we have $\mathsf{ACA}_0$.
:::

::: solution exr:pdic-product
Let $(q_0, r_0), (q_1, r_1), \dots$ be an infinite sequence. By @lem:pdic-rising-part there are $i_0 < i_1 < \dots$ with $q_{i_0} \le q_{i_1} \le \dots$ In the sequence $r_{i_0}, r_{i_1}, \dots$ there are $k < l$ with $r_{i_k} \le r_{i_l}$. So $(q_{i_k}, r_{i_k}) \le (q_{i_l}, r_{i_l})$.

$\mathbb{N}$ with $\le$ is a well-order, so it is a well-quasi-order. By induction on $n$ the vectors in $\mathbb{N}^{n + 1} = \mathbb{N}^n \times \mathbb{N}$ are one too. This is part 2 of the lemma of Dickson.
:::

::: solution exr:pdic-special-case
A root with three leaves has the ordinal 1, so a root with two such children has the ordinal 2. Let $x$ be the root with this tree and three leaves as its children. It has four children with the ordinals $2, 0, 0, 0$, so its ordinal is $\varphi_2(0)$. The special case does not occur up to here, so $g$ and $h$ agree on these trees. Let $y$ be the root with three leaves, with the ordinal 1.

Let $S$ have the children $x, y$, and let $T$ have the children $x, y$ and a leaf. Then $S$ is embeddable in $T$, and
$$ g(S) = \varphi_2(0) + 1 , \qquad g(T) = \varphi_1(\varphi_2(0)) = \varphi_2(0) . $$
So $g(S) > g(T)$. With the special case $h(T) = \varphi_2(0) + 1$. The trees have 18 and 19 nodes.
:::

::: solution exr:pdic-closed-words
The letters are finitely many, so with $=$ they are a well-quasi-order. By the lemma of Higman the words are one too. Call $m \in W$ *minimal* if no other word of $W$ can be found in it. Two different minimal words cannot be found in each other. If there were infinitely many, they would be a bad sequence. So there are finitely many, $m_1, \dots, m_k$ ($k = 0$ if $W$ is empty).

If some $m_i$ can be found in $w$, then $w \in W$, because $W$ is closed under more letters. Let $w \in W$. Among the words of $W$ that can be found in $w$ take one of least length. It is minimal, since a word found in it is found in $w$ too and is shorter if it is a different one.

A program with the list $m_1, \dots, m_k$ decides $W$: it checks for each $m_i$ if it can be found in $w$. Such a program exists for each $W$, even if we do not know how to find the list.
:::

::: solution exr:pdic-not-well
A proper subset of a finite set has fewer members. So there is no infinite falling sequence. But $\{0\}, \{1\}, \{2\}, \dots$ is a bad sequence.

Let $Q$ be a well-quasi-order. An infinite set of members no two of which are comparable gives a bad sequence. Let $q_0 > q_1 > \dots$, where $q > q'$ means $q' \le q$ and not $q \le q'$. If $i < j$ and $q_i \le q_j$, then $q_i \le q_j \le q_{i + 1}$, against $q_i > q_{i + 1}$. So this sequence is bad too, and there is none.

Now let $Q$ have neither, and let $q_0, q_1, \dots$ be an infinite sequence. Give the pair $i < j$ the colour 1 if $q_i \le q_j$, the colour 2 if $q_i > q_j$, and the colour 3 if they are not comparable. By the theorem of Ramsey there is an infinite set of places on which all pairs have one colour. Colour 2 would give an infinite falling sequence, and colour 3 an infinite set as above. So the colour is 1, and the sequence is not bad.
:::

::: solution exr:pdic-epsilon-reachable

1. $\mathrm{TI}(a, X^1)$ has a finite rank, so the rank of $J(a)$ is $\omega$.
2. Let $A$ be any formula of level 0, and let $A'$ be its jump. $A$ and $A'$ are formulas of $\mathsf{PA}(X)$. By @lem:gent-jump the theory proves $\mathrm{TI}(a, A') \rightarrow \mathrm{TI}(\omega^a, A)$. By @thm:gent-embedding and inversion we get $\vdash^{\omega + m}_{\rho} \neg \mathrm{TI}(a, A'), \mathrm{TI}(\omega^a, A)$ with numbers $m$ and $\rho$ that depend on $A$. The rule for $\exists X^1$ with the set $A'$ gives $\neg J(a), \mathrm{TI}(\omega^a, A)$, with one step more. All these heights are below $\omega \cdot 2$. The rule for $\forall X^1$ over all $A$ gives $\neg J(a), J(\omega^a)$ with the height $\omega \cdot 2$. All cut ranks are finite, so they are below $\omega$.
3. $\mathsf{PA}(X)$ proves $\mathrm{TI}(1, A)$ for each $A$, since 0 is the only code below 1. So $\vdash^{\omega \cdot 2}_{\omega} J(\omega_0)$ as in part 2. A cut on $J(\omega_n)$, with the rank $\omega$, between $J(\omega_n)$ and $\neg J(\omega_n), J(\omega_{n + 1})$ adds 1 to the height.
4. Let $z$ be a code below $\varepsilon_0$. Choose $n$ with $z \prec \omega_n$. By @eq:pdic-inversion with the set $\{ x : X(x) \}$ we get $\mathrm{TI}(\omega_n, X)$ from part 3. $\mathsf{PA}(X)$ proves $\mathrm{TI}(\omega_n, X) \rightarrow ( \mathrm{Prog}(X) \rightarrow X(z) )$. So one cut of finite rank gives $\neg \mathrm{Prog}(X), X(z)$ with a height below $\omega \cdot 3$. The ω-rule over all $z$ and finitely many more rules give $\mathrm{TI}(\varepsilon_0, X)$, with a height $\omega \cdot 3 + c$. A last cut of finite rank with part 1 of @lem:gent-two-forms gives $\mathrm{TI}_{\prec}(X)$. All ranks of cut formulas are at most $\omega$.
:::

::: solution exr:pdic-closed-ordinals
Let $\varphi_{\kappa}(0) = \kappa$ and $\alpha, \beta < \kappa$. Then $\varphi_{\alpha}(\beta) < \varphi_{\alpha}(\kappa) = \varphi_{\alpha}(\varphi_{\kappa}(0)) = \varphi_{\kappa}(0) = \kappa$.

Now let $\kappa > 0$ be closed.

*$\kappa$ is a limit.* Suppose $\kappa = \beta + 1$. Then $\varphi_{\beta}(0) \le \beta$, and $\beta \le \varphi_{\beta}(0)$ holds always. So $\varphi_{\beta}(0) = \beta$, and $\beta > 0$. But then $\varphi_{\beta}(\beta) > \varphi_{\beta}(0) = \beta$, so $\varphi_{\beta}(\beta) \ge \kappa$, against the closure.

*$\kappa$ is a common fixed point.* Let $\alpha < \kappa$. Since $\varphi_{\alpha}$ is continuous, $\varphi_{\alpha}(\kappa) = \sup_{\beta < \kappa} \varphi_{\alpha}(\beta) \le \kappa$, and $\kappa \le \varphi_{\alpha}(\kappa)$ holds always.

So $\kappa$ is a value of $\varphi_{\kappa}$, and $\varphi_{\kappa}(0) \le \kappa$. The other direction $\kappa \le \varphi_{\kappa}(0)$ holds for every ordinal.
:::

::: solution exr:pdic-epsilon-descent
If $s_0$ has no sign $\varepsilon_x$, then all $s_i$ are codes of Chapter 3, and there is no falling sequence of these.

1. By induction on the expression $s$ whose largest index is $x$. The sign $\varepsilon_x$ is below $\varepsilon_x + 1$, and a smaller sign is too. If $s$ is a sum of powers $\omega^t$, then all $t$ lie below one of the towers, by the hypothesis. So the powers and their sum lie below the next tower.
2. Let $Y_0$ be the order of all expressions below $\varepsilon_x + 1$, and $Y_{k + 1}$ the order of those below the tower with $k + 1$ powers. Each member of $Y_{k + 1}$ is a sum of powers $\omega^t$ with $t$ in $Y_k$, if we read $\varepsilon_y$ as $\omega^{\varepsilon_y}$. So $Y_{k + 1}$ is $\omega^{Y_k}$. Our sequence lies in some $Y_n$. After $n$ uses of the earlier exercise we have a falling sequence in $Y_0$. Its first member is at most $\varepsilon_x$. Leave it out. The others are below $\varepsilon_x$, so all indices in them are smaller than $x$.
3. Let $x_0 = x$, and repeat the construction with the new sequence. We get a largest index $x_1 < x_0$, then $x_2 < x_1$, and so on. This is the falling sequence in $X$. It never stops, because some sign must occur in each sequence, as we saw at the beginning. Each use of the earlier exercise needs one jump. The number of uses in one round is finite, but it depends on the sequence. So no fixed number of jumps of $(s_i)$ is enough for this construction. With all finite jumps in one set the whole construction can be done by a program. This is the set in part 1 of @thm:pdic-well-ordering-principles.
:::

::: solution exr:pdic-low-trees
Let $Q_n$ be the set of the trees of height at most $n$. $Q_0$ has one tree, so it is a well-quasi-order. Suppose that $Q_n$ is one. The child subtrees of a tree in $Q_{n + 1}$ are in $Q_n$. Write them in any order as a word over $Q_n$. In an infinite sequence of trees in $Q_{n + 1}$ there are $i < j$ such that the word of $T_i$ embeds in the word of $T_j$, by @lem:pdic-higman. By case 2 of @lem:pdic-embedding-children $T_i$ is embeddable in $T_j$. So $Q_{n + 1}$ is a well-quasi-order. Two steps give the height at most 2. In this case the letters are the stars with $0, 1, 2, \dots$ leaves, which are ordered like the natural numbers.

In an infinite sequence of finite trees the heights may have no bound. Then no $Q_n$ contains the whole sequence.
:::

::: solution exr:pdic-epsilon-numbers

1. By @lem:gent-identity $\neg A(x), A(x)$ has a derivation without cuts of a height below $\omega \cdot 2$. The proof there also works with sets, since $\neg F(D), F(D)$ for all $D$ gives first $\exists X^{\beta} \, \neg F, F(D)$ and then $\exists X^{\beta} \, \neg F, \forall X^{\beta} F$. Suppose that the claim holds for all $y \prec x$. If $\eta$ is the ordinal of $y$, then $\neg \mathrm{Prog}(A), \; y \prec x \rightarrow A(y)$ has a height of at most $\omega \cdot 2 + 5 \cdot (\eta + 1) + 1$. For all other $y$ the literal $\neg \, y \prec x$ is true. The ω-rule gives $\neg \mathrm{Prog}(A), \forall y \prec x \, A(y)$ with the height $\omega \cdot 2 + 5 \cdot \xi + 2$ at most. With $\neg A(x), A(x)$ and the rule for $\wedge$, and then the rule for $\exists x$, we get $\neg \mathrm{Prog}(A), A(x)$. This adds 2, and 1 more if "$x$ is a code" is written into the formula. The sum is at most $\omega \cdot 2 + 5 \cdot \xi + 5$.
2. As in @exr:pdic-epsilon-reachable we get $\vdash^{\omega \cdot 2}_{\omega}$ for $\neg J(a), J(\omega^a)$, for $\neg J(a), J(a + 1)$ and for $J(1)$. Let $x$ be a code and $z$ a code below $\varepsilon_x$. By the hint $z$ is below a tower of $n$ powers of $\omega$ over a code $b$, where $b = 1$ or $b = \varepsilon_y + 1$ with $y \prec x$. Finitely many cuts of the rank $\omega$ give $J$ of this tower, with $\neg J(\varepsilon_y)$ as a side formula in the second case. From it we get $\neg \mathrm{Prog}(D), D(z)$ for each set $D$ of level 0, by inversion and a cut of finite rank. Two rules make $\neg \forall y \prec x \; J(\varepsilon_y)$ from $\neg J(\varepsilon_y)$. All these heights are below $\omega \cdot 3$. Now use the ω-rule over $z$, the rule for $\forall X^1$ over $D$, and the ω-rule over $x$, with finitely many propositional rules. The result is $\mathrm{Prog}(A)$ with the height $\omega \cdot 3 + c$.
3. The formula $\mathrm{Prog}(A)$ has a rank below $\omega \cdot 2$. The cut has the height $\max(\omega \cdot 3 + c, \; \omega \cdot 2 + 5 \cdot (\alpha + 1)) + 1$. Write $\alpha = \omega \cdot \beta + k$ with a number $k$. From $\alpha \ge \omega^2$ we get $\beta \ge \omega$. So $5 \cdot \alpha = \omega \cdot \beta + 5k$ and $\omega \cdot 2 + \omega \cdot \beta = \omega \cdot (2 + \beta) = \omega \cdot \beta$. Hence $\omega \cdot 2 + 5 \cdot (\alpha + 1) = \omega \cdot \beta + 5k + 5 < \alpha + \omega$. Also $\omega \cdot 3 + c < \omega^2 \le \alpha$. For a small $\alpha$, for example $\alpha = \omega$, the ordinal $\omega \cdot 3$ is not below $\alpha + \omega$.
4. $\mathsf{PA}(X)$ proves $\mathrm{TI}(a, D) \rightarrow \mathrm{TI}(a + \omega, D)$, since the codes from $a$ on are $a, a + 1, a + 2, \dots$, and usual induction goes through them. So we get $\neg J(\varepsilon_{\alpha}), J(\varepsilon_{\alpha} + \omega)$, and by a cut $J(\varepsilon_{\alpha} + \omega)$. As in part 2 of @lem:gent-two-forms this gives $\mathrm{TI}_{\sqsubset}(X)$ for the order $\sqsubset$ of the codes below $\varepsilon_{\alpha} + \omega$. Height and cut ranks are still below $\alpha + \omega$, so they are reachable. By property 2 of @def:pdic-reachable the type $\varepsilon_{\alpha} + \omega$ is reachable. Now let $\alpha_0 = \omega^2$ and $\alpha_{n + 1} = \varepsilon_{\alpha_n}$. The ordinal $\alpha_0 + \omega$ is below $\varepsilon_0$, so it is reachable, and then all $\alpha_n + \omega$ are. The limit of the $\alpha_n$ is a fixed point of $\varphi_1$, and all $\alpha_n$ are below $\varphi_2(0)$. So the limit is $\varphi_2(0)$, and each smaller ordinal is reachable.
:::

::: solution exr:pdic-longest-bad
$T_1$ cannot be the tree with one node if there is a second tree, since this tree is embeddable in all others.

*$k = 1$.* $T_1$ has at most two nodes. If it is the path with two nodes, it is embeddable in each tree with an edge. So $T_2$ is the tree with one node, and the longest length is 2.

*$k = 2$.* $T_1$ has at most three nodes. With the path of two nodes we get the length 2 as before. If $T_1$ is the path with three nodes, all later trees have the height 0 or 1. They are stars, and the number of leaves must fall. $T_2$ has at most four nodes, so at most three leaves. The sequence is the path with three nodes and then the stars with $3, 2, 1, 0$ leaves, with the length 5. If $T_1$ is the star with two leaves, then no later tree has a node with two children. They are paths with $4, 3, 2, 1$ nodes, and the length is 5 again. So 5 is the longest length. The program gives 2 and 5 too.

For each $k$ there are finitely many choices for each $T_i$. If the bad sequences had no longest one, there would be bad sequences of every length, and the lemma of Kőnig would give an infinite one, against the theorem of Kruskal. So the search ends. But for $k = 3$ the function does not find the end. With a small limit it stops at the limit. With a larger one it stops because it needs trees with 11 nodes, and `All` lists only trees with at most 10.
:::

::: solution exr:pdic-lean-falling
The definition gives $m < n$ with $f(m) \le f(n)$, and a falling sequence has $f(n) < f(m)$.

```lean
import Mathlib

example {α : Type*} [Preorder α]
    (h : WellQuasiOrdered (fun x y : α => x ≤ y))
    (f : ℕ → α) : ¬ StrictAnti f := by
  intro hf
  obtain ⟨m, n, hmn, hle⟩ := h f
  exact absurd hle (not_le_of_gt (hf hmn))
```
:::
