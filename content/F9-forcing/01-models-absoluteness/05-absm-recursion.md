---
title: Recursion is absolute
---

Many notions of set theory are not defined by one formula with bounds, but by recursion: the rank, the sum of two ordinals, truth in a structure. This section proves that recursion keeps absoluteness, for models of a large part of ZF. After this theorem one line is enough for most notions that we need.

A small case shows the idea. The number $\operatorname{rank}(x)$ is defined from the numbers $\operatorname{rank}(y)$ for $y \in x$. Let $M$ be transitive and $x \in M$. The computation of $\operatorname{rank}(x)$ goes down to the elements of $x$, to their elements, and so on. It stays in $M$ all the time. If $M$ can also write down the whole computation as one set, then $M$ finds the correct value. For $x = \{\{1\}, 2\}$, this set is the function
$$ \{(0, 0), \ (1, 1), \ (\{1\}, 2), \ (2, 2)\} $$
on $\operatorname{TC}(x)$, and $\operatorname{rank}(x) = \max(2, 2) + 1 = 3$.

## Recursion on a class

F3 proves recursion on the ordinals (@thm:tfr-recursion) and on a set with a well-founded relation (@thm:tfr-recursion-wf). We need both forms at the same time, on a class. Let $A$ be a class and $R$ a class of pairs. For $x \in A$ let $\operatorname{pred}_R(x) = \{y \in A : y \mathrel{R} x\}$. We say that $R$ is *set-like* on $A$ if each $\operatorname{pred}_R(x)$ is a set. We say that $R$ is *well-founded* on $A$ if each nonempty set $X \subseteq A$ has an $R$-minimal element. For example, $\in$ is set-like and well-founded on $\mathbf{V}$, by the axiom of foundation.

::: theorem thm:absm-recursion (Recursion is absolute)
Let $R$ be a well-founded and set-like relation on a class $A$, and let $G$ be a class function of two variables on all pairs of sets.

1. ZF without the power set axiom proves: there is exactly one class function $F$ with domain $A$ such that
$$ F(x) = G(x, F \restriction \operatorname{pred}_R(x)) \quad \text{for each } x \in A . $$ {#eq:absm-recursion}
2. Let $M$ be a transitive class in which the axioms of ZF without the power set axiom are true. Suppose that $A$, $R$ and $G$ are absolute for $M$, and that $\operatorname{pred}_R(x) \in M$ for each $x \in A \cap M$. Then $F$ is absolute for $M$: for each $x \in A \cap M$ we have $F(x) \in M$ and $F^M(x) = F(x)$.
:::

The function $F^M$ in part 2 is the function that $M$ gets when it reads part 1 for itself. That $A$ is absolute for $M$ means that the formula $x \in A$ is, and the same for $R$. That $G$ is absolute means also that $G(x, s) \in M$ for $x, s \in M$, by @def:absm-absolute.

::: proof
*Part 1.* We say that a set $d \subseteq A$ is *closed* if $\operatorname{pred}_R(y) \subseteq d$ for each $y \in d$. An *approximation* is a function $s$ whose domain $d$ is a closed set and which has $s(y) = G(y, s \restriction \operatorname{pred}_R(y))$ for each $y \in d$.

*Two approximations $s$ and $s'$ agree where both are defined.* If not, let $X$ be the set of the $y \in \operatorname{dom} s \cap \operatorname{dom} s'$ with $s(y) \ne s'(y)$, and let $y$ be an $R$-minimal element of $X$. Then $\operatorname{pred}_R(y)$ is a subset of both domains, and $s$ and $s'$ agree on it. So $s(y) = G(y, s \restriction \operatorname{pred}_R(y)) = G(y, s' \restriction \operatorname{pred}_R(y)) = s'(y)$, against the choice of $y$.

*Each $x \in A$ is in a closed set.* Let $d_0 = \{x\}$ and $d_{n+1} = \bigcup \{\operatorname{pred}_R(y) : y \in d_n\}$. These sets exist by replacement, union and recursion on $\omega$, and $\operatorname{cl}(x) = \bigcup_{n} d_n$ is closed. It is the least closed set that contains $x$.

*Each $x \in A$ is in the domain of an approximation.* Suppose that this is false for $x$. Let $X$ be the set of the $y \in \operatorname{cl}(x)$ that are in the domain of no approximation. It contains $x$, so it has an $R$-minimal element $y$. Each $z \in \operatorname{pred}_R(y)$ is in $\operatorname{cl}(x)$ and not in $X$, so there is an approximation with $z$ in its domain. Its restriction $s_z$ to $\operatorname{cl}(z)$ is an approximation too, and it is the only one with the domain $\operatorname{cl}(z)$. By replacement and union, $s = \bigcup \{s_z : z \in \operatorname{pred}_R(y)\}$ is a set. The functions $s_z$ agree where two of them are defined, so $s$ is an approximation, and $\operatorname{pred}_R(y) \subseteq \operatorname{dom} s$. We have $y \notin \operatorname{dom} s$, so $s \cup \{(y, G(y, s \restriction \operatorname{pred}_R(y)))\}$ is a function. It is an approximation with $y$ in its domain, and this is a contradiction.

So we can define $F(x) = v$ by the formula
$$ \exists s\ (s \text{ is an approximation} \wedge x \in \operatorname{dom} s \wedge s(x) = v) . $$ {#eq:absm-recursion-formula}
This $F$ is a class function on $A$, and it agrees with each approximation on its domain. So it satisfies @eq:absm-recursion. If $F'$ satisfies it too, then the restriction of $F'$ to $\operatorname{cl}(x)$ is an approximation, so $F'(x) = F(x)$.

*Part 2.* First we check that part 1 can be applied inside $M$. Let $x \in A \cap M$. The set of the predecessors of $x$ in the sense of $M$ is $\{y \in M : y \in A \wedge y \mathrel{R} x\}$, as $A$ and $R$ are absolute. This is $\operatorname{pred}_R(x)$, since $\operatorname{pred}_R(x) \in M$ and $M$ is transitive. So $M$ says that $R$ is set-like. $M$ says also that $R$ is well-founded: a nonempty $X \in M$ with $X \subseteq A$ has an $R$-minimal element $y$ in $\mathbf{V}$, and $y \in X \subseteq M$ is $R$-minimal in $M$. So part 1 is true in $M$, and it gives a class function $F^M$ on $A \cap M$ with values in $M$.

Next, "$s$ is an approximation" is absolute for $M$. Let $s \in M$ be a function with domain $d$. "$d \subseteq A$" and "$d$ is closed" mean the same in $M$, since $\operatorname{pred}_R(y)$ does. For $y \in d$, the set $s \restriction \operatorname{pred}_R(y)$ is in $M$ by separation in $M$, and it means the same. As $G$ is absolute, the equation $s(y) = G(y, s \restriction \operatorname{pred}_R(y))$ is true in $M$ if and only if it is true.

Now let $x \in A \cap M$ and $v = F^M(x)$. By @eq:absm-recursion-formula in $M$, there is $s \in M$ that is an approximation in $M$ with $s(x) = v$. Then $s$ is an approximation, and so $F(x) = s(x) = v$. So $F(x) = F^M(x) \in M$.
:::

The proof of part 2 did not compare two recursions step by step. $M$ proves for itself that its approximation exists, and an approximation of $M$ is a true one.

::: remark rem:absm-finite-list (Finitely many axioms are enough)
For given formulas for $A$, $R$ and $G$, the proof of part 1 uses finitely many cases of separation and replacement. So part 2 holds for each transitive class $M$ in which the axioms of a certain finite list $\Lambda$ are true. The list depends on $A$, $R$ and $G$. When we use the theorem finitely many times, one finite list is enough for all of them. Section 1.7 needs this, since there $M$ satisfies only a finite list of axioms.
:::

## What follows

::: proposition prop:absm-recursive-notions (Notions defined by recursion)
Let $M$ be a transitive class in which the axioms of ZF without the power set axiom are true. Then $\omega \in M$ and $V_\omega \in M$, and these functions are absolute for $M$.

1. $x \mapsto \operatorname{TC}(x)$ and $x \mapsto \operatorname{rank}(x)$.
2. The sum $\alpha + \beta$, the product $\alpha \cdot \beta$ and the power $\alpha^\beta$ of ordinals, with $\alpha \ge 1$ for the power.
3. The function $d$ on $\omega$ of Ackermann, which sends a code to its hereditarily finite set, and $n \mapsto V_n$ for $n \in \omega$.
4. The set of the codes of formulas, and the relation $(A, \in) \models \varphi[a]$ between a set $A \in M$, a code $\varphi$ and an assignment $a$ with values in $A$.
:::

::: proof
For each function we give $A$, $R$ and $G$. In each case, $A$ and $R$ are absolute, the predecessors of a point of $M$ form a set in $M$, and $G$ is made from functions that are absolute by @prop:absm-basic-notions.

*Part 1.* Let $A = \mathbf{V}$ and let $R$ be $\in$, so that $\operatorname{pred}_R(x) = x$. For the closure take $G(x, s) = x \cup \bigcup \operatorname{ran} s$, since $\operatorname{TC}(x) = x \cup \bigcup_{y \in x} \operatorname{TC}(y)$. For the rank take $G(x, s) = \bigcup \{\beta \cup \{\beta\} : \beta \in \operatorname{ran} s\}$, as the supremum of a set of ordinals is its union (@prop:cum-rank-properties).

*Part 2.* Let $A = \mathbf{Ord}$ with $\in$, and fix $\alpha \in M$. The recursions are
$$ \alpha + \beta = \alpha \cup \{\alpha + \gamma : \gamma < \beta\}, \qquad \alpha \cdot \beta = \bigcup_{\gamma < \beta} (\alpha \cdot \gamma + \alpha) , $$
and $\alpha^\beta = 1 \cup \bigcup_{\gamma < \beta} (\alpha^\gamma \cdot \alpha)$. The sum is absolute by the first recursion. Then it may be used in the function $G$ of the product, and the product in the one of the power.

*Part 3.* The set $\omega$ is in $M$ by part 7 of @prop:absm-axiom-tests. Let $A = \omega$, and let $m \mathrel{R} n$ if bit $m$ of the binary number $n$ is 1. This relation is absolute, since the powers $2^m$ are, by part 2. By @thm:zfc-ackermann the function $d$ is given by $d(n) = \{d(m) : m \mathrel{R} n\}$, so $G(n, s) = \operatorname{ran} s$. By replacement in $M$, the range $V_\omega$ of $d$ is in $M$. Then $V_n = \{x \in V_\omega : \operatorname{rank}(x) < n\}$.

*Part 4.* We code $x_i \in x_j$, $x_i = x_j$, $\neg \varphi$, $\varphi \wedge \psi$ and $\exists x_i\, \varphi$ by the tuples $(0, i, j)$, $(1, i, j)$, $(2, \varphi)$, $(3, \varphi, \psi)$ and $(4, i, \varphi)$. Here $i, j \in \omega$, and the parts of a tuple are in its transitive closure. The other signs are abbreviations. All codes are in $V_\omega$. "$x$ is a code" is a recursion on $V_\omega$ with the relation $y \in \operatorname{TC}(x)$: $x$ is a code if it is one of these tuples and its parts are codes, or numbers for $i$ and $j$.

For the truth, fix $A \in M$. An assignment is a function $a$ from a finite subset of $\omega$ into $A$. The set of all assignments is in $M$, as the union of the sets of assignments with $n$ elements. These sets come from a recursion on $n$ that adds one pair at a time. Let $\operatorname{Sat}(\varphi)$ be the set of the assignments $a$ that are defined on all free variables of $\varphi$ and for which $(A, \in) \models \varphi[a]$. For example, $a \in \operatorname{Sat}(\exists x_i\, \varphi)$ if $a$ is defined on the free variables of $\exists x_i\, \varphi$ and some $b \in A$ has $a[i \mapsto b] \in \operatorname{Sat}(\varphi)$. Here $a[i \mapsto b]$ is the assignment $a$ with the value at $i$ changed to $b$. The clauses for the other codes are of the same kind. So $\operatorname{Sat}$ is a recursion on codes, all quantifiers in its function $G$ are bounded by $A$, by $\omega$ or by the set of the assignments, and these sets are in $M$.
:::

Part 4 says that a transitive model cannot be wrong about truth in a set. If $A \in M$ and $M$ says that $(A, \in)$ is a model of ZFC, then it is one. Chapter 2 uses the same recursion to show that the constructible universe means the same in all inner models.

The power set does not occur in the list, and $\alpha \mapsto V_\alpha$ does not either. For $\alpha > \omega$ the set $V_\alpha$ is computed from power sets. In $M$ this function gives $V_\alpha^M = V_\alpha \cap M$, since the rank is absolute. This holds if the power set axiom is true in $M$, so that $M$ can compute the function at all.

## Well-founded relations

::: proposition prop:absm-well-founded (Well-foundedness is absolute)
Let $M$ be a transitive class in which the axioms of ZF without the power set axiom are true. Let $A \in M$, and let $R \in M$ be a relation on $A$. Then $R$ is well-founded on $A$ if and only if "$R$ is well-founded on $A$" is true in $M$.
:::

::: proof
Let $R$ be well-founded on $A$. The statement is $\Pi_1$, so it goes down to $M$ by @cor:absm-sigma-one.

Now let the statement be true in $M$. We use part 1 of @thm:absm-recursion in $M$, for the set $A$, the relation $R$ and the function $G(x, s) = \bigcup \{\beta \cup \{\beta\} : \beta \in \operatorname{ran} s\}$. It gives a function $\rho \in M$ from $A$ into the ordinals of $M$ such that $\rho(y) < \rho(x)$ whenever $y \mathrel{R} x$. That $\rho$ is a set in $M$ follows from replacement in $M$. "Function", "ordinal" and "$<$" are absolute, so $\rho$ has the same properties in $\mathbf{V}$. Let $X \subseteq A$ be a nonempty set, in $M$ or not. The ordinals $\rho(x)$ with $x \in X$ have a least one, $\rho(m)$. Then no $y \in X$ has $y \mathrel{R} m$, so $m$ is $R$-minimal in $X$.
:::

The function $\rho$ is a witness for a statement about all subsets of $A$, also about those that $M$ does not have. This is the reason why the proposition holds. It shows that "$R$ is well-founded" is $\Delta_1$ in ZF: it is equivalent to "there is a function from $A$ into an ordinal that is increasing along $R$".

::: example ex:absm-false-well-founded (A model that is too small)
Let $R = \{(2n + 2, 2n) : n \in \omega\}$ on $\omega$. Then $2 \mathrel{R} 0$, $4 \mathrel{R} 2$, $6 \mathrel{R} 4$ and so on. The set of the even numbers has no $R$-minimal element, and $R$ is not well-founded.

Let $M$ be the least transitive set that contains $\omega$ and $R$. Its elements are $R$, $\omega$, the natural numbers, and the pairs in $R$ with their elements $\{2n + 2\}$ and $\{2n + 2, 2n\}$. The subsets of $\omega$ among them are $\omega$ itself and finite sets. Each nonempty finite set has an $R$-minimal element, its largest one. The set $\omega$ has the minimal element $1$. So "$R$ is well-founded on $\omega$" is true in $M$. The model $M$ has $R$, and it does not have the set of the even numbers. Separation fails in $M$, and so does the recursion that would give $\rho$.
:::

The proposition returns in Chapter 10. There the question is if an ultrapower of the universe is well-founded, and in Chapter 11 trees on $\omega$ carry sets of real numbers from one model to another. In both places the function $\rho$, or a proof that no such function exists, is what passes between the models.

::: check chk:absm-recursion
1. For the recursion of the rank, write the approximation with the least domain that has $x = \{1, \{\{1\}\}\}$ in it.
2. Let $M$ be a transitive model of ZF without the power set axiom, and let $\alpha, \beta \in M$ be ordinals. Why is $\alpha + \beta \in M$? Is $\omega + \omega \in M$?
3. In @ex:absm-false-well-founded, what happens in the proof of @prop:absm-well-founded? Which step cannot be made in $M$?
:::
