---
title: Interpretations
---

F1 built the integers from pairs of natural numbers and the rationals from pairs of integers. Each step used only the operations of the smaller system to define the larger one. This section reads such a construction as a set of formulas, and shows that the formulas carry sentences about the larger system back to the smaller one.

## The definition

For a structure $\mathfrak{A}$ and $d \geq 1$ we write $\bar{x}$ for a tuple $(x_1, \dots, x_d)$ of variables, and $\bar{a}$ for a tuple of elements of $A$. To keep the definition short, let the language $\mathcal{L}'$ of the structure to be built have relation symbols only. A function symbol $f$ of arity $k$ is handled through its graph, the relation $f(y_1, \dots, y_k) = y$ of arity $k + 1$.

::: definition def:dfn-interpretation (Interpretation)
Let $\mathfrak{A}$ be an $\mathcal{L}$-structure and $\mathfrak{B}$ an $\mathcal{L}'$-structure. An **interpretation** of $\mathfrak{B}$ in $\mathfrak{A}$ consists of a number $d \geq 1$ and formulas of $\mathcal{L}$ without parameters:

1. a formula $\delta(\bar{x})$, which defines a set $D \subseteq A^d$, the *domain*;
2. a formula $\varepsilon(\bar{x}, \bar{y})$, which defines an equivalence relation $E$ on $D$;
3. for each relation symbol $R$ of $\mathcal{L}'$ of arity $k$, a formula $\varphi_R(\bar{x}_1, \dots, \bar{x}_k)$, whose truth on $D$ depends only on the classes of $E$;

together with a bijection $h$ from $D / E$ onto $B$ such that $\mathfrak{A} \models \varphi_R[\bar{a}_1, \dots, \bar{a}_k]$ if and only if $\mathfrak{B} \models R[h[\bar{a}_1], \dots, h[\bar{a}_k]]$ for all $\bar{a}_i \in D$. Here $[\bar{a}]$ is the class of $\bar{a}$. Then $\mathfrak{B}$ is *interpretable* in $\mathfrak{A}$.
:::

The formulas build a copy of $\mathfrak{B}$ inside $\mathfrak{A}$: the universe is the quotient $D / E$, and the relations are those defined by the $\varphi_R$. The map $h$ says that this copy is isomorphic to $\mathfrak{B}$.

::: example ex:dfn-z-in-n (The integers in the natural numbers)
Let $\mathfrak{A} = (\mathbb{N}, +, \cdot)$ and $\mathfrak{B} = (\mathbb{Z}, +, \cdot, <)$. Take $d = 2$, so that a pair $(a, b)$ stands for $a - b$, as in @def:int-pair. Let $\delta(x_1, x_2)$ be $x_1 = x_1$, so that $D = \mathbb{N}^2$, and let
$$
\varepsilon(x_1, x_2, y_1, y_2) = (x_1 + y_2 = x_2 + y_1) .
$$
The graph of addition is defined by $x_1 + y_1 + z_2 = x_2 + y_2 + z_1$, which says that $(x_1 - x_2) + (y_1 - y_2) = z_1 - z_2$. The graph of multiplication is defined by
$$
x_1 y_1 + x_2 y_2 + z_2 = x_1 y_2 + x_2 y_1 + z_1 ,
$$
from $(x_1 - x_2)(y_1 - y_2) = (x_1 y_1 + x_2 y_2) - (x_1 y_2 + x_2 y_1)$. The order is defined by $\exists w \, (\neg (w = w + w) \wedge x_1 + y_2 + w = x_2 + y_1)$, which says $x_1 - x_2 < y_1 - y_2$. The map $h[(a, b)] = a - b$ is a bijection from $D / E$ onto $\mathbb{Z}$, and F1 checked the rest. @fig:dfn-interpretation shows the classes.
:::

::: figure fig:dfn-interpretation {fig=f2-dfn-interpretation width=0.9}
The integers interpreted in $(\mathbb{N}, +, \cdot)$. The domain is the set of pairs $(a, b)$ of natural numbers, and the formula $\varepsilon$, here $x_1 + y_2 = x_2 + y_1$, groups the pairs along the diagonals. Each diagonal is one class, and the map $h$ sends it to the number $a - b$ written at its end.
:::

::: example ex:dfn-q-in-z (The rationals in the integers)
Let $\mathfrak{A} = (\mathbb{Z}, +, \cdot)$ and $\mathfrak{B} = (\mathbb{Q}, +, \cdot)$. Take $d = 2$, the domain $\neg (x_2 = 0)$, where $0$ is defined by $x + x = x$, and the equivalence $x_1 y_2 = x_2 y_1$, as in @def:rat-pair. The graph of addition is defined by $(x_1 y_2 + x_2 y_1) z_2 = x_2 y_2 z_1$, and the graph of multiplication by $x_1 y_1 z_2 = x_2 y_2 z_1$. Each formula clears the denominators of an equation between fractions.
:::

::: example ex:dfn-c-in-r (The complex numbers in the real numbers)
Let $\mathfrak{A} = (\mathbb{R}, +, \cdot)$ and $\mathfrak{B} = (\mathbb{C}, +, \cdot)$. Take $d = 2$, the domain $\mathbb{R}^2$ and the equivalence $x_1 = y_1 \wedge x_2 = y_2$, so that each class has one element. The graph of addition is defined by $z_1 = x_1 + y_1 \wedge z_2 = x_2 + y_2$, and the graph of multiplication by
$$
z_1 + x_2 y_2 = x_1 y_1 \wedge z_2 = x_1 y_2 + x_2 y_1 ,
$$
from $(x_1 + i x_2)(y_1 + i y_2) = (x_1 y_1 - x_2 y_2) + i (x_1 y_2 + x_2 y_1)$. The map $h(a, b) = a + i b$ is an isomorphism of the copy onto $\mathbb{C}$.
:::

## Translating sentences

An interpretation turns each formula about $\mathfrak{B}$ into a formula about $\mathfrak{A}$. Let $\psi(y_1, \dots, y_k)$ be a formula of $\mathcal{L}'$, which has relation symbols only. Its *translation* $\psi^*(\bar{x}_1, \dots, \bar{x}_k)$ replaces each variable $y_i$ by a tuple $\bar{x}_i$ of $d$ variables and is defined by recursion:

- $(y_i = y_j)^*$ is $\varepsilon(\bar{x}_i, \bar{x}_j)$, and $R(y_{i_1}, \dots, y_{i_r})^*$ is $\varphi_R(\bar{x}_{i_1}, \dots, \bar{x}_{i_r})$;
- $\bot^* = \bot$, and the translation commutes with the connectives;
- $(\exists y \, \psi)^*$ is $\exists \bar{x} \, (\delta(\bar{x}) \wedge \psi^*)$, and $(\forall y \, \psi)^*$ is $\forall \bar{x} \, (\delta(\bar{x}) \to \psi^*)$, where $\exists \bar{x}$ stands for $\exists x_1 \cdots \exists x_d$.

::: proposition prop:dfn-interpretation-transfer (Interpretations carry sentences)
Let an interpretation of $\mathfrak{B}$ in $\mathfrak{A}$ be given. For each formula $\psi(y_1, \dots, y_k)$ of $\mathcal{L}'$ and all $\bar{a}_1, \dots, \bar{a}_k \in D$,
$$
\mathfrak{B} \models \psi[h[\bar{a}_1], \dots, h[\bar{a}_k]] \quad \text{if and only if} \quad \mathfrak{A} \models \psi^*[\bar{a}_1, \dots, \bar{a}_k] .
$$
In particular, $\mathfrak{B} \models \sigma$ if and only if $\mathfrak{A} \models \sigma^*$, for each sentence $\sigma$ of $\mathcal{L}'$.
:::

::: proof
By induction on $\psi$. For $y_i = y_j$, the classes $[\bar{a}_i]$ and $[\bar{a}_j]$ are equal exactly when $\varepsilon$ holds, and $h$ is injective. For $R$ it is the condition on $\varphi_R$ in @def:dfn-interpretation. The connectives are immediate. For $\exists y \, \psi$: the left side holds when some $b \in B$ satisfies $\psi$. Since $h$ is onto, $b = h[\bar{a}]$ for some $\bar{a} \in D$, and by induction this is the right side. The case of $\forall$ is the same.
:::

The translation $\sigma \mapsto \sigma^*$ is computed by a program from the finitely many formulas of the interpretation. So a program that decides $\operatorname{Th}(\mathfrak{A})$ gives one that decides $\operatorname{Th}(\mathfrak{B})$: translate $\sigma$, then decide $\sigma^*$. Read the other way: if $\operatorname{Th}(\mathfrak{B})$ is not decidable, then neither is $\operatorname{Th}(\mathfrak{A})$. F5 makes this precise, and we use it in this form.

A. Tarski proved that $\operatorname{Th}(\mathbb{R}, +, \cdot, 0, 1)$ is decidable [@tarski1951]. By @ex:dfn-c-in-r, so is $\operatorname{Th}(\mathbb{C}, +, \cdot)$. In the other direction, Chapter 11 proves that $\operatorname{Th}(\mathbb{N}, +, \cdot)$ is not decidable. The natural numbers are interpretable in $(\mathbb{Z}, +, \cdot)$ with $d = 1$: by Lagrange's theorem the natural numbers are the sums of four squares of integers, so the domain $\exists u \, \exists v \, \exists w \, \exists t \, (x = u u + v v + w w + t t)$ is $\mathbb{N}$. So $\operatorname{Th}(\mathbb{Z}, +, \cdot)$ is not decidable either.

::: check chk:dfn-interpretations
1. In @ex:dfn-z-in-n, which pairs stand for the integer $-2$?
2. Why does the interpretation of $\mathbb{C}$ in $\mathbb{R}$ need no equivalence other than equality?
3. Write the translation of the sentence $\forall y \, \exists z \, (y < z)$ about $(\mathbb{Z}, <)$ through the formulas of @ex:dfn-z-in-n.
:::
