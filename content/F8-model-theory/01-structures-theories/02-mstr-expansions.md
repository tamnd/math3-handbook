---
title: Languages that grow
---

A formula can speak of an element only through a variable or through a name. In this section we add names to the language when we need them. The rule at the end says when the names can be taken away again.

## More symbols on the same universe

::: definition def:mstr-expansion (Expansions, reducts and names)
Let $\mathcal{L} \subseteq \mathcal{L}'$ be languages. Let $\mathfrak{M}$ be an $\mathcal{L}$-structure and $\mathfrak{M}'$ an $\mathcal{L}'$-structure with the same universe, such that each symbol of $\mathcal{L}$ has the same meaning in both. Then $\mathfrak{M}'$ is an **expansion** of $\mathfrak{M}$ to $\mathcal{L}'$, and $\mathfrak{M}$ is the **reduct** of $\mathfrak{M}'$ to $\mathcal{L}$.

Let $A \subseteq M$. The language $\mathcal{L}(A)$ is $\mathcal{L}$ with a new constant symbol $c_a$ for each $a \in A$, and different elements have different symbols. The structure $\mathfrak{M}_A$ is the expansion of $\mathfrak{M}$ to $\mathcal{L}(A)$ in which $c_a$ has the value $a$.
:::

::: lean def:mstr-expansion
:::

An *extension* has more elements, and an *expansion* has more symbols on the same elements. The ordered field $(\mathbb{R}, +, \cdot, <)$ is an expansion of $(\mathbb{R}, <)$, and it is an extension of $(\mathbb{Q}, +, \cdot, <)$. The definition of truth (@def:fol-satisfaction) uses only the universe and the symbols that occur in the formula. So an $\mathcal{L}$-formula says the same in $\mathfrak{M}'$ as in $\mathfrak{M}$.

More symbols can give more definable sets, and they leave fewer automorphisms, or the same ones. @fig:mstr-names shows this for two names.

::: figure fig:mstr-names {fig=f8-mstr-names width=0.95}
Above: the order $(\mathbb{Z}, <)$. The shift by 1 moves each point and is an automorphism. Below: the same order with the names $c_0$ and $c_3$ for two points. The shift is no automorphism now, because it moves the points that have names. The picture shows eight of the infinitely many points.
:::

::: example ex:mstr-named-zero (One name in the order of the integers)
In $(\mathbb{Z}, <)$ no element is definable without parameters. Indeed, the shift $x \mapsto x + 1$ is an automorphism, and by @thm:dfn-automorphism it maps each set that is definable without parameters onto itself. It maps no one-element set onto itself. Now give a name to $0$. In $(\mathbb{Z}, <, 0)$ the formula $\nu(c_0, x)$ from @ex:mstr-even-integers defines $\{1\}$. In the same way each integer is definable without parameters, because it is reached from $0$ by finitely many steps to the next or to the previous point.
:::

A name does the same work as a parameter. Let $\varphi(x, y)$ be an $\mathcal{L}$-formula and $a$ a tuple in $A$. Write $\varphi(x, c_a)$ for the formula with the constants of $a$ in place of $y$. Then a tuple $b$ in $M$ satisfies $\varphi(x, c_a)$ in $\mathfrak{M}_A$ if and only if $\mathfrak{M} \models \varphi(b, a)$ (@thm:fol-substitution). So the sets that are definable in $\mathfrak{M}$ with parameters from $A$ (@def:dfn-definable) are the sets that are definable in $\mathfrak{M}_A$ without parameters. From now on we write $a$ for $c_a$ where no confusion is possible, and we call $\varphi(x, a)$ a formula *over* $A$. The set that it defines is *definable over* $A$. "Definable" without an addition means definable over $M$.

The number of $\mathcal{L}(A)$-formulas is $\lvert \mathcal{L} \rvert + \lvert A \rvert$, because $\mathcal{L}(A)$ has $\lvert A \rvert$ more symbols.

Elementary substructures have a short description with names: for $\mathfrak{M} \subseteq \mathfrak{N}$ we have $\mathfrak{M} \preccurlyeq \mathfrak{N}$ if and only if $\mathfrak{M}_M \equiv \mathfrak{N}_M$. Both sides say that the same formulas $\varphi(a)$ with $a$ in $M$ are true in the two structures.

## New constants

A proof by compactness often adds constants that the theory does not mention. A model of the theory can give them any value. So what the theory says about them, it says about all elements.

::: lemma lem:mstr-new-constants (New constants)
Let $T$ be a set of $\mathcal{L}$-sentences, let $\varphi(x)$ be an $\mathcal{L}$-formula with $x = (x_1, \dots, x_n)$, and let $c = (c_1, \dots, c_n)$ be different constant symbols that are not in $\mathcal{L}$.

1. $T \models \varphi(c)$ if and only if $T \models \forall x \, \varphi(x)$.
2. $T \cup \{\varphi(c)\}$ has a model if and only if $T \cup \{\exists x \, \varphi(x)\}$ has a model.

On the left sides the language is $\mathcal{L}$ with the constants $c_1, \dots, c_n$.
:::

::: proof
1. Suppose $T \models \varphi(c)$. Let $\mathfrak{M}$ be an $\mathcal{L}$-structure that is a model of $T$, and let $a = (a_1, \dots, a_n)$ be a tuple in $M$. Expand $\mathfrak{M}$ to $\mathfrak{M}'$ by giving $c_i$ the value $a_i$. The constants do not occur in $T$, so $\mathfrak{M}'$ is a model of $T$. Hence $\mathfrak{M}' \models \varphi(c)$, and this says $\mathfrak{M} \models \varphi(a)$. The tuple $a$ was arbitrary, so $\mathfrak{M} \models \forall x \, \varphi(x)$. Conversely, a structure in which $\forall x \, \varphi(x)$ is true satisfies $\varphi(c)$ for each value of $c$.

2. The set $T \cup \{\varphi(c)\}$ has no model if and only if $T \models \neg \varphi(c)$. By part 1 this holds if and only if $T \models \forall x \, \neg \varphi(x)$, which means that $T \cup \{\exists x \, \varphi(x)\}$ has no model.
:::

::: lean lem:mstr-new-constants
:::

Part 1 says for models what @lem:henk-new-constant says for derivations: a constant that is not in the axioms can be replaced by a variable. The completeness theorem translates one statement into the other. The words "not in $\mathcal{L}$" are necessary. For $T = \{\varphi(c)\}$ with $c$ in $\mathcal{L}$ we have $T \models \varphi(c)$, but $T \models \forall x \, \varphi(x)$ is false in general.

::: check chk:mstr-expansions
1. Is $(\mathbb{Q}, <)$ a reduct of $(\mathbb{R}, +, \cdot, <)$?
2. Which subsets of $M$ have the form $\{a\}$ for an element $a$ that is definable in $\mathfrak{M}_M$ without parameters?
3. Let $T$ be the theory of groups and $c$ a new constant. Does $T \models c \cdot c = 1$ hold? Which sentence without $c$ decides this?
:::
