---
title: Formulas with more quantifiers
---

In a bar with at least one person there is a person such that, if this person drinks, then all drink. F2 derived this sentence (@prop:fnd-drinker). In prenex form it is
$$ \exists x \, \forall y \, (D(x) \to D(y)), $$
and @thm:focl-herbrand says nothing about it, since a universal quantifier stands behind the first. Is there still a finite list of candidates for $x$?

## An opponent with functions

Read the sentence as a game. You name a person $x$. Then an opponent names a person $y$, and the opponent wins if $x$ drinks and $y$ does not. The answer of the opponent may depend on your choice, so it is a function $f$ of $x$. The sentence is true if no function $f$ wins against all your choices, that is, if $\exists x \, (D(x) \to D(f(x)))$ is true for each $f$. This last sentence has only existential quantifiers.

::: definition def:focl-herbrand-form (Herbrand normal form)
Let $A$ be a prenex sentence $Q_1 x_1 \dots Q_n x_n \, M$ with the matrix $M$. For each $j$ with $Q_j = \forall$ take a new function symbol $f_j$, whose arguments are the variables $x_i$ with $i < j$ and $Q_i = \exists$. If there are none, $f_j$ is a new constant. In $M$ replace each such $x_j$ by $f_j$ with its arguments, and call the result $M^H$. The **Herbrand normal form** $A^H$ of $A$ is the sentence $M^H$ with the quantifiers $\exists x_i$ of $A$ in front. For a set $\Gamma$ of prenex sentences, $\Gamma^H$ is the set of their Herbrand normal forms, with different new symbols for different sentences.
:::

For example, $(\forall x \, \exists y \, \forall z \, R(x, y, z))^H$ is $\exists y \, R(a, y, f(y))$ with a new constant $a$ and a new symbol $f$. The [[herbrand-normal-form]] of the drinker sentence is $\exists x \, (D(x) \to D(f(x)))$. This is the sentence of @ex:focl-two-terms. It is valid, and it needs two terms.

::: theorem thm:focl-herbrand-general (Herbrand's theorem for each sentence) {lean="none: Herbrand's theorem is not in Mathlib"}
Let $\Gamma$ be a finite set of prenex sentences. Take the language of $\Gamma^H$, with one more constant if it has none. These are equivalent:

1. $\Gamma$ is derivable.
2. $\Gamma^H$ is derivable.
3. There are finitely many closed instances of the matrices of $\Gamma^H$ that are valid together.
:::

Each formula has an equivalent prenex formula (@thm:fol-prenex), so the theorem covers all sentences. We show that 1 gives 2, that 2 gives 3 and that 3 gives 1.

::: proof
*From 1 to 2.* It is enough to derive $\neg A, A^H$ for each $A$ in $\Gamma$. Then cuts on the sentences $A$ replace each $A$ in $\Gamma$ by $A^H$. Let $A$ be $Q_1 x_1 \dots Q_n x_n \, M$. Take new variables $z_i$ for the $i$ with $Q_i = \exists$. Let $A_j$ be the formula $Q_{j+1} x_{j+1} \dots Q_n x_n \, M$ in which each $x_i$ with $i \leq j$ is replaced: by $z_i$ if $Q_i = \exists$, and by $f_i$ with its arguments $z_k$ if $Q_i = \forall$. Let $A_j^H$ be the matrix $M^H$ with the quantifiers $\exists x_i$ for $i > j$ in front and with $z_i$ for the other variables $x_i$. We derive $\neg A_j, A_j^H$ for $j = n, n-1, \dots, 0$.

For $j = n$ the sequent has the form $\neg B, B$, and @lem:focl-identity derives it. Now let $\neg A_j, A_j^H$ be derived with $j \geq 1$. If $Q_j = \exists$, the rule for $\exists$ with the term $z_j$ infers $\neg A_j, A_{j-1}^H$. Then $z_j$ is no longer free in the second formula, and the rule for $\forall$ infers $\neg A_{j-1}, A_{j-1}^H$. If $Q_j = \forall$, then $A_j^H$ and $A_{j-1}^H$ are the same. The formula $\neg A_{j-1}$ begins with $\exists x_j$, and the rule for $\exists$ with the term $f_j(\dots)$ infers it from $\neg A_j$. For $j = 0$ we have $\neg A, A^H$.

*From 2 to 3.* All formulas in $\Gamma^H$ have only the quantifier $\exists$. By @thm:focl-cut-elimination and @lem:focl-instances a finite set of instances of their matrices is valid. A constant takes the place of the free variables.

*From 3 to 1.* Suppose that $\Gamma$ is not derivable. By @cor:focl-complete there is a structure in which all $A$ in $\Gamma$ are false. Then $\neg A$ is true, and $\neg A$ has $\forall x_i$ where $A$ has $\exists x_i$, and $\exists x_j$ where $A$ has $\forall x_j$. So we can choose functions for the symbols $f_j$ that answer each choice of the earlier $x_i$: with these values $\neg M^H$ is true for all values of the $x_i$. In the structure with these functions each instance of the matrices of $\Gamma^H$ is false. This contradicts 3.
:::

The proof from 3 to 1 goes through a structure and chooses functions. (The language of $\Gamma$ is finite, so the completeness theorem of F2 gives a countable structure. Then one can always choose the first element of a list that works, and the axiom of choice is not needed.) It gives no derivation of $\Gamma$. The following proof does.

::: proposition prop:focl-herbrand-finite (Back by finite means) {lean="none: Herbrand's theorem is not in Mathlib"}
Let $\Gamma$ be a finite set of prenex sentences without the sign $=$. From closed instances of the matrices of $\Gamma^H$ that are valid together, a program computes a derivation of $\Gamma$ without cuts.
:::

We first look at the drinker. The valid instances are $D(c) \to D(f(c))$ and $D(f(c)) \to D(f(f(c)))$. The symbol $f$ must go, since it does not occur in $\Gamma$. We write a variable $a$ for the term $f(c)$ and a variable $b$ for $f(f(c))$, and we undo the quantifiers from the inside. Let $S$ be the drinker sentence.

| Sequent, from the top down | Step |
| --- | --- |
| $D(c) \to D(a), \ D(a) \to D(b)$ | valid without quantifiers |
| $D(c) \to D(a), \ \forall y \, (D(a) \to D(y))$ | for all, with the eigenvariable $b$ |
| $D(c) \to D(a), \ S$ | exists, with the term $a$ |
| $\forall y \, (D(c) \to D(y)), \ S$ | for all, with the eigenvariable $a$ |
| $S$ | exists, with the term $c$ |

The order matters. The variable $a$ occurs in the second formula, so the step for $a$ must wait. The variable $b$ stands for the larger term, and it can go first. This is the rule in general.

::: proof
Let $I$ be the given set of instances. A *Herbrand term* is a closed term that begins with one of the new symbols $f_j$. Choose a different variable $v_s$ for each Herbrand term $s$. For a closed term $t$, let $t^\circ$ be $t$ with each largest Herbrand term $s$ in it replaced by $v_s$. Do the same in all formulas of $I$. The result $I^\circ$ is valid too: in formulas without the sign $=$ validity depends only on which atoms are equal, by consequence (c) of @lem:focl-axioms, and equal atoms stay equal.

An instance in $I$ belongs to a sentence $A = Q_1 x_1 \dots Q_n x_n \, M$ in $\Gamma$ and to closed terms $t_i$ for the $x_i$ with $Q_i = \exists$. For $Q_j = \forall$ we write $s_j$ for the term $f_j(\dots)$ whose arguments are the $t_i$ with $i < j$. For $0 \leq k \leq n$ the *partial instance* of level $k$ is $Q_{k+1} x_{k+1} \dots Q_n x_n \, M$ with $t_i^\circ$ or $v_{s_i}$ for each $x_i$ with $i \leq k$. The level $n$ gives the formulas of $I^\circ$, and the level $0$ gives $A$.

We start with the valid sequent $I^\circ$, which has a derivation by @lem:focl-quantifier-free. As long as there is a partial instance of level $k \geq 1$, we go down by one level in one of them.

- If there is one with $Q_k = \exists$, take it, and use the rule for $\exists$ with the term $t_k^\circ$.
- Otherwise $Q_k = \forall$ for all partial instances of a level $k \geq 1$ that are left. Take one whose term $s_k$ has the largest number of symbols, and among these one with the largest $k$. Use the rule for $\forall$ with the eigenvariable $v_{s_k}$.

We must show that $v_{s}$ with $s = s_k$ is not free after the step. Suppose that it is free in a partial instance of level $k'$ of a sentence $A'$, with terms $t'_i$ and $s'_i$, either another one, or the new one of level $k' = k - 1$. There are two ways how $v_s$ can come in.

First, $s$ can be a part of $t'_i$ with $i \leq k'$ and $Q'_i = \exists$. For the new instance, $t_i$ is an argument of $s$, so $s$ is not a part of it. For another one, $Q'_{k'} = \forall$, so $i < k'$, and $t'_i$ is an argument of $s'_{k'}$. Then $s'_{k'}$ has more symbols than $s$, against our choice.

Second, $s$ can be equal to $s'_i$ with $i \leq k'$. Different positions have different symbols, so $A' = A$ and $i = k$, and the arguments are equal too. The new instance is excluded, since $i \leq k - 1$ there. For another one we have $k \leq k'$. All arguments of $s_k$ are arguments of $s'_{k'}$, so $s'_{k'}$ has at least as many symbols as $s$. By our choice $k' = k$. But then the two partial instances have the same terms at all places, and they are the same.

So each step is correct. The levels go down, and at the end all formulas are in $\Gamma$. Weakening adds the formulas of $\Gamma$ that are missing.
:::

With the sign $=$ the replacement of terms by variables can fail. For example, let $f$ be a new symbol. Then $c \neq d, f(c) = f(d)$ is an axiom, but $c \neq d, a = b$ is not. So a finite proof needs more work; see [@avigad2022, Section 7.5].

## The search has no computable bound

::: proposition prop:focl-no-bound (No computable bound on the terms) {lean="none: this undecidability result is not in Mathlib"}
There is no program that halts for each sentence $\exists \vec x \, A$ with $A$ free of quantifiers, and gives a number $N$ with this property: if $\exists \vec x \, A$ is valid, then finitely many closed instances of $A$ with terms of depth at most $N$ are valid together.
:::

::: proof
Suppose that there is such a program. Let $\varphi$ be a sentence of the finite language of @thm:henk-church. Compute a prenex form of $\varphi$ and its Herbrand normal form $\exists \vec x \, A$, and let the program give $N$. There are finitely many closed terms of depth at most $N$. By @lem:focl-quantifier-free, test whether all instances of $A$ with these terms are valid together. By @thm:focl-herbrand-general and the property of $N$, the answer is "yes" if and only if $\varphi$ is valid. So a program would decide which sentences of this language are valid, and @thm:henk-church excludes that.
:::

## Skolem functions

The Herbrand normal form is made for a sentence that we want to prove. For an axiom the same idea has the opposite direction. An axiom $\forall x \, \exists y \, R(x, y)$ promises an object $y$ for each $x$. We may give it a name $f(x)$ and use $\forall x \, R(x, f(x))$ instead. Now @thm:focl-herbrand applies, since the axiom is universal. But the new axiom says more than the old one. Can it prove more about $R$?

::: definition def:focl-skolemization (Skolemization)
Let $\exists y \, \varphi$ be a formula of a language $\mathcal{L}$ whose free variables are $\vec x$. A *Skolem function symbol* for it is a new function symbol $f_\varphi$ with the arguments $\vec x$. Its *Skolem axiom* is the sentence
$$ \forall \vec x \, \bigl( \exists y \, \varphi(\vec x, y) \to \varphi(\vec x, f_\varphi(\vec x)) \bigr). $$
Let $T$ be a theory in $\mathcal{L}$. Put $\mathcal{L}_0 = \mathcal{L}$, and let $\mathcal{L}_{i+1}$ be $\mathcal{L}_i$ with a Skolem function symbol for each formula $\exists y \, \varphi$ of $\mathcal{L}_i$ that has none yet. The **Skolemization** $T^S$ of $T$ is $T$ with the Skolem axioms of all these symbols, in the union of the languages $\mathcal{L}_i$.
:::

In F2 a Skolem function was a function on a structure (@def:lsk-skolem-function). Here $f_\varphi$ is a symbol, and an axiom says what it does. The languages $\mathcal{L}_i$ are needed because a formula with $f_\varphi$ can have existential quantifiers of its own. In $T^S$ each formula is equivalent to one without quantifiers: $\exists y \, \varphi$ is equivalent to $\varphi(\vec x, f_\varphi(\vec x))$, and one goes from the inside out. The price is a large language.

::: theorem thm:focl-skolem-conservative (Skolem functions are conservative) {lean="none: Mathlib has Skolem functions, but not this statement on theories"}
Let $T$ be a theory in $\mathcal{L}$.

1. The theory $T$ with one Skolem axiom is a conservative extension of $T$ (@def:hilp-conservative).
2. The theory $T^S$ is a conservative extension of $T$.

So each sentence of $\mathcal{L}$ that the larger theory proves is a theorem of $T$.
:::

::: proof
Let $\mathfrak{M}$ be a model of $T$. We make it a model of the larger theory and change neither the universe nor the symbols of $\mathcal{L}$.

For part 1, let $\exists y \, \varphi(\vec x, y)$ be the formula. For each tuple $\vec m$ of elements, choose for $f_\varphi(\vec m)$ an element $b$ such that $\varphi(\vec m, b)$ is true, if there is one, and any element otherwise. This is possible, since the universe is not empty. The Skolem axiom is true. For part 2 we do this for all new symbols of $\mathcal{L}_1$, then for those of $\mathcal{L}_2$, and so on. The axiom of choice makes all the choices.

Now let the larger theory prove a sentence $\psi$ of $\mathcal{L}$. By soundness (@thm:fnd-soundness) $\psi$ is true in the larger structure, and so it is true in $\mathfrak{M}$, since $\psi$ has no new symbol. This holds for each model $\mathfrak{M}$ of $T$. By completeness (@prop:henk-any-language) $T$ proves $\psi$.
:::

This proof goes through models. It shows that a proof of $\psi$ in $T$ exists, and it does not change a given proof into one. That is a different theorem, and in an important case we have it. For a prenex sentence $A$ let the *Skolem form* $A^S$ be $\neg ((\neg A)^H)$. It replaces each $\exists$-variable by a function of the $\forall$-variables before it, and it is a universal sentence. Let $T$ be a theory with prenex axioms, let $\psi$ be prenex, and let $=$ not occur. Suppose that the Skolem forms of the axioms prove $\psi$. Then a sequent of formulas $(\neg A)^H$ and $\psi$ is derivable, and by the steps from 1 to 3 in @thm:focl-herbrand-general there are instances for the Herbrand normal forms of all of them. @prop:focl-herbrand-finite makes a derivation of the formulas $\neg A$ and $\psi$, which is a proof of $\psi$ from $T$. All steps are finite operations on derivations.

::: pitfall pit:focl-skolem-schema (Axiom schemes do not grow)
In $T^S$ the axioms of $T$ stay as they were. If $T$ has a scheme, with one axiom for each formula of $\mathcal{L}$, then the formulas with Skolem symbols do not get axioms from the scheme. This makes a difference. ZF has the scheme of replacement. With replacement for formulas with Skolem symbols too, ZF proves the axiom of choice: for a set $u$ of nonempty sets, the symbol $f$ for $\exists y \, (y \in x)$ gives an element of each $x \in u$, and replacement makes the set of the pairs $(x, f(x))$. But by a theorem of Cohen ZF does not prove the axiom of choice, if ZF is consistent [@cohen1963]. So this larger theory is not conservative over ZF.
:::

::: check chk:focl-skolem
1. Give the Herbrand normal form of $\forall x \, \exists y \, \forall z \, \exists w \, R(x, y, z, w)$.
2. In the table for the drinker, exchange the two steps for all. Which step is then wrong?
3. The Skolem axiom for $\exists y \, \varphi$ is true in a structure in which $\exists y \, \varphi$ is false for all $\vec x$. Why?
4. Which part of @thm:focl-skolem-conservative has a proof here that changes derivations, and under which conditions?
:::
