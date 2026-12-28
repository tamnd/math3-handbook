---
title: Independence
---

Vectors can be linearly independent of a subspace, and elements of a field can be algebraically independent of a subfield. Heirs give one definition of independence that works in each stable theory.

In this section $T$ is a stable theory, and we work in the big model $\mathbb{U}$.

::: definition def:stbl-independence (Independence over a model)
Let $\mathfrak{M}$ be a model, $a$ a tuple and $B$ a small set. The tuple $a$ is *independent of $B$ over $M$*, written
$$ a \mathrel{\perp\!\!\!\perp}_M B , $$
if $\operatorname{tp}(a / M \cup B)$ is the heir of $\operatorname{tp}(a / M)$. This relation is called **independence over a model**. For a tuple $b$ we write $a \mathrel{\perp\!\!\!\perp}_M b$ if $B$ is the set of the entries of $b$.
:::

By @cor:stbl-forking-types we may replace "is the heir of" by "is a coheir of", "does not divide over $M$" or "does not fork over $M$" and the result is the same. By @thm:stbl-unique-heir there is also a test with definitions. Let $p = \operatorname{tp}(a / M)$. Then $a \mathrel{\perp\!\!\!\perp}_M B$ if and only if for each formula $\varphi(x, y)$ and each tuple $b$ in $M \cup B$
$$ \models \varphi(a, b) \iff \models d_p \varphi(b) . $$

::: theorem thm:stbl-independence (Rules of independence)
Let $\mathfrak{M}$ be a model, $a$ and $b$ tuples, and $B$ a small set.

1. *Symmetry.* $a \mathrel{\perp\!\!\!\perp}_M b$ if and only if $b \mathrel{\perp\!\!\!\perp}_M a$.
2. *Finite character.* $a \mathrel{\perp\!\!\!\perp}_M B$ if and only if $a \mathrel{\perp\!\!\!\perp}_M c$ for each finite tuple $c$ in $B$.
3. *Existence and uniqueness.* For each $p \in S_n(M)$ there is a realization $a'$ of $p$ with $a' \mathrel{\perp\!\!\!\perp}_M B$. Any two of them have the same type over $M \cup B$.
4. *Transitivity.* Let $\mathfrak{M} \preccurlyeq \mathfrak{N}$ be models. Then $a \mathrel{\perp\!\!\!\perp}_M N \cup B$ if and only if $a \mathrel{\perp\!\!\!\perp}_M N$ and $a \mathrel{\perp\!\!\!\perp}_N B$.
5. *Local character.* For each model $\mathfrak{N}$ there is a model $\mathfrak{M} \preccurlyeq \mathfrak{N}$ with $\lvert M \rvert \leq \lvert \mathcal{L} \rvert$ and $a \mathrel{\perp\!\!\!\perp}_M N$.
:::

::: proof
1. Let $a \mathrel{\perp\!\!\!\perp}_M b$. Then $\operatorname{tp}(a / Mb)$ is an heir, so $\operatorname{tp}(b / Ma)$ is a coheir by @lem:stbl-duality. By @thm:stbl-unique-heir it is the heir. So $b \mathrel{\perp\!\!\!\perp}_M a$. The other direction is the same.

2. A formula over $M \cup B$ uses only finitely many elements of $B$. So the test with definitions holds for $B$ if and only if it holds for each finite tuple in $B$.

3. This is @thm:stbl-unique-heir, together with the fact that $\mathbb{U}$ realizes each type over a small set.

4. Let $p = \operatorname{tp}(a / M)$ and $q = \operatorname{tp}(a / N)$. Suppose that $a \mathrel{\perp\!\!\!\perp}_M N$. For $c$ in $N$ we have $\varphi(x, c) \in q$ if and only if $\models d_p \varphi(c)$. So $d_p \varphi$ is also a definition of $q$, and $d_p \varphi$ and $d_q \varphi$ are equivalent. So the tests for $a \mathrel{\perp\!\!\!\perp}_M N \cup B$ and for $a \mathrel{\perp\!\!\!\perp}_N B$ are the same. This proves one direction. For the other, $a \mathrel{\perp\!\!\!\perp}_M N \cup B$ gives $a \mathrel{\perp\!\!\!\perp}_M N$ by part 2, and then the same argument gives $a \mathrel{\perp\!\!\!\perp}_N B$.

5. If $\lvert N \rvert \leq \lvert \mathcal{L} \rvert$, take $\mathfrak{M} = \mathfrak{N}$. Otherwise let $q = \operatorname{tp}(a / N)$. There are at most $\lvert \mathcal{L} \rvert$ formulas $d_q \varphi$, and each has finitely many parameters in $N$. By @thm:mstr-downward there is $\mathfrak{M} \preccurlyeq \mathfrak{N}$ that contains all of them, with $\lvert M \rvert \leq \lvert \mathcal{L} \rvert$. So the formulas $d_q \varphi$ are over $M$, and they define $p = \operatorname{tp}(a / M)$ as well. So $q$ is the heir of $p$.
:::

The picture behind rule 4 has the shape of two rectangles side by side, as in @fig:stbl-independence. If both small rectangles are independent, then so is the large one, and conversely.

::: figure fig:stbl-independence {fig=f8-stbl-independence width=0.95}
On the left the rule of transitivity. The lower row grows from $M$ to $N$ to $N \cup B$, and the upper row has $a$ added. On the right algebraically closed $k$ and tuples $a$, $b$ with two and three independent entries. The number at an edge is a transcendence degree. Independence means that opposite edges have the same number. The drawing shows inclusions, not sizes.
:::

## Independence and rank

::: proposition prop:stbl-fields (Independence in algebraically closed fields)
Let $\mathbb{U}$ be a big model of $\operatorname{ACF}_p$, where $p$ is $0$ or a prime. Let $k$ be a small algebraically closed subfield, and let $a$ and $b$ be tuples. Then $a \mathrel{\perp\!\!\!\perp}_k b$ if and only if
$$ \operatorname{trdeg}_k k(a, b) = \operatorname{trdeg}_k k(a) + \operatorname{trdeg}_k k(b) . $$
:::

The field $k$ is a model by @cor:acfm-complete. The condition says that a transcendence basis of $k(a)$ over $k$ stays algebraically independent over $k(b)$. The proof uses the rank, and the main step holds in all totally transcendental theories.

::: proposition prop:stbl-rank (Independence keeps the rank)
Let $T$ be totally transcendental, $\mathfrak{M}$ a model and $M \subseteq B$. Let $q \in S_n(B)$ extend $p \in S_n(M)$. Then $q$ is the heir of $p$ if and only if $\operatorname{MR}(q) = \operatorname{MR}(p)$.
:::

::: proof
The theory $T$ is stable by part 1 of @thm:morr-totally-transcendental and @thm:stbl-stable-theories. Let $\alpha = \operatorname{MR}(p)$, an ordinal, and let $\varphi \in p$ have rank $\alpha$ and degree $\operatorname{MD}(p)$.

*Some extension of $p$ over $B$ has rank $\alpha$.* By part 2 of @prop:morr-type-formula the formula $\varphi$ lies in some $q_0 \in S_n(B)$ of rank $\alpha$. For each $\psi \in p$ the formula $\varphi \wedge \neg \psi$ has rank less than $\alpha$, by part 1 of the same proposition. So it is not in $q_0$, and $\psi \in q_0$. So $q_0$ extends $p$.

*Each extension $q$ of $p$ with rank $\alpha$ is a coheir.* Suppose that some formula $\psi(x, b)$ in $q$ has no solution in $M$. We may take the conjunction with $\varphi$, so $\psi(x, b)$ implies $\varphi(x)$, and its rank is $\alpha$. By @thm:stbl-forking-models it divides over $M$. So there are an indiscernible sequence $(b_i)$ over $M$ with $b_0 = b$ and a number $k$ such that no $k$ of the formulas $\psi(x, b_i)$ have a common solution. An automorphism over $M$ moves $b$ to $b_i$, so each $\psi(x, b_i)$ has rank $\alpha$ and implies $\varphi(x)$. By part 4 of @prop:morr-rank-rules the rank of $\varphi$ is at least $\alpha + 1$, a contradiction.

By @thm:stbl-unique-heir the heir of $p$ is the only coheir. So $q_0$ is the heir, and it is the only extension of rank $\alpha$.
:::

::: proof {of=prop:stbl-fields}
The theory $\operatorname{ACF}_p$ is totally transcendental (@ex:morr-stable-examples). By @prop:stbl-rank, $a \mathrel{\perp\!\!\!\perp}_k b$ if and only if $\operatorname{MR}(a / k \cup b) = \operatorname{MR}(a / k)$. By @cor:morr-transcendence-degree the right side is $\operatorname{trdeg}_k k(a)$. The left side is $\operatorname{trdeg}_{k(b)} k(a, b)$, since each element of the field $k(b)$ is definable over $k \cup b$.

A transcendence basis of $k(b)$ over $k$ and one of $k(a, b)$ over $k(b)$ form together a transcendence basis of $k(a, b)$ over $k$ (@def:aclo-basis). So
$$ \operatorname{trdeg}_{k(b)} k(a, b) = \operatorname{trdeg}_k k(a, b) - \operatorname{trdeg}_k k(b) . $$
This gives the statement.
:::

::: corollary cor:stbl-degree-one (Types over models have degree 1)
In a totally transcendental theory each type over a model has Morley degree $1$.
:::

::: proof
Let $\varphi \in p$ have rank $\alpha = \operatorname{MR}(p)$ and degree $d = \operatorname{MD}(p)$. By @thm:morr-degree there are a small set $B \supseteq M$ and formulas $\varphi_1, \dots, \varphi_d$ over $B$ of rank $\alpha$, without common solutions in pairs, that imply $\varphi$. Each $\varphi_i$ lies in a type over $B$ of rank $\alpha$. As in the proof of @prop:stbl-rank this type extends $p$, so it is the heir of $p$. There is one heir, so $d = 1$.
:::

::: example ex:stbl-pairwise (Independent in pairs, but not together)
Let $k$ be algebraically closed, let $b$ and $c$ be algebraically independent over $k$, and let $a = b + c$. Then $k(a, b) = k(b, c)$ has transcendence degree $2 = 1 + 1$. So $a \mathrel{\perp\!\!\!\perp}_k b$, and in the same way $a \mathrel{\perp\!\!\!\perp}_k c$. But $a$ lies in $k(b, c)$, so $a$ is not independent of $(b, c)$ over $k$.

Rule 4 says what is missing. Let $K$ be the algebraic closure of $k(b)$. Then $a \mathrel{\perp\!\!\!\perp}_k K$, but $a \mathrel{\perp\!\!\!\perp}_K c$ fails, since $a = b + c$ is algebraic over $K(c)$ and transcendental over $K$.
:::

## Over other sets

The base in @def:stbl-independence is a model. For a small set $A$ we say that $a$ is independent of $b$ over $A$ if $\operatorname{tp}(a / A \cup b)$ does not fork over $A$. Over a model this is the same relation, by @cor:stbl-forking-types. The rules survive, with one change. An heir over a model is unique, but a type over $A$ can have several extensions that do not fork. In @pit:stbl-heir-model there are two, one for each class. The two classes are imaginary elements (@def:mstr-eq) that are algebraic over $\emptyset$. If we name them, then the type splits before we extend it. Let $\operatorname{acl}^{\mathrm{eq}}(A)$ be the set of all elements of $\mathbb{U}^{\mathrm{eq}}$ that are algebraic over $A$.

::: theorem thm:stbl-general-base (Independence over a set)
Let $T$ be stable, and let $A \subseteq B \subseteq C$ be small subsets of $\mathbb{U}^{\mathrm{eq}}$.

1. Independence over $A$ is symmetric.
2. $\operatorname{tp}(a / C)$ does not fork over $A$ if and only if $\operatorname{tp}(a / C)$ does not fork over $B$ and $\operatorname{tp}(a / B)$ does not fork over $A$.
3. Each type over $A$ has an extension to $B$ that does not fork over $A$.
4. For each type $p$ over $B$ there is $A_0 \subseteq B$ with $\lvert A_0 \rvert \leq \lvert \mathcal{L} \rvert$ such that $p$ does not fork over $A_0$.
5. If $A = \operatorname{acl}^{\mathrm{eq}}(A)$, then the extension in part 3 is unique.
:::

We do not prove this theorem; see [@chernikov2015, Section 3].

::: check chk:stbl-independence

1. Let $\mathfrak{M}$ be a model and $a \mathrel{\perp\!\!\!\perp}_M a$. Show that $a$ lies in $M$.
2. Let $k$ be algebraically closed, $b$ transcendental over $k$, and $a = (b^2, c)$ with $c$ transcendental over $k(b)$. Is $a$ independent of $b$ over $k$? Is $c$?
3. Where does the proof of transitivity use that $\mathfrak{N}$ is a model?
:::
