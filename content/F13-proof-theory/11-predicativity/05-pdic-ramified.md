---
title: Sets in levels
---

Let $M$ be the set of all numbers $x$ that belong to *each* set with these two properties: it contains 0, and with $y$ it contains $y + 3$. You see at once that $M$ is the set of the multiples of 3. But read the definition again. It speaks about each set of numbers, and $M$ is one of them. To find out if 5 is in $M$, do we first have to know $M$?

## A rule for definitions

If all sets of numbers are there before we begin, nothing is wrong. The definition only picks out one of them, as "the tallest person in this room" picks out somebody who is in the room already. But if a set comes into being by its definition, then the definition of $M$ is a circle.

A definition is *predicative* if it speaks only about things that are there before the thing that it defines. **Predicativity** is the demand that all definitions in mathematics are of this kind. We do not argue for or against it. We ask how far one gets with it, and we need a language in which each definition says what was there before.

The idea is to put the sets in levels. Level 0 has the sets that we can define with quantifiers over numbers only. Level 1 has the sets that we can define if we may also say "for all sets of level 0", level 2 may speak about the levels 0 and 1, and so on. The levels go on after all finite ones: level $\omega$ may speak about all sets of finite level.

::: definition def:pdic-ramified (Ramified formulas and their ranks) {lean="none: planned in math3-lean for a calculus as an inductive type"}

1. *Formulas.* We take the closed formulas of the infinite calculus (@def:gent-omega-rule), with the free set variable $X$. We add bound set variables $X^{\beta}, Y^{\beta}, \dots$ for each ordinal $\beta \ge 1$, with literals $X^{\beta}(t)$ and $\neg X^{\beta}(t)$ and with the quantifiers $\forall X^{\beta}$ and $\exists X^{\beta}$. The *level* of a formula is the largest index $\beta$ of its set quantifiers, and 0 if it has none.
2. *Sets.* A *set of level $\beta$* is an expression $\{ x : A(x) \}$ with a formula $A(x)$ of level $\beta$ that has no free variable except $x$ and perhaps the set variable $X$. We call it $A$ for short. $F(A)$ is the formula $F(X^{\delta})$ with $A(t)$ in the place of $X^{\delta}(t)$ and the negation normal form of $\neg A(t)$ in the place of $\neg X^{\delta}(t)$. If a variable of the term $t$ is bound in $A$, rename the bound one first.
3. *Rules.* As in @sec:gent-omega-rule, all formulas in sequents are taken in value form, $F(A)$ too. The rules are those of the infinite calculus and two more. From $\Gamma, F(A)$ for *all* sets $A$ of a level *below* $\beta$ infer $\Gamma, \forall X^{\beta} F(X^{\beta})$. From $\Gamma, F(A)$ for *one* such $A$ infer $\Gamma, \exists X^{\beta} F(X^{\beta})$.
4. *Rank.* A literal has the rank 0. For $\wedge$ and $\vee$ take the maximum of the two ranks plus 1, for a quantifier over numbers the rank plus 1, and
$$ \operatorname{rk}(\forall X^{\beta} F) = \operatorname{rk}(\exists X^{\beta} F) = \max \bigl( \omega \cdot \beta , \ \operatorname{rk}(F) + 1 \bigr) . $$ {#eq:pdic-rank}

The system is called **ramified analysis**.
:::

Read $\forall X^{\beta}$ as "for all sets of a level below $\beta$". The index starts at 1, since there is no level below 0. The free variable $X$ stands for a set that somebody gives us, so $\{ x : X(x) \}$ has level 0. @fig:pdic-levels shows the levels as shelves.

::: figure fig:pdic-levels {fig=f13-pdic-levels width=0.9}
A definition on a shelf may ask about all sets on the shelves below it, and not about its own shelf. The set $M$ of the example stands on shelf 1, because its definition asks about all sets on shelf 0. The braces show which shelves the three quantifiers speak about.
:::

::: example ex:pdic-ranks (The multiples of 3, with levels)
Let $F(X^1, x)$ be the formula
$$ \neg X^1(0) \; \vee \; \exists y \, \bigl( X^1(y) \wedge \neg X^1(y + 3) \bigr) \; \vee \; X^1(x) . $$
It says: if $X^1$ contains 0 and with $y$ also $y + 3$, then it contains $x$. The parts have the ranks 1 for the bracket, 2 with $\exists y$, and 3 and 4 with the two signs $\vee$. So the formula $B(x) = \forall X^1 F(X^1, x)$ has the rank $\max(\omega, 5) = \omega$. The set $B$ has level 1.

Is there a set with the same members as $B$? The formula
$$ \exists Y^2 \, \forall x \, \bigl( Y^2(x) \leftrightarrow B(x) \bigr) $$
says so, and it has the rank $\max(\omega \cdot 2, \omega + 4) = \omega \cdot 2$. (Write $\leftrightarrow$ with $\wedge$ and $\vee$, which adds 2 to the rank.) We derive it from the instance with $B$ in the place of $Y^2$, which is $\forall x \, ( B(x) \leftrightarrow B(x) )$ and has the rank $\omega + 3$. With $Y^1$ in place of $Y^2$ this instance would not be allowed. A definition gives a set, but one that only the higher levels can speak about.
:::

## The instances are simpler

The formula $B(x)$ is short, and its instances $F(A, x)$ can be long, since $A$ can be any formula of level 0. So the length does not go down when we pass to an instance. The rank does, and this is why it was defined as it was.

::: lemma lem:pdic-instance-rank (Instances have a smaller rank) {lean="none: planned in math3-lean for a calculus as an inductive type"}
Let $\beta \ge 1$, and let $A$ be a set of a level below $\beta$. Then $\operatorname{rk}(F(A)) < \operatorname{rk}(\forall X^{\beta} F(X^{\beta}))$.
:::

::: proof

1. *A formula of level $\gamma$ has a rank below $\omega \cdot (\gamma + 1)$.* This is true for literals. The ordinal $\omega \cdot (\gamma + 1)$ is a limit, so it is larger than $r + 1$ if it is larger than $r$. This settles all steps that add 1. A set quantifier with the index $\delta \le \gamma$ takes the maximum with $\omega \cdot \delta$, which is smaller too.

    So if $A$ has the level $\gamma < \beta$, then $\operatorname{rk}(A) < \omega \cdot (\gamma + 1) \le \omega \cdot \beta$.
2. *For each part $G$ of $F$ we show:* if $\operatorname{rk}(G) < \omega \cdot \beta$, then $\operatorname{rk}(G(A)) < \omega \cdot \beta$, and if $\operatorname{rk}(G) \ge \omega \cdot \beta$, then $\operatorname{rk}(G(A)) \le \operatorname{rk}(G)$. We use induction on $G$. A literal with $X^{\beta}$ becomes $A(t)$ or its negation, with a rank below $\omega \cdot \beta$. Other literals do not change. Now let $G$ be made of one or two parts. If $\operatorname{rk}(G) < \omega \cdot \beta$, then the ranks of the parts are below $\omega \cdot \beta$, and they stay so. Since $\omega \cdot \beta$ is a limit, here $\beta \ge 1$ is used, the rank of $G(A)$ is below it too. If $\operatorname{rk}(G) \ge \omega \cdot \beta$, then each part $H$ has either $\operatorname{rk}(H(A)) \le \operatorname{rk}(H)$ or $\operatorname{rk}(H(A)) + 1 < \omega \cdot \beta \le \operatorname{rk}(G)$. In both cases $\operatorname{rk}(H(A)) + 1 \le \operatorname{rk}(G)$. If $G$ begins with a set quantifier of index $\delta$, also $\omega \cdot \delta \le \operatorname{rk}(G)$. So $\operatorname{rk}(G(A)) \le \operatorname{rk}(G)$.
3. For $G = F$ we get $\operatorname{rk}(F(A)) < \omega \cdot \beta$ or $\operatorname{rk}(F(A)) \le \operatorname{rk}(F)$. In both cases the rank is below $\max(\omega \cdot \beta, \operatorname{rk}(F) + 1)$.
:::

The lemma says exactly that the definitions are not circular. If we want to know whether $\forall X^{\beta} F$ is true, we ask about the instances $F(A)$. They have a smaller rank, and so on, and there is no infinite falling sequence of ranks.

*Without levels this fails.* Suppose that one quantifier $\forall X$ ranges over all sets, also over $A = \{ x : \forall X \, F(X) \}$. Then the instance $F(A)$ contains the whole formula $\forall X \, F(X)$ as a part. No rank in which parts have a smaller rank can go down here. A calculus for such quantifiers needs another idea, and Chapter 12 has one for a first case.

## The price

Analysis with levels is not pleasant. A real number is a set $S$ of rational numbers that has no largest member and contains with $q$ all smaller ones, and rational numbers have codes. Let $R(X^{\beta})$ be a condition on such sets, and let all sets with this condition have a common bound. Their least upper bound is

$$ \{ q : \exists X^{\beta} \, ( R(X^{\beta}) \wedge X^{\beta}(q) ) \} . $$ {#eq:pdic-upper-bound}

This set has the level $\beta$ at least, while the sets that we started with have levels below $\beta$. So "each bounded set of real numbers has a least upper bound" is true only in the form: the bound exists on a higher level. A theorem about "all real numbers" becomes one theorem for each level.

H. Weyl saw this, and in his book of 1918 he kept to level 0 [@weyl1918a]. For a *sequence* $S_0, S_1, S_2, \dots$ of real numbers, given by one formula, the least upper bound is $\{ q : \exists n \; q \in S_n \}$. This needs a quantifier over numbers only, and the level stays. Much of analysis can be written with sequences. In the language of Chapter 10, the sets of level 0 without $X$ are the arithmetical sets, and these form a model of $\mathsf{ACA}_0$ (@exr:soar-arithmetical-sets).

::: check chk:pdic-ramified

1. Find the level and the rank of $\forall X^3 \, ( X^3(0) \vee \exists Y^1 \, \neg Y^1(1) )$.
2. Which sets may stand in the place of $X^{\omega}$ in $\exists X^{\omega} \, X^{\omega}(0)$? What is the rank of this formula?
3. Why does the instance of @ex:pdic-ranks with $B$ in the place of $Y^2$ not contradict the text on circles?
:::
