---
title: The classes of sets of reals
---

We sort sets of reals by what we need to define them. This section uses ZF with countable choice (@sec:cho-weak-forms).

## The spaces

We use the space $\mathcal{N} = \omega^\omega$ of all sequences of natural numbers (@def:cplt-baire-sequence-space) and its closed subset $\mathcal{C} = 2^\omega$ of the sequences of bits, the *Cantor space*. An element of $\mathcal{N}$ is called a *real* in this chapter. The set of the finite sequences of natural numbers is $\omega^{<\omega}$. The length of $s \in \omega^{<\omega}$ is $\operatorname{len}(s)$, the sequence $s$ followed by $t$ is $s^\frown t$, and $x \restriction n$ is the sequence of the first $n$ terms of $x$. For $s \in \omega^{<\omega}$ let

$$ [s] = \{x \in \mathcal{N} : s \subseteq x\} , $$

the set of all $x$ that begin with $s$. These sets are the basic open sets. The complement of $[s]$ is a union of other basic open sets, so each $[s]$ is also closed.

By @thm:cplt-nn-irrationals the space $\mathcal{N}$ is homeomorphic to the irrational numbers in $(0, 1)$. So up to a countable set we speak about the line. We also use the products $\mathcal{N}^k$. They are homeomorphic to $\mathcal{N}$: we write two sequences $x$ and $y$ as one sequence $x_0, y_0, x_1, y_1, \dots$. A natural number $m$ counts as the sequence $(m, 0, 0, \dots)$. In the following $X$ is one of these spaces.

## Borel sets

We start with the open sets and permit countable unions and complements. This gives levels.

::: definition def:dsdt-borel (Borel hierarchy)
For $1 \le \alpha < \omega_1$ the classes $\boldsymbol{\Sigma}^0_\alpha$, $\boldsymbol{\Pi}^0_\alpha$ and $\boldsymbol{\Delta}^0_\alpha$ of subsets of $X$ are defined by recursion:

- a set is $\boldsymbol{\Sigma}^0_1$ if it is open;
- a set is $\boldsymbol{\Pi}^0_\alpha$ if its complement is $\boldsymbol{\Sigma}^0_\alpha$;
- for $\alpha > 1$ a set is $\boldsymbol{\Sigma}^0_\alpha$ if it is a union $\bigcup_{i \in \omega} A_i$, where each $A_i$ is $\boldsymbol{\Pi}^0_{\beta_i}$ for some $\beta_i < \alpha$;
- a set is $\boldsymbol{\Delta}^0_\alpha$ if it is both $\boldsymbol{\Sigma}^0_\alpha$ and $\boldsymbol{\Pi}^0_\alpha$.

This is the **Borel hierarchy**, and its members are the *Borel sets* of $X$.
:::

So $\boldsymbol{\Pi}^0_1$ sets are closed. The $\boldsymbol{\Sigma}^0_2$ sets are the countable unions of closed sets, and the $\boldsymbol{\Pi}^0_2$ sets are the countable intersections of open sets. If $\beta < \alpha$, then each $\boldsymbol{\Sigma}^0_\beta$ or $\boldsymbol{\Pi}^0_\beta$ set is $\boldsymbol{\Delta}^0_\alpha$. For $\beta = 1$ this is true since each open set is a countable union of the closed sets $[s]$.

The Borel sets are closed under countable unions and complements, so no new sets come at the step $\omega_1$. For let $A_i$ have the level $\alpha_i$. By countable choice $\omega_1$ is regular, so $\alpha = \sup_i (\alpha_i + 1)$ is countable, and $\bigcup_i A_i$ has the level $\alpha$ at most. Continuous preimages keep the level: if $f : X \to Y$ is continuous and $B \subseteq Y$ is $\boldsymbol{\Sigma}^0_\alpha$, then $f^{-1}(B)$ is $\boldsymbol{\Sigma}^0_\alpha$, by induction. @fig:dsdt-hierarchy shows the levels.

::: example ex:dsdt-infinitely-many (Infinitely many ones)
Let $P \subseteq \mathcal{C}$ be the set of the sequences with infinitely many ones. So for each $n$ there is an $m > n$ with $x_m = 1$, and
$$ P = \bigcap_{n \in \omega} \ \bigcup_{m > n} \{x \in \mathcal{C} : x_m = 1\} . $$ {#eq:dsdt-infinitely-many}
The sets in the middle are open, so $P$ is $\boldsymbol{\Pi}^0_2$. It is not $\boldsymbol{\Sigma}^0_2$. Suppose that $P = \bigcup_i F_i$ with closed $F_i$. The complement of $P$ is countable, so it is a union of countably many closed sets with one point. Together these closed sets cover $\mathcal{C}$. Each of them has empty interior, since both $P$ and its complement meet each $[s]$. This contradicts the Baire category theorem (@thm:baire-category).
:::

::: figure fig:dsdt-hierarchy {fig=f9-dsdt-hierarchy width=0.98}
The classes. Each class is contained in all classes to its right. The Borel sets have $\omega_1$ levels. After them come the projective classes.
:::

A set $U \subseteq \mathcal{N} \times X$ has the *sections* $U_a = \{x \in X : (a, x) \in U\}$. It is *universal* for a class $\Gamma$ of sets if $U$ is in $\Gamma$ and its sections are exactly the subsets of $X$ that are in $\Gamma$. Such a set shows that the levels are different.

For $a \in \mathcal{N}$ let $(a)_i$ be the real $m \mapsto a(\langle i, m \rangle)$, where $\langle i, m \rangle$ is a computable numbering of the pairs. So one real $a$ codes a sequence of reals $(a)_0, (a)_1, \dots$.

::: proposition prop:dsdt-borel-strict (The levels are different)
For $1 \le \alpha < \omega_1$ there is a universal set for $\boldsymbol{\Sigma}^0_\alpha$, and some $\boldsymbol{\Sigma}^0_\alpha$ set of reals is not $\boldsymbol{\Pi}^0_\alpha$.
:::

::: proof
*Universal sets.* Let $X = \mathcal{N}$, and let $s_0, s_1, \dots$ be a list of $\omega^{<\omega}$. For $\alpha = 1$ let $(a, x) \in U^1$ if there is an $i$ with $a(i) = 1$ and $s_i \subseteq x$. Let $\alpha > 1$, and let $\beta_0, \beta_1, \dots$ be a list of the ordinals $\beta$ with $1 \le \beta < \alpha$ in which each $\beta$ occurs infinitely often. Let $(a, x) \in U^\alpha$ if there is an $i$ with $((a)_i, x) \notin U^{\beta_i}$. The map $(a, x) \mapsto ((a)_i, x)$ is continuous, so $U^\alpha$ is $\boldsymbol{\Sigma}^0_\alpha$. Each union of sets $A_j$ of the levels $\boldsymbol{\Pi}^0_{\gamma_j}$ is a section: for different $j$ take different $i$ with $\beta_i = \gamma_j$, and as $(a)_i$ a code of the complement of $A_j$. For the other $i$ let $(a)_i$ be a code of the whole space.

*The diagonal.* Let $D = \{x : (x, x) \in U^\alpha\}$. It is $\boldsymbol{\Sigma}^0_\alpha$, as a continuous preimage. If the complement of $D$ were $\boldsymbol{\Sigma}^0_\alpha$, it would be a section $U^\alpha_a$. Then $a \in D \iff (a, a) \in U^\alpha \iff a \notin D$, a contradiction.
:::

## Projections

Lebesgue wrote in 1905 that the projection of a Borel set in the plane to a line is a Borel set [@lebesgue1905]. This is false. The projections form a new class (@fig:dsdt-analytic).

::: definition def:dsdt-projective (Analytic and projective sets)
A set $A \subseteq X$ is an **analytic set**, or $\boldsymbol{\Sigma}^1_1$, if there is a closed set $F \subseteq X \times \mathcal{N}$ with
$$ x \in A \quad \Longleftrightarrow \quad \text{there is a } y \in \mathcal{N} \text{ with } (x, y) \in F . $$ {#eq:dsdt-projection}
For $n \ge 1$ a set is $\boldsymbol{\Pi}^1_n$ if its complement is $\boldsymbol{\Sigma}^1_n$. A set $A \subseteq X$ is $\boldsymbol{\Sigma}^1_{n + 1}$ if it is the projection of a $\boldsymbol{\Pi}^1_n$ set $B \subseteq X \times \mathcal{N}$, so $x \in A$ exactly if $(x, y) \in B$ for some $y$. A set is $\boldsymbol{\Delta}^1_n$ if it is both $\boldsymbol{\Sigma}^1_n$ and $\boldsymbol{\Pi}^1_n$. A set that is $\boldsymbol{\Sigma}^1_n$ for some $n$ is a **projective set**. The $\boldsymbol{\Pi}^1_1$ sets are called *coanalytic*. (These words have no link with the analytic functions.)
:::

::: figure fig:dsdt-analytic {fig=f9-dsdt-analytic width=0.8}
An analytic set $A$ is the shadow of a closed set $F$. A point $x$ is in $A$ if the line above it meets $F$. The point $y$ on this line is a witness. A point $x'$ is not in $A$ if its whole line misses $F$.
:::

A picture on paper can mislead here: the shadow of a closed and *bounded* set in the plane is closed. But $\mathcal{N}$ is not compact.

In many books an analytic set is a continuous image of a Polish space. This is the same. If $A$ is not empty and $A = f(\mathcal{N})$ for a continuous $f$, then the graph of $f$ is closed, and $A$ is its projection. A nonempty Polish space is a continuous image of $\mathcal{N}$ (@thm:cplt-polish-image), and the closed set $F$ in @eq:dsdt-projection is a Polish space.

## Codes that a machine can write

For questions about models of set theory we must know which *parameter* a definition uses. A *tree* on a set $Z$ is a set of finite sequences of elements of $Z$ that contains each initial segment of each of its members. A *branch* of a tree $T$ is an infinite sequence $z$ with $z \restriction n \in T$ for all $n$, and $[T]$ is the set of the branches. We write a finite sequence of pairs as a pair $(s, t)$ of sequences of the same length. So for a tree $T$ on $\omega \times \omega$

$$ [T] = \{(x, y) \in \mathcal{N}^2 : (x \restriction n, y \restriction n) \in T \text{ for all } n\} . $$ {#eq:dsdt-branches}

The set $[T]$ is closed. Each closed set $F \subseteq \mathcal{N}^2$ has this form, where $T$ is the set of all $(x \restriction n, y \restriction n)$ with $(x, y) \in F$. For subsets of $\mathcal{N}^k$ we use trees on $\omega^k$ in the same way.

Let $a \in \mathcal{N}$. A relation between numbers and finite sequences is *decidable from $a$* if there is a program that decides it. The program can ask for values $a(i)$, and it stops on each input after finitely many steps.

::: definition def:dsdt-lightface (Classes with a parameter)
Let $a \in \mathcal{N}$. A set $A \subseteq \mathcal{N}^k$ is $\Sigma^1_1(a)$ if it is the projection of $[T]$ for a tree $T$ on $\omega^k \times \omega$ that is decidable from $a$. The classes $\Pi^1_n(a)$, $\Sigma^1_{n + 1}(a)$ and $\Delta^1_n(a)$ come from it by complements and projections as in @def:dsdt-projective. If $a = (0, 0, 0, \dots)$, we write $\Sigma^1_n$, $\Pi^1_n$ and $\Delta^1_n$. These thin letters are the name of a **lightface class**, and the classes with the thick letters are *boldface*.
:::

Each tree on $\omega \times \omega$ is decidable from some $a$, since a real can list its elements. So a set is $\boldsymbol{\Sigma}^1_n$ exactly if it is $\Sigma^1_n(a)$ for some $a$. But only countably many sets are $\Sigma^1_n$, since there are only countably many programs.

A statement about reals $x, y, \dots$ is *arithmetical in $a$* if we get it from relations that a program with the values of $x, y, \dots$ and $a$ decides, by "and", "or", "not" and quantifiers over natural numbers. The definition in @ex:dsdt-infinitely-many is one: for each $n$ there is an $m > n$ with $x_m = 1$.

::: proposition prop:dsdt-closure (Rules for the classes)
Let $a \in \mathcal{N}$ and $n \ge 1$.

1. Each set that is arithmetical in $a$ is $\Delta^1_1(a)$.
2. $\Sigma^1_n(a)$ and $\Pi^1_n(a)$ are closed under finite unions and intersections, and under the quantifiers "there is an $m \in \omega$" and "for all $m \in \omega$".
3. $\Sigma^1_n(a)$ is closed under "there is a $y \in \mathcal{N}$", and $\Pi^1_n(a)$ under "for all $y \in \mathcal{N}$".
4. If $A$ is in one of these classes and a program computes the values of $f(x)$ from the values of $x$ and $a$, then $f^{-1}(A)$ is in the same class.
5. The sets in $\Sigma^1_n(a)$ and in $\Pi^1_n(a)$ are $\Delta^1_{n + 1}(a)$.

The rules hold also for the boldface classes. There $f$ can be any continuous map, and countable unions and intersections do not lead out of $\boldsymbol{\Sigma}^1_n$ and $\boldsymbol{\Pi}^1_n$. So each Borel set is $\boldsymbol{\Delta}^1_1$.
:::

::: proof
*A normal form.* A set $A$ is $\Sigma^1_1(a)$ exactly if there is a relation $R$ with
$$ x \in A \iff \exists y \, \forall k \ R(x, y, k) , $$ {#eq:dsdt-normal-form}
where a program decides $R(x, y, k)$ from $k$ and the values of $x$, $y$ and $a$. Each tree gives such an $R$. Conversely, run the program on a pair $(s, t)$ of sequences of the same length $n$, for each $k < n$ and for at most $n$ steps. Stop it if it asks for a term outside of $s$ and $t$. Let $T$ be the set of the pairs for which it never says "no". Then $T$ is a tree that is decidable from $a$. A pair $(x, y)$ is a branch exactly if $R(x, y, k)$ holds for all $k$, since a "no" would come after finitely many steps.

*The case $n = 1$.* We put quantifiers together. For "there is an $m$" we write $m$ in front of $y$. For "there is a $z$" we code $y$ and $z$ in one real. For "for all $m$" we use
$$ \forall m \, \exists y \, \forall k \ R(x, m, y, k) \iff \exists z \, \forall m \, \forall k \ R(x, m, (z)_m, k) , $$ {#eq:dsdt-skolem}
where countable choice picks the $y$ for each $m$, and the code of a pair $(m, k)$ makes one quantifier of two. (For rule 1 no choice is necessary: $y$ is a natural number, and we take the least one.) "Or" and "and" are quantifiers over $m \in \{0, 1\}$. If we put a computable $f(x)$ into $R$, a program still decides it. So the rules 2 to 4 hold for $\Sigma^1_1(a)$, and by complements for $\Pi^1_1(a)$. Relations that a program decides are in both classes, so with rule 2 each arithmetical set is.

*The step from $n$ to $n + 1$.* A $\Sigma^1_{n + 1}(a)$ set has the form $\exists y \, B(x, y)$ with $B$ in $\Pi^1_n(a)$, and $\Pi^1_n(a)$ satisfies the rules. The same formulas prove them for $\Sigma^1_{n + 1}(a)$.

*Rule 5.* We can add a quantifier over a real that does not occur. So each $\Sigma^1_n(a)$ set is $\Pi^1_{n + 1}(a)$, and each $\Pi^1_n(a)$ set is $\Sigma^1_{n + 1}(a)$. The set $\forall k \, R$ is arithmetical, so it is $\Pi^1_1(a)$. So $\exists y \, \forall k \, R$ is $\Sigma^1_2(a)$, and the rest follows by induction with complements and projections.

*Boldface.* A continuous map is computable from some $a$: a real can list the pairs $(s, t)$ with $f([s]) \subseteq [t]$. Let $A_m$ be $\Sigma^1_n(a_m)$ for each $m$. One real $a$ codes all $a_m$ and the numbers of the programs. Then $\{(m, x) : x \in A_m\}$ is $\Sigma^1_n(a)$, and rule 2 applies. Open and closed sets are analytic by the case of @eq:dsdt-normal-form without $y$, so all Borel sets are analytic. Their complements are Borel, so they are analytic too.
:::

## An analytic set that is not Borel

::: theorem thm:dsdt-analytic-not-borel (Suslin)
There is a $\Sigma^1_1$ set $U \subseteq \mathcal{N} \times \mathcal{N}$ that is universal for the analytic sets. The set $D = \{x : (x, x) \in U\}$ is analytic, and it is not coanalytic. So it is not a Borel set.
:::

::: proof
Let $(s, t) \mapsto \langle s, t \rangle$ be a computable numbering of the pairs of finite sequences of the same length. For $a \in \mathcal{N}$ let $T_a$ be the set of the pairs $(s, t)$ with $a(\langle s \restriction i, t \restriction i \rangle) = 0$ for all $i \le \operatorname{len}(s)$. Each $T_a$ is a tree, and each tree is $T_a$ for some $a$. Let
$$ U = \{(a, x) : \exists y \, \forall i \ a(\langle x \restriction i, y \restriction i \rangle) = 0\} . $$ {#eq:dsdt-universal}
This is the form of @eq:dsdt-normal-form, so $U$ is $\Sigma^1_1$. Its sections are the projections of the sets $[T_a]$. These are all analytic sets of reals.

By rule 4 the set $D$ is analytic. Suppose that its complement is analytic. Then it is a section $U_a$, and
$$ a \in D \iff (a, a) \in U \iff a \in U_a \iff a \notin D , $$ {#eq:dsdt-diagonal}
a contradiction. The complement of a Borel set is Borel, and so analytic. So $D$ is not a Borel set.
:::

The same proof works for each level. If $V$ is universal for the $\boldsymbol{\Sigma}^1_n$ subsets of $\mathcal{N}^2$, then the set of the $(a, x)$ with $(a, x, y) \notin V$ for some $y$ is universal for $\boldsymbol{\Sigma}^1_{n + 1}$. So the projective hierarchy has new sets at each level.

::: check chk:dsdt-classes
1. Which level does the definition give for the set of the $x \in \mathcal{N}$ in which each number occurs at most finitely often?
2. Why is a countable set of reals $\boldsymbol{\Sigma}^0_2$?
3. The set of the pairs $(x, y)$ such that $y$ is a rearrangement of $x$: write it with one quantifier over reals. Can you also write it without one?
4. In the proof of @thm:dsdt-analytic-not-borel, why do we not get a contradiction for $D$ itself in place of its complement?
:::
