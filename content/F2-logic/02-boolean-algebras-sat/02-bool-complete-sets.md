---
title: Complete sets of connectives
---

The normal form theorem has a second reading. It starts from a table, not from a formula, and it builds a formula with only $\neg$, $\wedge$ and $\vee$. So these three connectives can express each table. This section makes the claim precise and asks which other sets of connectives can do the same.

## Boolean functions

::: definition def:bool-function (Boolean function)
A **Boolean function** of $n$ arguments is a function $f \colon \{0, 1\}^n \to \{0, 1\}$.
:::

::: lean def:bool-function
:::

Chapter 1 called these truth functions and counted them: there are $2^{2^n}$ of them (@prop:plf-truth-function-count). A formula $\varphi$ with $\operatorname{var}(\varphi) \subseteq \{p_1, \dots, p_n\}$ has the Boolean function $f_\varphi$, where $f_\varphi(a_1, \dots, a_n) = \overline{v}(\varphi)$ for the assignment with $v(p_i) = a_i$. Two such formulas are equivalent exactly when they have the same function.

A connective with $k$ places is given by a Boolean function of $k$ arguments, its table. The five connectives of Chapter 1 are of this kind, and $\bot$ is a connective with 0 places. A new example is NAND, written $p \uparrow q$, with value 0 only when both parts have value 1. In F1 it was $\neg(p \wedge q)$; here it is a connective of its own.

::: definition def:bool-complete-set (Functionally complete set)
A set $S$ of connectives is **functionally complete** if for each $n \geq 1$, each Boolean function of $n$ arguments is the function of a formula that uses only the connectives of $S$ and the variables $p_1, \dots, p_n$.
:::

::: lean def:bool-complete-set
:::

::: theorem thm:bool-functional-completeness (Functional completeness)
The set $\{\neg, \wedge, \vee\}$ is functionally complete.
:::

::: proof
Let $f$ be a Boolean function of $n \geq 1$ arguments. If $f$ takes the value 1 somewhere, the formula $\delta$ of the proof of @thm:bool-normal-form, built from the rows $a$ with $f(a) = 1$, has the function $f$, and it uses only $\neg$, $\wedge$ and $\vee$. If $f$ is constant 0, the formula $p_1 \wedge \neg p_1$ has the function $f$.
:::

::: lean thm:bool-functional-completeness
:::

## Other complete sets

A set $S$ is complete as soon as $\neg$, $\wedge$ and $\vee$ can be expressed with $S$, since we can then replace each of them in the formula of @thm:bool-functional-completeness. In F1 you did this for several sets (@exr:stmt-complete-sets, @exr:stmt-nand). With the laws of logic:

- $\{\neg, \wedge\}$ is complete, since $\psi \vee \chi \equiv \neg(\neg \psi \wedge \neg \chi)$, and in the same way $\{\neg, \vee\}$ is complete;
- $\{\to, \bot\}$ is complete, since $\neg \psi \equiv \psi \to \bot$ and $\psi \vee \chi \equiv \neg \psi \to \chi$, and then $\{\neg, \vee\}$ is available;
- $\{\uparrow\}$ is complete, since $\neg \psi \equiv \psi \uparrow \psi$ and $\psi \wedge \chi \equiv (\psi \uparrow \chi) \uparrow (\psi \uparrow \chi)$.

The last fact matters for hardware. A chip built from NAND gates of one kind can compute each Boolean function, as @fig:bool-nand-gates shows for $\neg$, $\wedge$ and $\vee$.

::: figure fig:bool-nand-gates {fig=f2-bool-nand-gates width=0.95}
Three circuits made of NAND gates. Left: one gate with both inputs equal to $p$ computes $\neg p$. Middle: a NAND of $p$ and $q$ followed by a gate that negates it computes $p \wedge q$. Right: two gates negate $p$ and $q$, and a third gate computes $\neg p \uparrow \neg q$, which is $p \vee q$.
:::

## Sets that are not complete

To prove that a set is not complete, find a property that each formula over the set has and that some Boolean function lacks. Then prove that each formula has the property by induction on formulas.

::: proposition prop:bool-monotone-incomplete (A set that is not complete)
Let $\varphi$ be a formula built from variables with only $\wedge$, $\vee$ and $\to$. Then $\overline{v}(\varphi) = 1$ for the assignment $v$ that gives 1 to each variable. So $\{\wedge, \vee, \to\}$ is not functionally complete.
:::

::: proof
By induction on $\varphi$. A variable $p$ has value $v(p) = 1$. If $\varphi = \psi \circ \chi$ with $\circ \in \{\wedge, \vee, \to\}$, the hypothesis gives value 1 to $\psi$ and $\chi$, and $1 \wedge 1$, $1 \vee 1$ and $1 \to 1$ all equal 1. So no formula over the set has the function $f(a) = 1 - a$ of $\neg p$.
:::

::: lean prop:bool-monotone-incomplete
:::

For the set $\{\wedge, \vee\}$ a second property holds. Order $\{0, 1\}^n$ coordinate by coordinate, so $a \leq b$ when $a_i \leq b_i$ for each $i$. A Boolean function $f$ is *monotone* when $a \leq b$ implies $f(a) \leq f(b)$. The functions of $\wedge$ and $\vee$ are monotone, and by induction each formula in $\wedge$ and $\vee$ has a monotone function. In fact each monotone function other than the two constants is the function of such a formula: in the proof of @thm:bool-functional-completeness, delete the negative literals from the conjunctions (@exr:bool-complete-sets).

Each set that fails to be complete fails for a reason of this kind. Post's criterion says that a set $S$ is complete exactly when it is not contained in any of five classes. They are the functions with $f(0, \dots, 0) = 0$, the functions with $f(1, \dots, 1) = 1$, the monotone functions, the functions with $f(1 - a_1, \dots, 1 - a_n) = 1 - f(a_1, \dots, a_n)$, and the functions of the form $c_0 + c_1 a_1 + \dots + c_n a_n$ modulo 2. We do not prove it. @prop:bool-monotone-incomplete is the second class, and @exr:bool-iff-incomplete uses the last class.

::: check chk:bool-complete-sets
1. Express $p \to q$ with $\uparrow$ only.
2. Is $\{\vee, \bot\}$ functionally complete? Use the assignment that gives 0 to each variable.
3. Is the function of $p \to q$ monotone?
:::
