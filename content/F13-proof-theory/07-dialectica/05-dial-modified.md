---
title: Functionals as evidence
---

A realizer in the sense of Kleene is a number, and any number can be put into any program. The program for "if $A$, then $B$" may see an input that is no evidence for $A$, and then it may run forever. Can we have evidence that is safe by its form? F7 has the tool: types. A term of type $\mathbb{N} \to \mathbb{N}$ can be applied only to numbers, and each computation in System T ends (@thm:indt-system-t-sn). So we let the evidence be terms of System T. For this the theory must be able to speak about functions, about functions of functions, and so on.

## Arithmetic in all finite types

The types and terms are those of System T (@def:indt-system-t). A type is $\mathbb{N}$ or $\sigma \to \tau$, and the terms are built from variables with $0$, $S$, the recursors $R_\sigma$, application and $\lambda$. The *level* of $\mathbb{N}$ is 0, and the level of $\sigma \to \tau$ is the larger of the level of $\tau$ and one more than the level of $\sigma$. So functions on numbers have level 1, and an object that takes such a function as an argument has level 2 or more (@fig:dial-types).

::: figure fig:dial-types {fig=f13-dial-types width=0.95}
Types as trees. The right branch leads to the value, the left branch to the argument. The level of a type is the largest number of left branches on a way from the root to a leaf. Below each tree stands an object of this chapter that has the type.
:::

Two terms are *convertible* if one goes to the other by β-steps, η-steps $\lambda x . \, t x \to t$ (with $x$ not free in $t$) and the steps of the recursor, forwards or backwards, at any place inside the term.

::: definition def:dial-ha-omega (Heyting arithmetic in all finite types) {lean="none: Mathlib has no intuitionistic arithmetic"}
The theory $\mathsf{HA}^\omega$ has a list of variables for each type and the terms of System T. Its atomic formulas are $\bot$ and the equations $s = t$ between terms of type $\mathbb{N}$. The formulas are built with $\wedge$, $\vee$, $\rightarrow$ and with the quantifiers $\forall x^\sigma$ and $\exists x^\sigma$ for each type $\sigma$. The rules and axioms are those of @def:dial-heyting-arithmetic with these changes.

1. The rules for the quantifiers hold for each type. In $\forall$E and $\exists$I the term must have the type of the variable.
2. The rules for equality and induction concern terms and variables of type $\mathbb{N}$.
3. Formulas that differ only by convertible terms count as the same formula. This takes the place of the defining equations.
:::

Each primitive recursive function is given by a term of System T, with the recursor $R_{\mathbb{N}}$, and its defining equations then hold by conversion. So we can read each formula of $\mathsf{HA}$ as a formula of $\mathsf{HA}^\omega$, and each theorem of $\mathsf{HA}$ is one of $\mathsf{HA}^\omega$. We write $s + t$, $s \le t$ and so on also for the terms. All sentences of $\mathsf{HA}^\omega$ have a meaning in the *standard model*, in which $\sigma \to \tau$ is the set of all functions from $\sigma$ to $\tau$. The theorems are true there.

An equation between functions is not a formula. We can write $\forall x^{\mathbb{N}} \, (f x = g x)$ instead. But $\mathsf{HA}^\omega$ does not say that equal functions give equal results: the *axiom of extensionality*
$$ \forall F^{(\mathbb{N} \to \mathbb{N}) \to \mathbb{N}} \; \forall f, g \; \bigl( \forall x^{\mathbb{N}} \, (f x = g x) \rightarrow F f = F g \bigr) $$ {#eq:dial-extensionality}
is not among the axioms. This looks like a strange gap. In @sec:dial-soundness we will see why it must be there.

## Lists of terms and definitions by cases

From now on a letter such as $u$ can stand for a finite list of variables $u_1, \dots, u_k$ of any types, also for the empty list. Then $\forall u$ is a list of quantifiers. If $t$ is a list $t_1, \dots, t_m$, then $t u$ is the list of the terms $t_i u_1 \cdots u_k$. For each type $\sigma$ there is a closed term $0^\sigma$, the function with the constant value 0. We use it where a value does not matter.

::: lemma lem:dial-lists (Cases and recursion for lists) {lean="none: Mathlib has no System T"}
1. For each list of types there is a term $\operatorname{if}(z, a, b)$, where $z$ is of type $\mathbb{N}$ and $a$, $b$ are lists of these types, such that $\operatorname{if}(0, a, b)$ is convertible to $a$ and $\operatorname{if}(S z, a, b)$ to $b$.
2. For lists $a$ and $g$ of suitable types there is a list of terms $r(z)$ such that $r(0)$ is convertible to $a$ and $r(S z)$ to $g z \, r(z)$.
:::

::: proof
*Part 1.* For one type $\sigma$ take $R_\sigma \, a \, (\lambda k . \lambda r . \, b) \, z$. For a list do this for each entry.

*Part 2.* If the list has one entry, take $R_\sigma \, a \, g \, z$. In general the entry $r_i(S z)$ may need all entries of $r(z)$. We pack the list into one function. Each type $\sigma_i$ has the form $\rho_{i} \to \mathbb{N}$ with a list $\rho_i$ of types of arguments. A list $b_1, \dots, b_k$ of these types is packed as the function
$$ \lambda j \, w_1 \cdots w_k . \, (b_1 w_1 \text{ if } j = 1, \ b_2 w_2 \text{ if } j = 2, \ \dots) , $$
where each $w_i$ is a list of variables with the types $\rho_i$. Its value is a number, so part 1 for the type $\mathbb{N}$ provides the cases. From a packed list $h$ we get the entry $i$ back as $\lambda w_i . \, h \, \underline{i} \, 0 \cdots w_i \cdots 0$. If $h$ is the packed list $b$, this is convertible to $\lambda w_i . \, b_i w_i$, and by η-steps to $b_i$. Now use the recursor for the one type of packed lists: unpack, apply $g$, and pack again.
:::

A formula $P$ without quantifiers and without $\vee$ has a *characteristic term* $\chi_P$ of type $\mathbb{N}$, as in @lem:hilp-indicator: its value is 1 if $P$ holds and 0 if not. So $\operatorname{if}(\chi_P, a, b)$ is $a$ if $P$ is false, and $b$ if $P$ is true. In $\mathsf{HA}^\omega$ we will use "without quantifiers" only for formulas that also have no $\vee$. This is no loss, since $P \vee Q$ is equivalent to $\neg P \rightarrow Q$ for such $P$ and $Q$.

## Modified realizability

::: definition def:dial-modified-realizability (Modified realizability) {lean="none: Mathlib has no intuitionistic arithmetic"}
For each formula $A$ of $\mathsf{HA}^\omega$ and a list of terms $t$ of types that depend on $A$ only, the formula "$t$ **modified realizes** $A$", in signs $t \mathrel{\mathbf{mr}} A$, is given as follows. This is **modified realizability**.

1. For an atomic formula $A$ the list is empty, and the formula is $A$ itself.
2. $s, t \mathrel{\mathbf{mr}} (A \wedge B)$ is $(s \mathrel{\mathbf{mr}} A) \wedge (t \mathrel{\mathbf{mr}} B)$.
3. $z, s, t \mathrel{\mathbf{mr}} (A \vee B)$ is $(z = 0 \rightarrow s \mathrel{\mathbf{mr}} A) \wedge (\neg \, z = 0 \rightarrow t \mathrel{\mathbf{mr}} B)$.
4. $t \mathrel{\mathbf{mr}} (A \rightarrow B)$ is $\forall u \, (u \mathrel{\mathbf{mr}} A \rightarrow t u \mathrel{\mathbf{mr}} B)$.
5. $t \mathrel{\mathbf{mr}} \forall x \, A(x)$ is $\forall x \, (t x \mathrel{\mathbf{mr}} A(x))$.
6. $s, t \mathrel{\mathbf{mr}} \exists x \, A(x)$ is $t \mathrel{\mathbf{mr}} A(s)$.
:::

Compare clause 4 with the clause of Kleene. There an input is any number, and the output must be defined only if the input is evidence. Here an input has the right type, and $t u$ always has a value. But it is good evidence for $B$ only if $u$ is good evidence for $A$. The formula $t \mathrel{\mathbf{mr}} A$ contains neither $\vee$ nor $\exists$. We call such formulas *$\exists$-free*. For an $\exists$-free formula $A$ the list is empty and $\mathrel{\mathbf{mr}} A$ is $A$ itself, as you see from the clauses.

::: example ex:dial-even-modified (Even or odd with types)
A modified realizer of $E$ in @eq:dial-even is a list of three functions $z, h, k$ of type $\mathbb{N} \to \mathbb{N}$ with
$$ \forall x \, \bigl( (z x = 0 \rightarrow x = 2 \cdot h x) \wedge (\neg \, z x = 0 \rightarrow x = 2 \cdot k x + 1) \bigr) . $$
Take the terms for $\operatorname{rem}$, $\operatorname{half}$ and $\operatorname{half}$. For $x = 7$ they have the values 1, 3 and 3. The value of $h$ is not used for odd $x$, but it must exist, since each term has a value.
:::

Two principles that go beyond $\mathsf{HA}^\omega$ get realizers for free. The *axiom of choice* and the *independence of $\exists$-free premises* are the schemes
$$ \mathsf{AC}: \ \forall x \, \exists y \, A(x, y) \rightarrow \exists Y \, \forall x \, A(x, Y x) , \qquad \mathsf{IP}_{\mathrm{ef}}: \ (B \rightarrow \exists y \, A(y)) \rightarrow \exists y \, (B \rightarrow A(y)) , $$ {#eq:dial-choice}
with $x$ and $y$ of any types, $B$ without $\exists$ and $\vee$, and $y$ not free in $B$.

::: theorem thm:dial-modified (Modified realizability is sound) {lean="none: Mathlib has no intuitionistic arithmetic"}
If $\mathsf{HA}^\omega$ with $\mathsf{AC}$ and $\mathsf{IP}_{\mathrm{ef}}$ proves $A$, then there is a list $t$ of terms of System T, with no free variables except those of $A$, such that $\mathsf{HA}^\omega$ proves $t \mathrel{\mathbf{mr}} A$.
:::

::: proof
We show more. *If $A_1, \dots, A_m \vdash B$ in the larger theory, then there are terms $t(\vec{u})$ such that $\mathsf{HA}^\omega$ proves $t(\vec{u}) \mathrel{\mathbf{mr}} B$ from the assumptions $u_1 \mathrel{\mathbf{mr}} A_1, \dots, u_m \mathrel{\mathbf{mr}} A_m$.* If the terms for a premise have free variables that do not occur in the conclusion, we put $0^\sigma$ for them.

The terms are those of the proof of @thm:dial-realizability, written with types. For the assumption $A_i$ take $u_i$. For $\wedge$ join two lists or take a part. For $\vee$-introduction take $0, t, 0^\sigma$ or $1, 0^\sigma, t$. For $\vee$-elimination let $z, a, b$ belong to $A \vee B$, and let $t_1(v)$ and $t_2(w)$ belong to the two derivations of $C$. Take $\operatorname{if}(z, t_1(a), t_2(b))$. In $\mathsf{HA}^\omega$ we have $z = 0$ or $z = S(z')$ for some $z'$. In both cases @lem:dial-lists and the clause for $\vee$ show that this list realizes $C$. For $\rightarrow$ take $\lambda v . \, t_1(v)$ and the application $t_1 t_2$. For $\forall$ take $\lambda x . \, t$ and the application $t s$. For $\exists$-introduction take $s, t$, and for $\exists$-elimination put the two parts into $t_1$. For the rule of $\bot$ the assumptions of the claim lead to $\bot$ in $\mathsf{HA}^\omega$, so $0^\sigma$ realizes the conclusion. For the rules of equality take the empty list and $t_2$. Here the rule for equality of $\mathsf{HA}^\omega$ leads from $t_2 \mathrel{\mathbf{mr}} A(s)$ to $t_2 \mathrel{\mathbf{mr}} A(s')$. Convertible terms in a formula lead to convertible terms in the claim. The axioms about $S$ are $\exists$-free, and so they realize themselves with the empty list.

*Induction.* Let $a$ belong to $A(0)$ and $t_2(x, v)$ to the derivation of $A(S(x))$ from $A(x)$. By part 2 of @lem:dial-lists there is a list $r(x)$ with $r(0) = a$ and $r(S x) = t_2(x, r(x))$. The rule of induction for the formula $r(x) \mathrel{\mathbf{mr}} A(x)$ gives $r(s) \mathrel{\mathbf{mr}} A(s)$.

*The two principles.* A realizer of $\forall x \, \exists y \, A(x, y)$ is a list $Y, T$ with $\forall x \, (T x \mathrel{\mathbf{mr}} A(x, Y x))$. This is, sign for sign, what it means that $Y, T$ realizes $\exists Y \, \forall x \, A(x, Y x)$. So the identity realizes $\mathsf{AC}$. For $\mathsf{IP}_{\mathrm{ef}}$ the list for $B$ is empty. A realizer of the premise is a list $s, t$ with $B \rightarrow t \mathrel{\mathbf{mr}} A(s)$, and this also says that $s, t$ realizes the conclusion.
:::

In set theory the axiom of choice claims that a function exists, and gives no rule for it. Here evidence for "for all $x$ there is a $y$" *is* already a function, so nothing is left to choose.

What about classical proofs? For $\mathsf{PA}$ we need a reading of $\neg \neg \exists y \, P(y)$ that keeps the witness. Modified realizability cannot do this. The formula $\neg A$ always has the empty list as its evidence, so a witness inside is lost, as with Kleene. And Markov's principle has no modified realizer (@exr:dial-markov-modified). The next section repairs this with a second list of terms.

::: check chk:dial-modified
1. Which types do the terms in a modified realizer of $\forall x^{\mathbb{N}} \, \exists y^{\mathbb{N}} \, A(x, y) \rightarrow \exists z^{\mathbb{N}} \, B(z)$ have, if $A$ and $B$ are equations?
2. What is the level of the type $((\mathbb{N} \to \mathbb{N}) \to \mathbb{N}) \to \mathbb{N}$? Draw its tree.
3. Why does a term that modified realizes a formula always have a value, while a realizer of Kleene may run forever on some inputs?
:::
