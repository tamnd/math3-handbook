---
title: Bounded formulas
---

The tests of the last section needed that "$x \subseteq y$" or "$f$ is a choice function for $A$" mean the same in $M$ and in $\mathbf{V}$. We checked this by hand each time. Now we prove it once for all formulas of a certain form, and we see which notions do not have this form.

::: definition def:absm-absolute (Absolute formula)
Let $M \subseteq N$ be classes. A formula $\varphi(x_1, \dots, x_n)$ is an **absolute formula** for $M, N$ if, for all $a_1, \dots, a_n \in M$,
$$ \varphi^M(a_1, \dots, a_n) \iff \varphi^N(a_1, \dots, a_n) . $$
If only the implication from $M$ to $N$ holds, $\varphi$ is *upward absolute*. If only the one from $N$ to $M$ holds, it is *downward absolute*. For $N = \mathbf{V}$ we say "absolute for $M$".

Let $F$ be a class function given by a formula $\psi(\bar{x}, y)$. $F$ is *absolute for* $M$ if $F(\bar{a}) \in M$ for all $\bar{a} \in M$ in the domain of $F$, and $\psi$ is absolute for $M$.
:::

"Absolute for $M$" is the same as "$M$ reflects $\varphi$" in F3 (@def:cum-reflects). The new word puts the formula first: we fix $\varphi$ and ask for which classes it keeps its meaning.

## Quantifiers with a bound

::: definition def:absm-delta-zero ($\Delta_0$ formula)
The **$\Delta_0$ formulas of set theory**, or *bounded* formulas, are built by these rules.

1. The atomic formulas $x \in y$ and $x = y$ are $\Delta_0$.
2. If $\varphi$ and $\psi$ are $\Delta_0$, then so are $\neg \varphi$, $\varphi \wedge \psi$, $\varphi \vee \psi$, $\varphi \to \psi$ and $\varphi \leftrightarrow \psi$.
3. If $\varphi$ is $\Delta_0$ and $x$, $y$ are different variables, then $\exists x\, (x \in y \wedge \varphi)$ and $\forall x\, (x \in y \to \varphi)$ are $\Delta_0$. We write them as $\exists x \in y\ \varphi$ and $\forall x \in y\ \varphi$.
:::

F2 has the same notion for arithmetic, with $x < y$ as the bound (@def:pa-delta-zero). There a bounded quantifier makes a finite search. Here it looks only at the elements of one given set.

::: theorem thm:absm-delta-zero ($\Delta_0$ formulas are absolute)
Let $M$ be a transitive class and $\varphi$ a $\Delta_0$ formula. Then $\varphi$ is absolute for $M$.
:::

This is a scheme, one theorem for each $\varphi$. Its proof uses no axiom about sets beyond logic, so it holds also in ZF without foundation.

::: proof
We use induction on $\varphi$. An atomic formula is equal to its relativization. If $\varphi$ and $\psi$ are absolute for $M$, then so are $\neg \varphi$, $\varphi \wedge \psi$ and the other combinations, since relativization keeps the connectives.

Let $\varphi(y, \bar{z})$ be $\exists x \in y\ \psi(x, y, \bar{z})$, and let $b, \bar{c} \in M$. Then $\varphi^M(b, \bar{c})$ says: there is $a \in M$ with $a \in b$ and $\psi^M(a, b, \bar{c})$. Since $M$ is transitive and $b \in M$, each $a \in b$ is in $M$. So we may leave out "$a \in M$". By the hypothesis for $\psi$, we may replace $\psi^M(a, b, \bar{c})$ by $\psi(a, b, \bar{c})$. We get: there is $a \in b$ with $\psi(a, b, \bar{c})$, and this is $\varphi(b, \bar{c})$. The formula $\forall x \in y\ \psi$ is $\neg \exists x \in y\ \neg \psi$.
:::

::: figure fig:absm-bounded {fig=f9-absm-bounded width=0.8}
What a $\Delta_0$ formula with the parameter $b = \{\{1\}, 2\}$ can see. Its first bounded quantifier runs over the elements of $b$, the next one over their elements, and so on. All these sets are in $\operatorname{TC}(b)$, below the dashed line. A transitive class that contains $b$ contains them all. The hollow points are other sets, which the formula never asks about.
:::

@fig:absm-bounded shows the reason in a picture. The truth of $\varphi(b)$ depends only on $b$ and on the sets in $\operatorname{TC}(b)$, and each transitive class with the element $b$ has the same $\operatorname{TC}(b)$.

## A list of absolute notions

A notion is absolute as soon as one of its definitions is a $\Delta_0$ formula. So the work is to write definitions with bounds.

::: proposition prop:absm-basic-notions (Basic absolute notions)
These notions can be defined by $\Delta_0$ formulas in ZF. So they are absolute for each transitive class $M$.

1. $x \subseteq y$; $x = \emptyset$; $z = \{x, y\}$; $z = x \cup y$; $z = x \cap y$; $z = x \setminus y$; $z = \bigcup x$; $z = x \cup \{x\}$.
2. $z = (x, y)$; "$z$ is an ordered pair"; $z = x \times y$.
3. "$r$ is a relation"; "$f$ is a function"; $x \in \operatorname{dom} f$; $y \in \operatorname{ran} f$; $f(x) = y$; "$f$ is a bijection from $x$ onto $y$"; $g = f \restriction x$.
4. "$x$ is transitive"; "$x$ is an ordinal"; "$x$ is a limit ordinal"; "$x$ is a natural number"; $x = \omega$.
:::

::: proof
We do one formula of each kind. The others follow the same pattern.

*Equations.* $z = \bigcup x$ says two inclusions: $\forall y \in x\ \forall u \in y\ (u \in z)$ and $\forall u \in z\ \exists y \in x\ (u \in y)$. Also $z = \{x, y\}$ is $x \in z \wedge y \in z \wedge \forall u \in z\ (u = x \vee u = y)$.

*Ordered pairs.* By definition $(x, y) = \{\{x\}, \{x, y\}\}$. So $z = (x, y)$ is
$$ \exists u \in z\ \exists v \in z\ \bigl( u = \{x\} \wedge v = \{x, y\} \wedge \forall w \in z\ (w = u \vee w = v) \bigr) , $$
where $u = \{x\}$ and $v = \{x, y\}$ stand for the $\Delta_0$ formulas above. For "$z$ is an ordered pair" we may not write $\exists x\, \exists y$, since these quantifiers have no bound. But the coordinates are elements of elements of $z$. So we write $\exists u \in z\ \exists x \in u\ \exists v \in z\ \exists y \in v\ (z = (x, y))$.

*Relations and functions.* "$r$ is a relation" is $\forall p \in r\ (p \text{ is an ordered pair})$. "There is $y$ with $(x, y) \in f$" is $\exists p \in f\ \exists v \in p\ \exists y \in v\ (p = (x, y))$, and this is $x \in \operatorname{dom} f$. In this way each quantifier over coordinates of pairs in $f$ gets three bounds. "$f$ is a function" says that $f$ is a relation and that two pairs in $f$ with the same first coordinate are equal.

*Ordinals.* "$x$ is transitive" is $\forall y \in x\ \forall z \in y\ (z \in x)$. By foundation, $x$ is an ordinal if and only if $x$ is transitive and $\forall y \in x\ \forall z \in x\ (y \in z \vee y = z \vee z \in y)$. Indeed $\in$ is well-founded on $x$, so a linear order by $\in$ is a well-order. An ordinal $x$ is a limit if it is not empty and $\forall y \in x\ \exists z \in x\ (y \in z)$. A natural number is an ordinal $x$ such that neither $x$ nor an element of $x$ is a limit. Finally, $\omega$ is the only limit ordinal that has no limit ordinal as an element.
:::

The formula for ordinals is right only in the presence of foundation. If $M$ and $\mathbf{V}$ both satisfy foundation, as here, there is no problem.

::: example ex:absm-ordered-pair ("Is an ordered pair" in a small set)
Let $M = \{0, 1, 2, \{1\}, z\}$ with $z = (0, 1) = \{\{0\}, \{0, 1\}\} = \{1, 2\}$. The set $M$ is transitive. The formula "$z$ is an ordered pair" starts with $\exists u \in z$. We take $u = 1$ and $x = 0 \in u$. Then $v = 2$ and $y = 1 \in v$, and $z = (0, 1)$ is true: $u = \{0\}$, $v = \{0, 1\}$, and $z$ has no other elements. The search went to $z$, to its elements and to their elements. It never used $\{1\}$, and it gives the same answer in each transitive set that contains $z$.

Compare this with $M' = \{0, z\}$, which is not transitive. In $M'$ no $u \in z$ exists, so $M'$ says that $z$ is empty.
:::

A proposition on formulas does not say that $M$ contains the sets that we want. For example, $z = \{x, y\}$ is absolute for the transitive set $\omega$, but $\{1, 2\} \notin \omega$. The function $(x, y) \mapsto \{x, y\}$ is absolute for $M$ if $M$ is also closed under it. If pairing, union and separation are true in $M$, then $M$ is closed under $\{x, y\}$, $(x, y)$, $x \cup y$, $\bigcup x$, $x \setminus y$, $\operatorname{dom} f$ and $\operatorname{ran} f$. With replacement in $M$ it is also closed under $x \times y$: first form $\{a\} \times y$ for one $a \in x$, then the set of all these, then its union.

## One quantifier without a bound

::: definition def:absm-sigma-one ($\Sigma_1$ and $\Pi_1$)
Let $\varphi$ be a $\Delta_0$ formula. A formula $\exists y_1 \dots \exists y_k\, \varphi$ is called $\Sigma_1$, and a formula $\forall y_1 \dots \forall y_k\, \varphi$ is called $\Pi_1$. Let $T$ be a theory. A formula is $\Delta_1$ *in* $T$ if $T$ proves that it is equivalent to a $\Sigma_1$ formula, and also that it is equivalent to a $\Pi_1$ formula.
:::

::: corollary cor:absm-sigma-one ($\Sigma_1$ goes up, $\Pi_1$ goes down)
Let $M$ be a transitive class.

1. Each $\Sigma_1$ formula is upward absolute for $M$, and each $\Pi_1$ formula is downward absolute for $M$.
2. If $\varphi$ is $\Delta_1$ in $T$, and the axioms of $T$ are true in $M$ and in $\mathbf{V}$, then $\varphi$ is absolute for $M$.
:::

::: proof
*Part 1.* Let $\varphi(\bar{y}, \bar{x})$ be $\Delta_0$. If $\bar{a} \in M$ and some $\bar{b} \in M$ has $\varphi^M(\bar{b}, \bar{a})$, then $\varphi(\bar{b}, \bar{a})$ by @thm:absm-delta-zero. So $\exists \bar{y}\, \varphi(\bar{y}, \bar{a})$ is true in $\mathbf{V}$. The negation of a $\Pi_1$ formula is equivalent to a $\Sigma_1$ formula, and this gives the other claim.

*Part 2.* Let $T$ prove $\varphi \leftrightarrow \sigma$ and $\varphi \leftrightarrow \pi$ with $\sigma$ a $\Sigma_1$ and $\pi$ a $\Pi_1$ formula. These equivalences are true in $M$ and in $\mathbf{V}$. If $\varphi^M(\bar{a})$, then $\sigma^M(\bar{a})$, so $\sigma(\bar{a})$ by part 1, and so $\varphi(\bar{a})$. If $\varphi(\bar{a})$, then $\pi(\bar{a})$, so $\pi^M(\bar{a})$, and so $\varphi^M(\bar{a})$.
:::

Part 2 needs only the finitely many axioms of $T$ that occur in the two proofs. @fig:absm-hierarchy shows the four classes of formulas.

::: figure fig:absm-hierarchy {fig=f9-absm-hierarchy width=0.85}
The four classes of formulas and the direction in which truth passes between a transitive class $M$ and $\mathbf{V}$. The $\Delta_0$ formulas are absolute. The $\Sigma_1$ formulas go up, since a witness in $M$ is a witness in $\mathbf{V}$. The $\Pi_1$ formulas go down. The $\Delta_1$ formulas do both, for models of the theory $T$.
:::

For example, "$x$ is countable" is the $\Sigma_1$ formula $\exists f\ (f \text{ is a one-to-one function from } x \text{ into } \omega)$. To see that this is $\Sigma_1$, we use a second quantifier $\exists w$ with $w = \omega$. If a model $M$ says that $x$ is countable, then $x$ is countable. The converse fails, as we see next. "$R$ is well-founded on $A$" is a $\Pi_1$ formula: each $X$ that is a nonempty subset of $A$ has an $R$-minimal element. It goes down. Section 1.5 shows that it is also $\Sigma_1$ in ZF, and that it goes up to $\mathbf{V}$ from many models.

## Notions that change

::: example ex:absm-not-absolute (Three notions that are not absolute)
Let $M$ be the ordinal $\omega + 2 = \{0, 1, 2, \dots, \omega, \omega + 1\}$. It is a transitive set, and its elements are ordinals.

1. *"$x$ is a cardinal".* This says that $x$ is an ordinal, and that no function maps an element of $x$ onto $x$. No element of $M$ is an ordered pair, since each nonempty element of $M$ contains $0$, and both elements $\{a\}$ and $\{a, b\}$ of a pair are nonempty. So $M$ has no functions except $\emptyset$. It says that $\omega + 1$ is a cardinal, which is false in $\mathbf{V}$.
2. *"$x$ is uncountable".* For the same reason, $M$ says that $\omega + 1$ is uncountable. In $\mathbf{V}$ it is countable.
3. *"$y$ is the power set of $x$".* The subsets of $2$ are $0$, $1$, $\{1\}$ and $2$. In $M$ there are only $0$, $1$ and $2$. So $M$ says that $3 = \{0, 1, 2\}$ is the power set of $2$. In general $M$ says that $n + 1$ is the power set of $n$.
:::

All three are $\Pi_1$ notions: "for each function …" and "for each subset …". A small model misses functions and subsets, so it can believe such a statement for lack of a counterexample. If $\varphi$ is $\Pi_1$ and true in $\mathbf{V}$, then it is true in $M$. So a true cardinal is a cardinal in each transitive $M$ that contains it.

The model $\omega + 2$ satisfies very few axioms, and one could hope that a good model makes no such mistake. But a countable transitive model $M$ of many axioms of ZFC makes all three. Section 1.7 constructs such models. The set $\mathcal{P}(\omega)^M$ that plays the role of the power set of $\omega$ in $M$ is $\mathcal{P}(\omega) \cap M$. It is countable, and $M$ says that it is uncountable. The ordinal $\omega_1^M$ that is the first uncountable cardinal in the eyes of $M$ is a countable ordinal. This is not a defect. Forcing changes cardinals and power sets on purpose, and it can do so because these notions are not absolute.

::: pitfall
"$x$ is finite" looks like "$x$ is countable", but it is absolute for the transitive models of ZF without the power set axiom. If $x \in M$ is finite, then a bijection from some $n \in \omega$ onto $x$ is a finite subset of $M$, and $M$ contains its finite subsets by pairing and union. So "finite" goes down as well as up.
:::

::: check chk:absm-delta-zero
1. Write "$z = x \cap y$" and "$x$ is a singleton" as $\Delta_0$ formulas.
2. Is "$x$ and $y$ are equinumerous" $\Sigma_1$, $\Pi_1$ or both? In which direction is it absolute?
3. Let $M \subseteq N$ be transitive classes, and let $\alpha \in M$ be a cardinal in $N$. Is $\alpha$ a cardinal in $M$?
:::
