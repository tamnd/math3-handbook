---
title: Separating types by a family of formulas
---

Chapter 4 tested quantifier elimination with common substructures. Types give a second test: a theory eliminates quantifiers when the quantifier-free formulas already tell all complete types apart. This section proves a general form of the test for any family of formulas, and Section 7.9 turns it into a method.

## The separation theorem

Let $T$ be an $\mathcal{L}$-theory and $n \geq 1$. Recall that $S_n(T)$ is the set of the types $\operatorname{tp}^{\mathfrak{M}}(b)$ with $\mathfrak{M} \models T$ and $b \in M^n$. Each $p \in S_n(T)$ contains each formula $\psi(x)$ with $T \models \forall x \, \psi$. We say that two formulas are *equivalent modulo* $T$ if $T \models \forall x \, (\varphi \leftrightarrow \psi)$.

::: theorem thm:mtyp-separation (Separation by types)
Let $T$ be an $\mathcal{L}$-theory, $n \geq 1$, and $\Delta$ a set of $\mathcal{L}$-formulas in $x = (x_1, \dots, x_n)$ with two properties.

1. $\Delta$ is closed under $\wedge$, $\vee$ and $\neg$ up to equivalence modulo $T$. That is, for $\delta, \delta' \in \Delta$ some members of $\Delta$ are equivalent modulo $T$ to $\delta \wedge \delta'$, to $\delta \vee \delta'$ and to $\neg \delta$.
2. $\Delta$ contains a formula $\bot_\Delta$ that holds in no model of $T$.

Assume that $p \cap \Delta = q \cap \Delta$ implies $p = q$, for all $p, q \in S_n(T)$. Then each $\mathcal{L}$-formula $\varphi(x)$ is equivalent modulo $T$ to a member of $\Delta$.
:::

::: proof
Fix $\varphi(x)$. Let $c = (c_1, \dots, c_n)$ be new constant symbols. For $p \in S_n(T)$ write $p_\Delta = p \cap \Delta$. If $\delta_1, \dots, \delta_k \in p_\Delta$, then the member of $\Delta$ that is equivalent to $\delta_1 \wedge \dots \wedge \delta_k$ is in $p$ too. So $p_\Delta$ is closed under conjunction up to equivalence.

*Claim 1.* For each $p \in S_n(T)$ with $\varphi \in p$ there is a $\delta_p \in p_\Delta$ with $T \models \forall x \, (\delta_p \to \varphi)$.

Suppose that no member of $p_\Delta$ has this property.

*Step 1, the new symbols.* The constants $c$.

*Step 2, the sentences.* Let $\Sigma = T \cup \{\delta(c) : \delta \in p_\Delta\} \cup \{\neg \varphi(c)\}$.

*Step 3, a finite part.* A finite part of $\Sigma$ lies in $T \cup \{\delta(c), \neg \varphi(c)\}$, where $\delta \in p_\Delta$ is equivalent to the conjunction of the finitely many members of $p_\Delta$ that occur.

*Step 4, a model of the finite part.* By assumption $T \not\models \forall x \, (\delta \to \varphi)$. So some model $\mathfrak{N}$ of $T$ has a tuple $b$ with $\delta(b)$ and $\neg \varphi(b)$. Give $c$ the value $b$.

By compactness $\Sigma$ has a model. Let $b$ be the value of $c$ in it, and $q$ the type of $b$, so $q \in S_n(T)$ and $q \supseteq p_\Delta$. Let $\delta \in q_\Delta$. If $\delta \notin p$, then $\neg \delta \in p$, and a member of $\Delta$ that is equivalent to $\neg \delta$ lies in $p_\Delta \subseteq q$. This is impossible, since $\delta \in q$. So $q_\Delta = p_\Delta$, and $q = p$ by the assumption of the theorem. But $\neg \varphi \in q$ and $\varphi \in p$, a contradiction.

*Claim 2.* There are finitely many types $p_1, \dots, p_k$ that contain $\varphi$ with $T \models \forall x \, (\varphi \to \delta_{p_1} \vee \dots \vee \delta_{p_k})$.

Suppose not.

*Step 1, the new symbols.* The constants $c$.

*Step 2, the sentences.* Let $\Sigma' = T \cup \{\varphi(c)\} \cup \{\neg \delta_p(c) : p \in S_n(T), \varphi \in p\}$.

*Step 3, a finite part.* A finite part lies in $T \cup \{\varphi(c), \neg \delta_{p_1}(c), \dots, \neg \delta_{p_k}(c)\}$ for some types $p_1, \dots, p_k$ that contain $\varphi$.

*Step 4, a model of the finite part.* By assumption $T \not\models \forall x \, (\varphi \to \delta_{p_1} \vee \dots \vee \delta_{p_k})$. A model of $T$ with a tuple that satisfies $\varphi$ and no $\delta_{p_i}$, with $c$ interpreted by this tuple, is a model of the finite part.

By compactness $\Sigma'$ has a model with a tuple $b$ for $c$. Its type $q$ contains $\varphi$, so $\delta_q$ is defined, and $\delta_q \in q$. But $\neg \delta_q(c) \in \Sigma'$, so $\neg \delta_q \in q$, a contradiction.

*The end.* Let $\delta \in \Delta$ be equivalent to $\delta_{p_1} \vee \dots \vee \delta_{p_k}$, and $\delta = \bot_\Delta$ if $k = 0$. By Claim 2, $T \models \forall x \, (\varphi \to \delta)$. By Claim 1 each $\delta_{p_i}$ implies $\varphi$ modulo $T$, so $T \models \forall x \, (\delta \to \varphi)$.
:::

The case $k = 0$ occurs when no model of $T$ has a solution of $\varphi$. This is why $\Delta$ must contain a false formula. The members of $\Delta$ that are equivalent to $\neg \bot_\Delta$ hold in all models of $T$.

The proof used the assumption on $\Delta$ only for types that contain $\varphi$ or $\neg \varphi$, and only to show that they agree on $\varphi$. So a sharper form holds for one formula.

*If $p \cap \Delta = q \cap \Delta$ implies that $\varphi \in p \Leftrightarrow \varphi \in q$, for all $p, q \in S_n(T)$, then $\varphi$ is equivalent modulo $T$ to a member of $\Delta$.*

Indeed, in Claim 1 the type $q$ with $q_\Delta = p_\Delta$ then contains $\varphi$, which is the contradiction we need.

Chapter 4 compares two models through a common substructure (@thm:qelm-separation). Here the comparison runs through complete types, and $\Delta$ need not consist of quantifier-free formulas.

## Elimination of quantifiers through types

For a tuple $b$ in a model of $T$, the *quantifier-free type* $\operatorname{qftp}(b)$ is the set of the quantifier-free formulas in $\operatorname{tp}(b)$.

::: corollary cor:mtyp-elimination (Quantifier-free types decide types)
Let $T$ be an $\mathcal{L}$-theory. Assume that for each $n \geq 1$, any two tuples of length $n$ in models of $T$ that have the same quantifier-free type also have the same type. Then each $\mathcal{L}$-formula $\varphi(x_1, \dots, x_n)$ with $n \geq 1$ is equivalent modulo $T$ to a quantifier-free formula $\theta(x_1, \dots, x_n)$. If in addition $\mathcal{L}$ has a constant symbol or $T$ is complete, then $T$ eliminates quantifiers.
:::

::: proof
Apply @thm:mtyp-separation with $\Delta$ the set of the quantifier-free formulas in $x$. It is closed under the connectives, and it contains $x_1 \neq x_1$. For two tuples $b$ and $b'$ the condition $\operatorname{tp}(b) \cap \Delta = \operatorname{tp}(b') \cap \Delta$ says that they have the same quantifier-free type.

A sentence $\sigma$ is also a formula in $x_1$. So it is equivalent modulo $T$ to some $\theta(x_1)$ without quantifiers. If $\mathcal{L}$ has a constant symbol $e$, then $T \models \sigma \leftrightarrow \theta(e)$, since $T \models \forall x_1 \, (\sigma \leftrightarrow \theta(x_1))$ and each structure is nonempty. If $T$ is complete, then $T \models \sigma$ or $T \models \neg \sigma$, and $\sigma$ is equivalent modulo $T$ to $\neg \bot$ or to $\bot$.
:::

Without constants and without completeness the last part can fail, by @ex:qelm-empty. The converse of the corollary holds too. If $T$ eliminates quantifiers, then each formula is equivalent to a member of $\operatorname{qftp}(b)$ or to the negation of one. So $\operatorname{qftp}(b)$ decides $\operatorname{tp}(b)$.

## Two equal types and two different ones

::: example ex:mtyp-square-root (The square roots of two)
Let $\mathcal{L}_{\mathrm{ring}}$ be the language of rings, and consider the fields $\mathbb{R}$ and $\mathbb{C}$ in it.

A quantifier-free formula $\theta(x)$ without parameters is a Boolean combination of equations $f(x) = 0$ with $f \in \mathbb{Z}[x]$. The polynomial $x^2 - 2$ is irreducible over $\mathbb{Q}$, so it is the minimal polynomial of $\sqrt{2}$ and of $-\sqrt{2}$. Hence $f(\sqrt{2}) = 0$ if and only if $x^2 - 2$ divides $f$ in $\mathbb{Q}[x]$, if and only if $f(-\sqrt{2}) = 0$. So in each of the two fields $\operatorname{qftp}(\sqrt{2}) = \operatorname{qftp}(-\sqrt{2})$.

*In $\mathbb{C}$ the types are equal.* The prime field $\mathbb{Q}$ consists of elements definable without parameters, so a type over $\emptyset$ fixes the type over $\mathbb{Q}$. By @prop:mtyp-prime-ideals both types over $\mathbb{Q}$ have the ideal $(x^2 - 2)$, so they are equal. This agrees with @cor:acfm-complete: the theory $\operatorname{ACF}_0$ eliminates quantifiers.

*In $\mathbb{R}$ the types differ.* The formula $\exists y \, (y \cdot y = x)$ holds at $\sqrt{2}$ and fails at $-\sqrt{2}$, since squares in $\mathbb{R}$ are not negative. So the quantifier-free type does not decide the type, and the theory of the field $\mathbb{R}$ in $\mathcal{L}_{\mathrm{ring}}$ does not eliminate quantifiers. The formula defines the order: $x \geq 0$. In $\mathcal{L}_{\mathrm{or}}$ the atomic formula $0 < x$ separates the two types, and the theory eliminates quantifiers by @thm:rcfm-tarski.
:::

@fig:mtyp-separation shows the formula that separates the two types in $\mathbb{R}$.

::: figure fig:mtyp-separation {fig=f8-mtyp-separation width=0.75}
The curve $y^2 = x$ in the real plane. Above the point $\sqrt{2}$ of the $x$-axis the curve has two points, so $\exists y \, (y \cdot y = x)$ holds there. Above $-\sqrt{2}$ it has none. The picture shows real points only; over $\mathbb{C}$ the curve lies above each point.
:::

::: check chk:mtyp-separation

1. In @thm:mtyp-separation, let $\Delta$ be the set of all $\mathcal{L}$-formulas in $x$. Is the assumption true? What does the theorem say then?
2. Where does the proof use the formula $\bot_\Delta$? Which formulas $\varphi$ are equivalent to it?
3. In the field $\mathbb{Q}$, which formula separates $\operatorname{tp}(2)$ from $\operatorname{tp}(3)$? Do they have the same quantifier-free type?
:::
