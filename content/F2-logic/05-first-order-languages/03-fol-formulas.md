---
title: Formulas, free and bound variables
---

Terms name objects. Formulas make statements about them. The simplest formulas say that two terms are equal or that a relation holds between terms. The connectives of Chapter 1 and the two quantifiers build the rest. This section defines formulas, proves that each formula can be read in one way only, and separates the variables of a formula into the free ones and the bound ones.

## Formulas

::: definition def:fol-formula (First-order formula)
Let $\mathcal{L}$ be a language. An *atomic formula* of $\mathcal{L}$ is a string of one of these forms:

1. $\bot$;
2. $= t_1 t_2$ for terms $t_1$ and $t_2$ of $\mathcal{L}$;
3. $R t_1 \cdots t_n$ for an $n$-ary relation symbol $R$ of $\mathcal{L}$ and terms $t_1, \dots, t_n$ of $\mathcal{L}$.

A *construction sequence of formulas* is a finite sequence of strings $\sigma_1, \dots, \sigma_m$ in which each $\sigma_k$ is atomic, $\neg \sigma_i$, $(\sigma_i \circ \sigma_j)$ for a binary connective $\circ$, $\forall x \, \sigma_i$ or $\exists x \, \sigma_i$, with $i, j < k$. A **first-order formula** of $\mathcal{L}$, or a formula, is the last string of some construction sequence of formulas.
:::

::: lean def:fol-formula
:::

So the formulas are built as the propositional formulas of @def:plf-formula were, with two changes. The atomic formulas are now strings of terms with a relation symbol or $=$ in front, in place of propositional variables. And there are two new rules: if $\varphi$ is a formula and $x$ is a variable, then $\forall x \, \varphi$ and $\exists x \, \varphi$ are formulas. The quantifier $\forall x$ is read "for each $x$", and $\exists x$ is read "there is an $x$ such that", as in F1 (@def:universal-quantifier, @def:existential-quantifier). Note that $\forall x \, \varphi$ is a formula for each $\varphi$, also when $x$ does not occur in $\varphi$.

As with terms, we write atomic formulas in the usual notation: $t_1 = t_2$ for $= t_1 t_2$, $R(t_1, \dots, t_n)$ for $R t_1 \cdots t_n$, and $t_1 < t_2$ for a binary relation symbol that is not a letter. We leave out the outermost parentheses, as in Chapter 1. We put parentheses around an atomic formula in the usual notation after $\neg$ or a quantifier, and write $\neg (x = y)$ and $\forall x \, (x < y)$, so that the reader sees where the atomic formula ends.

::: example ex:fol-formulas (Formulas of arithmetic)
In $\mathcal{L}_{\mathrm{ar}}$ the official string $\forall x \, \exists y \, {<} x y$ is a formula, by the construction sequence ${<} x y$, $\exists y \, {<} x y$, $\forall x \, \exists y \, {<} x y$. In the usual notation it is $\forall x \, \exists y \, (x < y)$. The formula
$$
\forall x \, \forall y \, (x \cdot y = 0 \to (x = 0 \vee y = 0))
$$
says that a product is $0$ only when a factor is $0$. The strings $x + y$, $\forall x$, $\exists 0 \, (0 = 0)$ and $S(x < y)$ are not formulas. The first is a term, the second has no body, the third quantifies a constant symbol, and the fourth applies a function symbol to a formula.
:::

## Unique readability of formulas

A formula must be read in one way only, so that the definitions by recursion of the next sections make sense. The proof uses unique readability of terms for the atomic formulas, and a direct induction for the rest.

::: proposition prop:fol-formula-readability (Unique readability of formulas)
1. If one formula is an initial segment of another formula, then the two formulas are equal.
2. Each formula is of exactly one of the forms: atomic, $\neg \psi$, $(\psi \circ \chi)$, $\forall x \, \psi$ or $\exists x \, \psi$. The formulas $\psi$ and $\chi$, the connective $\circ$ and the variable $x$ are determined by the formula, and so are the terms and the symbol of an atomic formula.
:::

::: proof
1. Let $\varphi$ be an initial segment of $\psi$. We use strong induction on the length of $\varphi$, the shorter string. The two strings start with the same symbol, and the first symbol decides the form, by the definition.

   - If it is $\bot$, then $\varphi = \psi = \bot$.
   - If it is a relation symbol $R$, then $\varphi = R t_1 \cdots t_n$ and $\psi = R u_1 \cdots u_n$, and one of $t_1$ and $u_1$ is an initial segment of the other. So $t_1 = u_1$ by @cor:fol-term-no-prefix, and in the same way $t_2 = u_2$, up to $t_n = u_n$. So $\varphi = \psi$. The symbol $=$ is the case $n = 2$.
   - If it is $\neg$, then $\varphi = \neg \varphi'$ and $\psi = \neg \psi'$, and $\varphi'$ is an initial segment of $\psi'$ and shorter than $\varphi$. By the induction hypothesis $\varphi' = \psi'$.
   - If it is a quantifier, then the second symbol of both strings is the same variable $x$, and the argument is the same as for $\neg$.
   - If it is $($, then $\varphi = (\varphi_1 \circ \varphi_2)$ and $\psi = (\psi_1 \circ' \psi_2)$. One of $\varphi_1$ and $\psi_1$ is an initial segment of the other, and the shorter one is shorter than $\varphi$. By the induction hypothesis, applied to the shorter one, $\varphi_1 = \psi_1$. So $\circ = \circ'$, and $\varphi_2 )$ is an initial segment of $\psi_2 )$. Then one of $\varphi_2$ and $\psi_2$ is an initial segment of the other, and as before $\varphi_2 = \psi_2$.

2. The first symbol decides the form. The parts are determined by the same steps as in part 1. If $(\varphi_1 \circ \varphi_2) = (\psi_1 \circ' \psi_2)$, then one of $\varphi_1$ and $\psi_1$ is an initial segment of the other, so they are equal by part 1, and the rest follows.
:::

So each formula has one formation tree, and definitions by recursion on formulas work, with the proof of @thm:plf-recursion-formulas. The subformulas of a formula are defined as in @def:plf-subformula, with the new clause $\operatorname{Sub}(\forall x \, \psi) = \{\forall x \, \psi\} \cup \operatorname{Sub}(\psi)$, and the same for $\exists$. The *quantifier depth* $\operatorname{qd}(\varphi)$ is $0$ for an atomic formula, it is $\operatorname{qd}(\psi) + 1$ for $\forall x \, \psi$ and $\exists x \, \psi$, and the connectives do not change it: $\operatorname{qd}(\neg \psi) = \operatorname{qd}(\psi)$ and $\operatorname{qd}((\psi \circ \chi)) = \max(\operatorname{qd}(\psi), \operatorname{qd}(\chi))$. Induction on formulas proves a claim about all formulas from the atomic case and one step for each connective and each quantifier.

## Free and bound occurrences

In $\forall x \, (x < y)$ the variables $x$ and $y$ play different roles. The formula says something about $y$: that each element is below $y$. It says nothing about one particular $x$, and $\forall z \, (z < y)$ says the same thing. F1 called $x$ a [[bound-variable|bound variable]] here. In a formula a variable can occur many times, and the same variable can be bound at one place and not at another, so we classify the occurrences, not the variables.

::: definition def:fol-free-occurrence (Free and bound occurrences)
An occurrence of a quantifier $\forall x$ or $\exists x$ in a formula $\varphi$ starts a subformula $\forall x \, \psi$ or $\exists x \, \psi$ of $\varphi$, and $\psi$ is the *scope* of this occurrence. An occurrence of a variable $x$ in $\varphi$ is *bound* when it is in a subformula $\forall x \, \psi$ or $\exists x \, \psi$ of $\varphi$, with the same variable $x$. Otherwise it is a **free occurrence**. The set $\operatorname{FV}(\varphi)$ is the set of the variables that have a free occurrence in $\varphi$.
:::

The $x$ right after $\forall$ is itself bound, by this definition. An occurrence of $x$ in a term $t$ is free in the atomic formulas that contain $t$, since an atomic formula has no quantifier. The set $\operatorname{FV}$ has a recursion, which the proofs and the programs use.

::: lemma lem:fol-free-variables (The free variables by recursion)
For atomic formulas, $\operatorname{FV}(\bot) = \varnothing$, $\operatorname{FV}(t_1 = t_2) = \operatorname{var}(t_1) \cup \operatorname{var}(t_2)$ and $\operatorname{FV}(R(t_1, \dots, t_n)) = \operatorname{var}(t_1) \cup \dots \cup \operatorname{var}(t_n)$. For the other forms,
$$
\operatorname{FV}(\neg \psi) = \operatorname{FV}(\psi), \quad \operatorname{FV}((\psi \circ \chi)) = \operatorname{FV}(\psi) \cup \operatorname{FV}(\chi), \quad \operatorname{FV}(\forall x \, \psi) = \operatorname{FV}(\exists x \, \psi) = \operatorname{FV}(\psi) \setminus \{x\} .
$$
:::

::: proof
An atomic formula has no quantifier, so each occurrence of a variable in it is free. The subformulas of $\neg \psi$ other than $\neg \psi$ itself are the subformulas of $\psi$, and $\neg \psi$ starts with no quantifier, so an occurrence in $\psi$ is free in $\neg \psi$ exactly when it is free in $\psi$. The same holds for $(\psi \circ \chi)$. In $\forall x \, \psi$ each occurrence of $x$ is in the subformula $\forall x \, \psi$, so it is bound. An occurrence of a variable $y \neq x$ is in a subformula $\forall y \, \theta$ of $\forall x \, \psi$ exactly when it is in such a subformula of $\psi$.
:::

::: definition def:fol-sentence (Sentence)
A **sentence** is a formula with no free occurrence of a variable, that is, a formula $\sigma$ with $\operatorname{FV}(\sigma) = \varnothing$.
:::

::: lean def:fol-sentence
:::

The sentence $\forall x \, \exists y \, (x < y)$ makes a claim about a structure, true or false. The formula $\exists y \, (x < y)$ makes a claim about an element $x$, and it is true for some elements and false for others. In this way a formula with free variables acts as a predicate of F1, and a sentence acts as a statement.

::: example ex:fol-free-bound (A variable both free and bound)
Let $\varphi$ be $\forall x \, R(x, y) \to \exists y \, R(x, y)$, in the language $\{c, f, R\}$. The first $x$ after $\forall$ and the $x$ in $R(x, y)$ in the first part are bound. The $y$ in the first part is free. In the second part the $y$ after $\exists$ and the $y$ in $R(x, y)$ are bound, and $x$ is free. So $\operatorname{FV}(\varphi) = \{x, y\}$, and both variables also have bound occurrences. @fig:fol-free-bound marks each occurrence.
:::

::: figure fig:fol-free-bound {fig=f2-fol-free-bound width=0.9}
The formula $\forall x \, R(x, y) \to \exists y \, R(x, y)$ with its occurrences of variables. An arc joins each bound occurrence to the quantifier that binds it. The free occurrences, $y$ in the first part and $x$ in the second, have no arc.
:::

A formula such as the one in @ex:fol-free-bound is legal but hard to read. When we write formulas, we try to use each variable either free or bound, and to bind each variable once. @prop:fol-renaming shows that a bound variable can always be renamed, so this costs nothing.

We write $\varphi(x_1, \dots, x_n)$ for a formula $\varphi$ to show that $\operatorname{FV}(\varphi) \subseteq \{x_1, \dots, x_n\}$, with distinct variables $x_1, \dots, x_n$. The notation does not claim that each $x_i$ occurs free in $\varphi$. In the package examples/F2/fol, the function `FreeVars` computes $\operatorname{FV}(\varphi)$ by the recursion of @lem:fol-free-variables, and for the formula of @ex:fol-free-bound it returns the list $y, x$, in the order of the first free occurrence.

::: check chk:fol-formulas
1. Write $\forall x \, (R(x, c) \to \exists y \, \neg R(f(y), x))$ in official form, and list its subformulas.
2. Find $\operatorname{FV}$ of $\exists x \, (x < y) \wedge \forall y \, (y < x)$, and mark each occurrence of $x$ and $y$ as free or bound.
3. Which of these are sentences: $\forall x \, (x = x)$, $\forall x \, (x = y)$, $\exists y \, \forall x \, (x = y)$, $0 < S(0)$?
:::
