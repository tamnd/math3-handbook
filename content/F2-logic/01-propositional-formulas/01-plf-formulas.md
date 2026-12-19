---
title: Formulas as objects
---

A formula of F1 such as $(p \wedge q) \Rightarrow \neg r$ was a pattern for statements: put statements in place of $p$, $q$ and $r$, and you get a statement. In this book a formula is a finite string of symbols, a thing that we can count, cut and compare, as we do with numbers. This section fixes the symbols and says which strings are formulas.

## The symbols

::: definition def:plf-propositional-variable (Propositional variables and symbols)
The **propositional variables** are the symbols $p_0, p_1, p_2, \dots$, one for each natural number. The other symbols are the constant $\bot$, the connectives $\neg$, $\wedge$, $\vee$, $\to$ and $\leftrightarrow$, and the two parentheses $($ and $)$. A *string* is a finite sequence of symbols.
:::

::: lean def:plf-propositional-variable
:::

We also write $p$, $q$ and $r$ for propositional variables. Each variable is one symbol: $p_{12}$ is one symbol and not three. The constant $\bot$, read "falsum", stands for a fixed false statement. The connective $\to$ is the "if ... then" of F1, which F1 wrote as $\Rightarrow$; the reason for the new arrow comes below. A string has a length, the number of its symbols, and two strings are equal when they have the same length and the same symbol at each place. The string $\sigma\tau$ is $\sigma$ followed by $\tau$, and $\sigma$ is an *initial segment* of $\sigma\tau$; it is a proper initial segment when $\tau$ is not empty.

The set of variables is countable (F1, Section 10.3). Some later chapters need more variables, and every result of this chapter holds for any set of variables, with the same proofs.

## Formulas

A formula is a string that we can build from variables and $\bot$ by the connectives, one step at a time. A list of the steps is a certificate that the string is a formula.

::: definition def:plf-formula (Formula)
A *construction sequence* is a finite sequence of strings $\sigma_1, \dots, \sigma_n$ in which each $\sigma_k$ is of one of these forms:

1. a propositional variable, or $\bot$;
2. $\neg \sigma_i$ for some $i < k$;
3. $(\sigma_i \wedge \sigma_j)$, $(\sigma_i \vee \sigma_j)$, $(\sigma_i \to \sigma_j)$ or $(\sigma_i \leftrightarrow \sigma_j)$ for some $i, j < k$.

A string is a **propositional formula**, or a formula, when it is the last string of some construction sequence. The formulas of form 1 are *atomic*.
:::

::: lean def:plf-formula
:::

The binary connectives come with a pair of parentheses, and $\neg$ comes with none. We write $\circ$ for any of the four binary connectives, so that form 3 is $(\sigma_i \circ \sigma_j)$.

::: example ex:plf-construction (A construction sequence)
The string $((p \wedge q) \to \neg r)$ of @fig:plf-opening is a formula, because of the construction sequence
$$ p, \quad q, \quad (p \wedge q), \quad r, \quad \neg r, \quad ((p \wedge q) \to \neg r) . $$
Each string is a variable, or it is made from strings earlier in the list. The sequence is not unique: $r, \neg r, p, q, (p \wedge q), ((p \wedge q) \to \neg r)$ also works, and so does any sequence with extra strings in it.
:::

Each string in a construction sequence is a formula, since the part of the sequence up to that string is again a construction sequence. This gives the first fact about the form of a formula.

::: lemma lem:plf-forms (The four forms)
Each formula $\varphi$ is a variable, or $\bot$, or $\neg \psi$ for a formula $\psi$, or $(\psi \circ \chi)$ for formulas $\psi$ and $\chi$ and a binary connective $\circ$. In the last two cases $\psi$ and $\chi$ are shorter than $\varphi$.
:::

::: proof
Take a construction sequence that ends with $\varphi$. The last string is of form 1, 2 or 3 of @def:plf-formula. In case 2 it is $\neg \sigma_i$, and $\sigma_i$ is a formula because $\sigma_1, \dots, \sigma_i$ is a construction sequence. Case 3 is the same with two strings. The string $\neg \psi$ has one symbol more than $\psi$, and $(\psi \circ \chi)$ has three symbols more than $\psi$ and $\chi$ together.
:::

::: lean lem:plf-forms
:::

The converse holds too: a variable and $\bot$ are formulas, and if $\psi$ and $\chi$ are formulas, then so are $\neg \psi$ and $(\psi \circ \chi)$. Join a construction sequence for $\psi$ to one for $\chi$, and add the new string at the end. So the formulas are the strings that the three rules produce. In other words, the set of formulas is the smallest set of strings that contains the atomic formulas and is closed under the rules (@exr:plf-smallest-set).

The lemma also shows that a string is not a formula. The string $(p)$ starts with a parenthesis, so it would be $(\psi \circ \chi)$, but it has no binary connective. The string $p \wedge q$ has more than one symbol and starts with a variable, so it has none of the four forms.

::: example ex:plf-not-formulas (Strings that are not formulas)
None of these strings is a formula: $\neg$, $p q$, $(p \wedge q$, $(p \wedge q \vee r)$, $(\neg p)$, $)p($. For $(p \wedge q \vee r)$: if it were $(\psi \circ \chi)$, the connective $\circ$ would be $\wedge$ or $\vee$. With $\circ = \wedge$ we get $\chi = q \vee r$, and with $\circ = \vee$ we get $\psi = p \wedge q$. Neither of these is a formula, by the argument above.
:::

The parentheses make the strings long. When we write about formulas, we leave out the outermost pair, and we write $p \wedge q$ for $(p \wedge q)$ and $(p \wedge q) \to \neg r$ for $((p \wedge q) \to \neg r)$. We leave out no other parentheses. This is a convention about how we write, and the formulas themselves keep all their parentheses. When the count of symbols matters, we write the formula in full.

## Object language and metalanguage

This book uses two languages at once, and it helps to keep them apart. The formulas are strings of the *object language*, the language that we study. The statements that we prove about formulas are in the *metalanguage*, which is English with the mathematics of F1. "$(p \to q)$ is a formula" is a statement of the metalanguage about a string of the object language. @fig:plf-object-meta shows the two layers.

::: figure fig:plf-object-meta {fig=f2-plf-object-meta width=0.95}
The two layers. Below: formulas, strings of the object language. Above: statements about formulas, in the metalanguage. The double arrow $\Rightarrow$ of F1 stands only in the upper layer, between statements; inside a formula the arrow is $\to$.
:::

This is the reason for the two arrows. Inside a formula we write $\to$, a symbol of the object language. Between statements of the metalanguage we write $\Rightarrow$ and $\Leftrightarrow$, as in F1, and we reason with them by the rules of F1. So "$\varphi$ is a tautology $\Rightarrow$ $\neg \varphi$ is not satisfiable" is a statement about formulas, and $(p \to \neg \neg p)$ is a formula.

The Greek letters $\varphi$, $\psi$ and $\chi$ are names in the metalanguage for formulas, and $\Gamma$ and $\Delta$ are names for sets of formulas. They are not symbols of the object language. When we write $(\varphi \wedge \psi)$, we mean the string that consists of a left parenthesis, the string $\varphi$, the symbol $\wedge$, the string $\psi$ and a right parenthesis. A letter such as $p$ in a displayed formula is a variable of the object language.

The split is not a matter of taste. In Chapter 11 a formula of arithmetic says something about formulas, through a coding of strings by numbers. Without a clear line between what a formula says and what we say about it, the argument of Gödel cannot even be stated.

In Lean, and in F4, formulas form an inductive type, so a formula is a tree from the start. We work with strings because a proof checker and a reader both read text, and the step from text to tree is where the work is.

::: check chk:plf-formulas
1. Write a construction sequence for $(\neg (p \vee q) \leftrightarrow (\neg p \wedge \neg q))$.
2. Which of these strings are formulas: $\neg \neg p$, $(\neg p)$, $(p \to (q \to p))$, $((p \vee q)$?
3. Is "$(p \to q)$ is a formula" a formula, or a statement of the metalanguage?
:::
