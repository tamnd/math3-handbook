---
title: Elementary substructures
---

Isomorphic structures satisfy the same formulas (@thm:fol-isomorphism-invariance). This section studies weaker ways for two structures to agree. Two structures may satisfy the same sentences, and a substructure may satisfy the same formulas as the larger structure, with its own elements as values of the variables. These relations are the tools of @sec:lsk-downward and @sec:lsk-upward.

## Elementary equivalence

::: definition def:lsk-elementary-equivalence (Elementary equivalence)
Two $\mathcal{L}$-structures $\mathfrak{A}$ and $\mathfrak{B}$ are **elementarily equivalent**, written $\mathfrak{A} \equiv \mathfrak{B}$, when they satisfy the same sentences of $\mathcal{L}$, that is, when $\operatorname{Th}(\mathfrak{A}) = \operatorname{Th}(\mathfrak{B})$.
:::

::: lean def:lsk-elementary-equivalence
:::

By @thm:fol-isomorphism-invariance, isomorphic structures are elementarily equivalent. The converse fails. The structure $\mathfrak{M}$ of @prop:lsk-nonstandard-n is a model of $\operatorname{Th}(\mathfrak{N})$, so $\operatorname{Th}(\mathfrak{N}) \subseteq \operatorname{Th}(\mathfrak{M})$. For each sentence $\sigma$, one of $\sigma$ and $\neg \sigma$ lies in $\operatorname{Th}(\mathfrak{N})$, and $\mathfrak{M}$ does not satisfy both. So $\operatorname{Th}(\mathfrak{M}) = \operatorname{Th}(\mathfrak{N})$ and $\mathfrak{M} \equiv \mathfrak{N}$, but $\mathfrak{M} \not\cong \mathfrak{N}$. The same argument shows that the models of $\operatorname{Th}(\mathfrak{A})$ are exactly the structures elementarily equivalent to $\mathfrak{A}$.

## Elementary substructures

A substructure satisfies the same formulas with no quantifiers as the larger structure (@prop:fol-substructure-qf). With quantifiers this can fail. Let $\mathfrak{A} = (\mathbb{N}, <)$ and $\mathfrak{B} = (\mathbb{Z}, <)$. Then $\mathfrak{A} \subseteq \mathfrak{B}$. The formula $\exists y \, (y < x)$ is false in $\mathfrak{A}$ at $0$, and true in $\mathfrak{B}$ at $0$, with the witness $-1$ outside $\mathbb{N}$.

::: definition def:lsk-elementary-substructure (Elementary substructure)
Let $\mathfrak{A} \subseteq \mathfrak{B}$. Then $\mathfrak{A}$ is an **elementary substructure** of $\mathfrak{B}$, written $\mathfrak{A} \preccurlyeq \mathfrak{B}$, when for each formula $\varphi(x_1, \dots, x_n)$ and all $a_1, \dots, a_n \in A$,
$$ \mathfrak{A} \models \varphi[a_1, \dots, a_n] \quad \text{if and only if} \quad \mathfrak{B} \models \varphi[a_1, \dots, a_n] . $$
We also say that $\mathfrak{B}$ is an *elementary extension* of $\mathfrak{A}$.
:::

::: lean def:lsk-elementary-substructure
:::

The case $n = 0$ shows that $\mathfrak{A} \preccurlyeq \mathfrak{B}$ implies $\mathfrak{A} \equiv \mathfrak{B}$. The converse fails: @exr:lsk-shifted-n gives a substructure that is isomorphic to the larger structure, and so elementarily equivalent to it, but is not an elementary substructure. The relation behaves well along chains.

::: proposition prop:lsk-elementary-chain (Chains of elementary substructures)
Let $\mathfrak{A}$, $\mathfrak{B}$ and $\mathfrak{C}$ be $\mathcal{L}$-structures.

1. If $\mathfrak{A} \preccurlyeq \mathfrak{B}$ and $\mathfrak{B} \preccurlyeq \mathfrak{C}$, then $\mathfrak{A} \preccurlyeq \mathfrak{C}$.
2. If $\mathfrak{A} \preccurlyeq \mathfrak{C}$, $\mathfrak{B} \preccurlyeq \mathfrak{C}$ and $\mathfrak{A} \subseteq \mathfrak{B}$, then $\mathfrak{A} \preccurlyeq \mathfrak{B}$.
:::

::: proof
Let $\varphi(x_1, \dots, x_n)$ be a formula and $a_1, \dots, a_n \in A$, and write $\vec{a}$ for the list. @fig:lsk-elementary-chain shows the situation. For part 1, $\mathfrak{A} \models \varphi[\vec{a}]$ if and only if $\mathfrak{B} \models \varphi[\vec{a}]$, since $\mathfrak{A} \preccurlyeq \mathfrak{B}$, and this holds if and only if $\mathfrak{C} \models \varphi[\vec{a}]$, since $\vec{a}$ lies in $B$ and $\mathfrak{B} \preccurlyeq \mathfrak{C}$. For part 2, both $\mathfrak{A} \models \varphi[\vec{a}]$ and $\mathfrak{B} \models \varphi[\vec{a}]$ hold if and only if $\mathfrak{C} \models \varphi[\vec{a}]$. Also $\mathfrak{A} \subseteq \mathfrak{B}$ is given.
:::

::: figure fig:lsk-elementary-chain {fig=f2-lsk-elementary-chain width=0.9}
A chain $\mathfrak{A} \preccurlyeq \mathfrak{B} \preccurlyeq \mathfrak{C}$ as nested universes. A formula $\varphi(x)$ with a value $a \in A$ has the same truth value in all three structures. A formula with a value $b \in B \setminus A$ has the same truth value in $\mathfrak{B}$ and $\mathfrak{C}$, and $\mathfrak{A}$ cannot evaluate it at $b$.
:::

## The Tarski-Vaught test

The definition of $\mathfrak{A} \preccurlyeq \mathfrak{B}$ asks about truth in $\mathfrak{A}$. The next test asks only about truth in $\mathfrak{B}$. So it applies to a subset $A$ of $B$ before we know anything about the structure on $A$.

::: theorem thm:lsk-tarski-vaught (Tarski-Vaught test)
Let $\mathfrak{A} \subseteq \mathfrak{B}$. Then $\mathfrak{A} \preccurlyeq \mathfrak{B}$ if and only if, for each formula $\varphi(x_1, \dots, x_n, y)$ and all $a_1, \dots, a_n \in A$: if $\mathfrak{B} \models \exists y \, \varphi[a_1, \dots, a_n]$, then $\mathfrak{B} \models \varphi[a_1, \dots, a_n, b]$ for some $b \in A$.
:::

We call the condition of @thm:lsk-tarski-vaught the **Tarski-Vaught test**. @fig:lsk-tarski-vaught shows it.

::: proof
Let $\mathfrak{A} \preccurlyeq \mathfrak{B}$ and $\mathfrak{B} \models \exists y \, \varphi[\vec{a}]$. Then $\mathfrak{A} \models \exists y \, \varphi[\vec{a}]$, so $\mathfrak{A} \models \varphi[\vec{a}, b]$ for some $b \in A$, and $\mathfrak{B} \models \varphi[\vec{a}, b]$ since $\mathfrak{A} \preccurlyeq \mathfrak{B}$.

Conversely, let the test hold. We show by induction on the number of connectives and quantifiers in $\varphi$ that $\mathfrak{A} \models \varphi[\vec{a}]$ if and only if $\mathfrak{B} \models \varphi[\vec{a}]$, for all $\vec{a}$ in $A$. For atomic $\varphi$ this is @prop:fol-substructure-qf. The cases of the connectives follow from the clauses of @def:fol-satisfaction and the hypothesis of the induction. Let $\varphi$ be $\exists y \, \psi(\vec{x}, y)$. If $\mathfrak{A} \models \varphi[\vec{a}]$, then $\mathfrak{A} \models \psi[\vec{a}, b]$ for some $b \in A$, so $\mathfrak{B} \models \psi[\vec{a}, b]$ by the hypothesis of the induction, and $\mathfrak{B} \models \varphi[\vec{a}]$. If $\mathfrak{B} \models \varphi[\vec{a}]$, then the test gives $b \in A$ with $\mathfrak{B} \models \psi[\vec{a}, b]$. By the hypothesis of the induction $\mathfrak{A} \models \psi[\vec{a}, b]$, so $\mathfrak{A} \models \varphi[\vec{a}]$. Let $\varphi$ be $\forall y \, \psi(\vec{x}, y)$. Then $\mathfrak{B} \models \varphi[\vec{a}]$ fails if and only if $\mathfrak{B} \models \exists y \, \neg \psi[\vec{a}]$. By the test applied to $\neg \psi$, this holds if and only if $\mathfrak{B} \models \neg \psi[\vec{a}, b]$ for some $b \in A$. By the hypothesis of the induction, this holds if and only if $\mathfrak{A} \models \neg \psi[\vec{a}, b]$ for some $b \in A$, that is, if and only if $\mathfrak{A} \models \varphi[\vec{a}]$ fails.
:::

::: lean thm:lsk-tarski-vaught
:::

::: figure fig:lsk-tarski-vaught {fig=f2-lsk-tarski-vaught width=0.9}
The Tarski-Vaught test. The universe $A$ is a part of $B$. For parameters $\vec{a}$ in $A$, the formula $\varphi(\vec{a}, y)$ has witnesses in $B$ (dots). The test asks that at least one of them lie in $A$, as the filled dot does. If all witnesses lie outside $A$, as for the formula $\exists y \, (y < x)$ at $0$ in $\mathbb{N} \subseteq \mathbb{Z}$, then $\mathfrak{A}$ is not an elementary substructure.
:::

::: example ex:lsk-q-in-r (The rationals in the reals)
Let $\mathfrak{A} = (\mathbb{Q}, <)$ and $\mathfrak{B} = (\mathbb{R}, <)$. We show $\mathfrak{A} \preccurlyeq \mathfrak{B}$ with the test. Let $a_1 < \dots < a_n$ be rationals, and let $\mathfrak{B} \models \varphi[a_1, \dots, a_n, b]$ for a real $b$. If $b$ is one of the $a_k$, it lies in $\mathbb{Q}$. Otherwise $b$ lies in one of the open intervals into which $a_1, \dots, a_n$ cut the line. Choose a rational $q$ in the same interval. Let $h \colon \mathbb{R} \to \mathbb{R}$ be the identity outside this interval, and on the interval let $h$ be linear on each side of $b$, with $h(b) = q$ and the same end points. For the first and the last interval, $h$ is a translation on the unbounded side of $b$. Then $h$ is an increasing bijection, so an isomorphism from $\mathfrak{B}$ to $\mathfrak{B}$, and $h(a_k) = a_k$. By @thm:fol-isomorphism-invariance, $\mathfrak{B} \models \varphi[a_1, \dots, a_n, q]$. So the test holds, with the witness $q \in \mathbb{Q}$.
:::

## Elementary embeddings

::: definition def:lsk-elementary-embedding (Elementary embedding)
Let $\mathfrak{A}$ and $\mathfrak{B}$ be $\mathcal{L}$-structures. An **elementary embedding** of $\mathfrak{A}$ into $\mathfrak{B}$ is a function $h \colon A \to B$ such that for each formula $\varphi(x_1, \dots, x_n)$ and all $a_1, \dots, a_n \in A$,
$$ \mathfrak{A} \models \varphi[a_1, \dots, a_n] \quad \text{if and only if} \quad \mathfrak{B} \models \varphi[h(a_1), \dots, h(a_n)] . $$
:::

::: lean def:lsk-elementary-embedding
:::

An elementary embedding is injective: apply the definition to $x_1 = x_2$. With the atomic formulas $c = x_1$, $f(x_1, \dots, x_n) = x_{n + 1}$ and $R(x_1, \dots, x_n)$, it follows that the image $h[A]$ is the universe of a substructure of $\mathfrak{B}$ and that $h$ is an isomorphism from $\mathfrak{A}$ onto it. The image is an elementary substructure of $\mathfrak{B}$. Conversely, the inclusion map of an elementary substructure is an elementary embedding, and so is each isomorphism. So an elementary embedding is an isomorphism onto an elementary substructure. Ultrapowers give elementary embeddings.

::: proposition prop:lsk-diagonal (The diagonal embedding)
Let $\mathfrak{B}$ be an $\mathcal{L}$-structure and $U$ an ultrafilter on $I$. The map $d \colon B \to B^I / U$ that sends $b$ to the class of the constant function with value $b$ is an elementary embedding of $\mathfrak{B}$ into $\mathfrak{B}^I / U$.
:::

::: proof
Let $\varphi(x_1, \dots, x_n)$ be a formula and $b_1, \dots, b_n \in B$, and let $\hat{b}_k$ be the constant function with value $b_k$. In each column $i$, the structure is $\mathfrak{B}$ and the values are $b_1, \dots, b_n$. So $\| \varphi[\hat{b}_1, \dots, \hat{b}_n] \|$ is $I$ if $\mathfrak{B} \models \varphi[b_1, \dots, b_n]$, and $\emptyset$ otherwise. By @thm:lsk-los, $\mathfrak{B}^I / U \models \varphi[d(b_1), \dots, d(b_n)]$ if and only if $\mathfrak{B} \models \varphi[b_1, \dots, b_n]$.
:::

::: lean prop:lsk-diagonal
:::

In @ex:lsk-ultrapower-n, $d(n)$ is the value of $\bar{n}$, so the values of the numerals form an elementary substructure of $\mathfrak{M}$, isomorphic to $\mathfrak{N}$. In the same way the field $\mathfrak{R}$ of the real numbers embeds elementarily into the ultrapower of @sec:lsk-ultraproducts that contains the infinitely small element $\varepsilon$.

::: check chk:lsk-elementary
1. Is $(\mathbb{N}, <)$ elementarily equivalent to $(\mathbb{Z}, <)$? Give a sentence that shows the answer.
2. Let $\mathfrak{A} \subseteq \mathfrak{B}$ with $\mathfrak{A} \preccurlyeq \mathfrak{B}$, and let $A$ be finite. Show that $A = B$. Use the formula $\exists y \, (\neg y = x_1 \wedge \dots \wedge \neg y = x_n)$ at the elements $a_1, \dots, a_n$ of $A$.
3. In @ex:lsk-q-in-r, which interval contains $b = \sqrt{2}$ when $a_1 = 1$ and $a_2 = 2$? Write down a map $h$ with $h(\sqrt{2}) = \tfrac{3}{2}$.
:::
