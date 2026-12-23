---
title: Sets that a formula can name
---

$V_3$ has the four elements $0$, $1 = \{0\}$, $\{1\}$ and $2 = \{0, 1\}$. We look for a formula $\varphi(x)$ that is true in $V_3$ for the element $1$ and for no other element. The formula may use $\in$, $=$, the logical signs, and variables that run over $V_3$. It may not use names for the four sets.

Try "each set is an element of $x$, or is $x$, or contains $x$". For $x = 1$ this is true: $0 \in 1$, and $1$ is an element of $\{1\}$ and of $2$. For $x = 0$ it is false, since $0$ and $\{1\}$ are not related. For $x = \{1\}$ it is false for the same reason. For $x = 2$ it is false, since $\{1\}$ and $2$ are not related. So this formula picks $1$. Here are formulas for all four elements, with the short reading of each.

| element | formula $\varphi(x)$ | reading |
|---|---|---|
| $0$ | $\neg \exists y\ y \in x$ | $x$ is empty |
| $1$ | $\forall y\ (y \in x \vee y = x \vee x \in y)$ | $x$ is related to each other set |
| $\{1\}$ | $\exists y\, \exists z\ (z \in y \wedge y \in x \wedge z \notin x)$ | $x$ is not transitive |
| $2$ | $\exists y\, \exists z\ (y \in z \wedge y \in x \wedge z \in x)$ | $x$ has two elements, one inside the other |

Now each of the 16 subsets of $V_3$ has a formula too. For $\{0, 2\}$ we take "$x$ is empty, or $x$ has two elements, one inside the other". In general we join the formulas of the elements by "or". For some subsets a shorter formula exists: $x \in y$ for some $y$ picks $\{0, 1\}$. @fig:cstr-opening shows such formulas.

::: figure fig:cstr-opening {fig=f9-cstr-opening width=0.95}
The 16 subsets of $V_3$ in eight pairs. In each row the four dots stand for $0$, $1$, $\{1\}$ and $2$, and the filled dots are the elements of the subset. The formula picks the subset on the left, and its negation picks the complement on the right. One formula is left to the reader.
:::

So a formula can name each subset of $V_3$. The same is true for $V_4$ and its 65536 subsets, and for each $V_n$ with $n \in \omega$. We may think that the power set of $A$ and "the subsets of $A$ that a formula picks" are the same thing.

## The first infinite stage

Now take $V_\omega$, the set of the hereditarily finite sets. A formula is a finite string of signs, and the signs can be numbered. So there are only countably many formulas. We may also allow each formula to speak of finitely many fixed elements of $V_\omega$. This changes nothing, since $V_\omega$ is countable and has only countably many finite lists of elements. But $V_\omega$ has uncountably many subsets (@cor:card-power-nat-uncountable). So for most subsets of $V_\omega$ there is no formula.

We can even point at a subset without a formula. Let $\varphi_0, \varphi_1, \varphi_2, \dots$ be a list of all formulas with one free variable, and let
$$ D = \{n \in \omega : \varphi_n \text{ is false in } V_\omega \text{ for } x = n\} . $$
If $\varphi_n$ picks $D$, then $n \in D$ holds exactly if $\varphi_n$ is false for $n$, that is, if $n \notin D$. This is a contradiction, so no formula of the list picks $D$. We described $D$ in words, and still no formula over $V_\omega$ says it. The words "$\varphi_n$ is false in $V_\omega$" speak about $V_\omega$ from outside.

The next stage $V_{\omega + 1}$ contains all subsets of $V_\omega$, with names and without. The axiom of the power set does not say what these subsets are. The question of CH is how many of them there are, and here the axioms are silent. Kurt Gödel asked for a more careful construction:

> What happens if a new stage gets only the subsets that a formula picks from the stage before?

The first stages do not change. At $\omega + 1$ the new stage is countable, while $V_{\omega + 1}$ is not. We go on for as long as there are ordinals. The union of all stages is a class that is called $\mathbf{L}$. In it we know how each set was made, and this is why Chapter 3 can count its real numbers.

The rest of this chapter answers three questions. Does the union satisfy the axioms of ZF? Does the construction depend on the universe in which we do it? And how can a set find out that it is one of the stages?

::: check chk:cstr-opening
1. Write a formula that picks $\{0, 1, 2\}$ in $V_3$.
2. Which subset of $V_3$ does $\exists y\, (y \in x \wedge \neg \exists z\ z \in y)$ pick?
3. Let $A = \{0, \{1\}\}$. Neither element is an element of the other. Can a formula pick $\{0\}$ in $A$?
:::
