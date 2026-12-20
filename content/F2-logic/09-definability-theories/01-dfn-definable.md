---
title: Definable sets
---

A formula with free variables says something about elements. In a fixed structure it picks out the tuples of which it is true. This section studies the sets that arise in this way. In this chapter $\mathcal{L}$ is a first-order language, and a formula written $\varphi(x_1, \dots, x_n)$ has its free variables among $x_1, \dots, x_n$.

## The definition

::: definition def:dfn-definable (Definable set)
Let $\mathfrak{A}$ be an $\mathcal{L}$-structure, $n \geq 1$ and $B \subseteq A$. A set $X \subseteq A^n$ is **definable** in $\mathfrak{A}$ with parameters from $B$ when there are a formula $\varphi(x_1, \dots, x_n, y_1, \dots, y_m)$ and elements $b_1, \dots, b_m \in B$ such that
$$
X = \{ (a_1, \dots, a_n) \in A^n : \mathfrak{A} \models \varphi[a_1, \dots, a_n, b_1, \dots, b_m] \} .
$$
The $b_j$ are the *parameters*. The set $X$ is definable *without parameters* when this holds with $m = 0$. Then we write $\varphi(\mathfrak{A})$ for $X$. An element $a$ is definable when the set $\{a\}$ is.
:::

::: lean def:dfn-definable
:::

With parameters from $A$ itself, each finite set is definable: the formula $x = y_1 \vee \dots \vee x = y_k$ with the parameters $b_1, \dots, b_k$ defines $\{b_1, \dots, b_k\}$. So the interesting question is which sets are definable without parameters, or with few parameters.

The definable sets are closed under the set operations that the connectives and quantifiers express. If $\varphi$ defines $X$ and $\psi$ defines $Y$, then $\neg \varphi$ defines $A^n \setminus X$, $(\varphi \wedge \psi)$ defines $X \cap Y$, and $(\varphi \vee \psi)$ defines $X \cup Y$. If $\varphi(x_1, \dots, x_{n + 1})$ defines $X \subseteq A^{n + 1}$, then $\exists x_{n + 1} \, \varphi$ defines the projection of $X$ onto the first $n$ coordinates.

## Examples

::: example ex:dfn-n-order (Definable sets of the natural numbers with their order)
Let $\mathfrak{A} = (\mathbb{N}, <)$. The formula $\delta_0(x) = \neg \exists y \, (y < x)$ defines $\{0\}$. The formula
$$
\operatorname{succ}(x, y) = (x < y \wedge \neg \exists z \, (x < z \wedge z < y))
$$
defines the set of pairs $(n, n + 1)$. Let $\delta_{k + 1}(x) = \exists y \, (\delta_k(y) \wedge \operatorname{succ}(y, x))$. By induction on $k$, $\delta_k$ defines $\{k\}$. So each number is definable without parameters, and so is each finite subset of $\mathbb{N}$ and each complement of one.

But most subsets of $\mathbb{N}$ are not definable. The language $\{<\}$ is countable, so there are countably many formulas, as in @lem:henk-formulas-countable. So countably many subsets of $\mathbb{N}$ are definable, even with parameters, since there are countably many choices of the parameters. The set $\mathcal{P}(\mathbb{N})$ is uncountable (@cor:card-power-nat-uncountable).
:::

::: example ex:dfn-z-plus (The integers with addition)
Let $\mathfrak{A} = (\mathbb{Z}, +)$. The formula $x + x = x$ defines $\{0\}$. The formula $\exists y \, (x = y + y)$ defines the set of even numbers. The formula $\exists y \, (x = y + y + y)$, with the sum read as $(y + y) + y$, defines the multiples of $3$.
:::

::: example ex:dfn-reals (The real field)
Let $\mathfrak{A} = (\mathbb{R}, +, \cdot, 0, 1)$. The order is definable without parameters:
$$
x \leq y \quad \text{if and only if} \quad \mathfrak{A} \models \exists z \, (y = x + z \cdot z) [x, y] ,
$$
since the numbers $y - x \geq 0$ are exactly the squares. So we may use $\leq$ and $<$ in formulas about the real field, as abbreviations. In the plane, the closed unit disc is defined by $\exists z \, (x \cdot x + y \cdot y + z \cdot z = 1)$, the parabola by $y = x \cdot x$, and the half-plane below the diagonal by $y \leq x$. @fig:dfn-definable-sets shows the three sets.
:::

::: figure fig:dfn-definable-sets {fig=f2-dfn-definable-sets width=0.95}
Three subsets of $\mathbb{R}^2$ definable in the real field without parameters. Left: the closed unit disc, defined by $\exists z \, (x \cdot x + y \cdot y + z \cdot z = 1)$. Middle: the parabola $y = x \cdot x$. Right: the half-plane $y \leq x$, defined by $\exists z \, (x = y + z \cdot z)$. Each formula uses only the symbols $+$, $\cdot$, $0$ and $1$.
:::

## Automorphisms

How do we show that a set is not definable? There are infinitely many formulas, and we cannot try them all. A structure gives a tool. An *automorphism* of $\mathfrak{A}$ is an isomorphism from $\mathfrak{A}$ onto $\mathfrak{A}$, in the sense of @def:fol-isomorphism.

::: theorem thm:dfn-automorphism (Automorphisms keep definable sets)
Let $\pi$ be an automorphism of $\mathfrak{A}$, and let $X \subseteq A^n$ be definable with parameters from $B$, where $\pi(b) = b$ for each $b \in B$. Then for all $a_1, \dots, a_n \in A$,
$$
(a_1, \dots, a_n) \in X \quad \text{if and only if} \quad (\pi(a_1), \dots, \pi(a_n)) \in X .
$$
So $\pi$ maps $X$ onto $X$.
:::

::: proof
Let $\varphi(x_1, \dots, x_n, y_1, \dots, y_m)$ and $b_1, \dots, b_m \in B$ define $X$. Let $s$ be an assignment with $s(x_i) = a_i$ and $s(y_j) = b_j$. By @thm:fol-isomorphism-invariance, $\mathfrak{A} \models \varphi[s]$ if and only if $\mathfrak{A} \models \varphi[\pi \circ s]$. The assignment $\pi \circ s$ sends $x_i$ to $\pi(a_i)$ and $y_j$ to $\pi(b_j) = b_j$. So $(a_1, \dots, a_n) \in X$ exactly when $(\pi(a_1), \dots, \pi(a_n)) \in X$. Then $\pi(X) \subseteq X$, and each $c \in X$ is $\pi(a)$ for $a = \pi^{-1}(c)$, which lies in $X$ by the same equivalence. So $\pi(X) = X$.
:::

::: lean thm:dfn-automorphism
:::

::: example ex:dfn-n-in-z (The natural numbers in the integers)
In $(\mathbb{Z}, +)$ the map $\pi(x) = -x$ is a bijection, and $\pi(x + y) = -x - y = \pi(x) + \pi(y)$. So $\pi$ is an automorphism. It maps $1 \in \mathbb{N}$ to $-1 \notin \mathbb{N}$. By @thm:dfn-automorphism, $\mathbb{N}$ is not definable in $(\mathbb{Z}, +)$ without parameters. @fig:dfn-automorphism shows the map. In the same way, no element other than $0$ is definable in $(\mathbb{Z}, +)$.
:::

::: figure fig:dfn-automorphism {fig=f2-dfn-automorphism width=0.9}
The automorphism $x \mapsto -x$ of $(\mathbb{Z}, +)$. It keeps $0$ fixed and swaps $n$ with $-n$. The set $\mathbb{N}$, drawn with filled points, is not mapped onto itself, so no formula without parameters defines it. The set of even numbers is mapped onto itself, as it must be, since $\exists y \, (x = y + y)$ defines it.
:::

::: example ex:dfn-q-order (The rationals with their order)
In $(\mathbb{Q}, <)$, for each $a, b \in \mathbb{Q}$ the map $x \mapsto x + (b - a)$ is an automorphism that sends $a$ to $b$. A set $X \subseteq \mathbb{Q}$ definable without parameters contains $b$ as soon as it contains $a$. So $X = \emptyset$ or $X = \mathbb{Q}$. With one parameter $c$ more sets appear, such as $\{c\}$ and the interval of the $x$ with $x < c$. @sec:dfn-quantifier-elimination finds all definable subsets of $\mathbb{Q}$.
:::

The method has limits. A structure may have no automorphism other than the identity, as $(\mathbb{N}, <)$, and then the theorem says nothing. In $(\mathbb{N}, <)$ we found that each number is definable, but this does not make each subset definable. For such structures we need other tools: games in @sec:dfn-ef-games and quantifier elimination in @sec:dfn-quantifier-elimination.

::: check chk:dfn-definable
1. Give a formula that defines $\{1\}$ in $(\mathbb{N}, <)$, with no parameters.
2. Is $\{0\}$ definable in $(\mathbb{Z}, +)$ without parameters? Is $\{1\}$?
3. Let $\mathfrak{A}$ be a structure for a countable language with an uncountable universe $A$. Show that some element of $A$ is not definable without parameters.
:::
