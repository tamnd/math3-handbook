---
title: Sets, spaces, ordered groups
---

The test works well when we know how an element of one model is related to a common substructure. In this section there are only a few such relations: an element is a point of the substructure, or it is far from it, or it lies in an interval.

## Sets and vector spaces

Recall the theory $T_\infty$ of infinite sets, in the language without symbols, and the theory $T_K$ of infinite vector spaces over a field $K$. The language $\mathcal{L}_K$ of $T_K$ has $+$, $0$ and a function $v \mapsto \lambda v$ for each $\lambda \in K$. For a finite field $K$ the axioms must say for each $n$ that there are at least $n$ elements. For an infinite field it is enough to say that some element is not $0$.

::: theorem thm:qelm-examples (Infinite sets and vector spaces)
1. $T_\infty$ eliminates quantifiers and is complete.
2. For each field $K$, $T_K$ eliminates quantifiers and is complete.
3. Let $\mathfrak{M}$ be a model of $T_\infty$ or of $T_K$. Each subset of $M$ that is definable with parameters is finite or has a finite complement.
:::

::: proof
1. F2 proves this in @exr:dfn-infinite-sets-qe. It also follows from the test as in @ex:qelm-test-dlo, without the order. The theory is complete by part 2 of @prop:qelm-complete.
2. Let $V$ and $W$ be infinite spaces with a common substructure $A$. It contains $0$ and is closed under $+$ and under all scalars, so $A$ is a common subspace. Let $\varphi(x, a)$ be a conjunction of literals with parameters in $A$, and let $d \in V$ be a solution. Each atomic formula is equivalent to an equation $\lambda x = b$ with $\lambda \in K$ and $b \in A$, since we can collect the terms on one side. If $\lambda = 0$, then $x$ does not occur, and the equation has the same truth in $V$ and in $W$. If $\varphi$ contains an equation with $\lambda \neq 0$, then $d = \lambda^{-1} b \in A$, so $d$ is an element of $W$ and a solution there. Otherwise the literals with $x$ are finitely many inequations $\lambda x \neq b$ with $\lambda \neq 0$. Each excludes one element of $W$. Since $W$ is infinite, it has a solution. By @thm:qelm-test, $T_K$ eliminates quantifiers. The space $0$ is a structure for $\mathcal{L}_K$ and can be embedded into each model, so $T_K$ is complete by @prop:qelm-complete.
3. The set is defined by a quantifier-free formula $\theta(x, a)$. By part 2 of this proof, or since only $x = b$ is possible in $T_\infty$, each atomic formula in it defines the empty set, one point, or all of $M$. The sets that are finite or have a finite complement are closed under complements, unions and intersections. So $\theta(x, a)$ defines such a set.
:::

Chapter 1 showed by counting models that the theories are complete. Now we know more: an infinite subspace $V$ of $W$ is an elementary substructure. A line in $\mathbb{Q}^2$ satisfies the same formulas about its own vectors as the plane does.

In part 3 it does not matter that a space has many subspaces. A line in the plane $\mathbb{Q}^2$ is infinite, and its complement is infinite too. So no formula of $\mathcal{L}_{\mathbb{Q}}$ with parameters defines a line in the plane. The formula $\exists \lambda \, (x = \lambda a)$ is not allowed, because $\lambda$ is not a vector.

## Ordered groups

An *ordered abelian group* is an abelian group $G$ with a linear order such that $x < y$ implies $x + z < y + z$. The language is $\{+, -, 0, <\}$. An element $g$ with $g > 0$ is *positive*. A sum of positive elements is positive. So $ng \neq 0$ for $g \neq 0$ and $n \geq 1$, and $x < y$ holds if and only if $nx < ny$.

::: definition def:qelm-doag (Ordered divisible abelian group)
An **ordered divisible abelian group** is an ordered abelian group $G \neq 0$ such that for each $g \in G$ and each $n \geq 1$ there is an $h \in G$ with $nh = g$. The theory of these groups is $\operatorname{DOAG}$.
:::

The element $h$ is unique, since $nh = nh'$ gives $n(h - h') = 0$. We write $g / n$ for it. The groups $\mathbb{Q}$, $\mathbb{R}$ and $\{a + b \sqrt{2} : a, b \in \mathbb{Q}\}$ are examples. Another one is $\mathbb{Q}^2$ with the lexicographic order, where $(0, 1)$ is smaller than $(1, 0) / n$ for each $n$. The order of an ordered divisible abelian group is dense without endpoints: between $g < h$ lies $(g + h) / 2$, and $g - p < g < g + p$ for a positive $p$.

::: theorem thm:qelm-doag (Ordered divisible abelian groups)
$\operatorname{DOAG}$ eliminates quantifiers and is complete.
:::

::: proof
Let $\mathfrak{M}$ and $\mathfrak{N}$ be models with a common substructure $A$. It is a common subgroup with the same order in both. Let $d \in M$ solve $\varphi(x, a)$. Each atomic formula is equivalent to $nx + b = 0$ or $nx + b > 0$ with $n \in \mathbb{Z}$ and $b \in A$. The negation of $t > 0$ is $t = 0 \vee -t > 0$, and the negation of $t = 0$ is $t > 0 \vee -t > 0$. For the value $d$ one of the two sides is true, and we replace the negation by this side. So we may assume that $\varphi$ is a conjunction of formulas $nx + b = 0$ and $nx + b > 0$. If $n = 0$, the truth is the same in $\mathfrak{M}$ and $\mathfrak{N}$.

*Case 1: $\varphi$ contains an equation $nx + b = 0$ with $n \neq 0$.* We may assume $n \geq 1$. Then $nd = -b$. Let $e$ be the element of $N$ with $ne = -b$. For any other term $mx + b'$ we have
$$ n (md + b') = nb' - mb = n (me + b') . $$
The middle is an element of $A$. It has the same sign in $\mathfrak{M}$ and $\mathfrak{N}$, and multiplication by $n$ does not change a sign. So $e$ solves $\varphi$.

*Case 2: no such equation.* All literals with $x$ are strict inequalities. After multiplication by positive integers they have one common factor $n \geq 1$ in front of $x$:
$$ b_1 < nx, \; \dots, \; b_k < nx, \; nx < c_1, \; \dots, \; nx < c_l \qquad (b_i, c_j \in A) . $$
Since $nd$ lies between the bounds, each $b_i$ is smaller than each $c_j$. The order of $\mathfrak{N}$ is dense without endpoints. So there is $e' \in N$ above all $b_i$ and below all $c_j$, also if there are no lower or no upper bounds. Then $e = e' / n$ solves $\varphi$ in $\mathfrak{N}$.

By @thm:qelm-test, $\operatorname{DOAG}$ eliminates quantifiers. The group $0$ is a substructure of each model, so the theory is complete by @prop:qelm-complete.
:::

@fig:qelm-interval shows Case 2 for three conditions on $x$. The proof is also an algorithm: multiply, and then write that each lower bound is below each upper bound.

::: figure fig:qelm-interval {fig=f8-qelm-interval width=0.95}
The conditions $a < 2x$, $b < 3x$ and $x < c$ in an ordered divisible group. After multiplication by $3$, $2$ and $6$ they say that $6x$ lies above $3a$ and $2b$ and below $6c$. So there is a solution if and only if $3a < 6c$ and $2b < 6c$. The picture is drawn for the values $a = 1$, $b = 3$ and $c = 2$ in $\mathbb{Q}$, where $x$ lies between $1$ and $2$.
:::

So all ordered divisible abelian groups satisfy the same sentences. In particular $(\mathbb{Q}, +, -, 0, <) \preccurlyeq (\mathbb{R}, +, -, 0, <)$. A system of linear inequalities with rational coefficients that has a real solution has a rational one.

## The line

::: corollary cor:qelm-doag-line (Definable subsets of an ordered group)
Let $G$ be an ordered divisible abelian group. A subset of $G$ is definable with parameters if and only if it is a finite union of points and of intervals $(c, d) = \{x : c < x < d\}$ with $c, d \in G \cup \{-\infty, \infty\}$.
:::

::: proof
Points and intervals are definable with their ends as parameters. Conversely, let the set be defined by a quantifier-free formula $\theta(x, a)$. An atomic formula $nx + b = 0$ or $nx + b > 0$ with $n \neq 0$ defines a point $\{-b / n\}$ or an interval with one end $-b / n$ and one infinite end. For $n = 0$ it defines $\emptyset$ or $G$. Let $g_1 < \dots < g_k$ be all finite ends that occur. They cut $G$ into $k$ points and $k + 1$ intervals. On each of these pieces each atomic formula of $\theta$ has one truth value. So the set is a union of some of the pieces.
:::

So $\mathbb{Z}$ is not definable in $(\mathbb{R}, +, -, 0, <)$, even with parameters. It is infinite and contains no nonempty interval. A structure with a dense order in which all definable subsets of the line are finite unions of points and intervals is called o-minimal. Chapter 13 studies these structures, and $\operatorname{DOAG}$ is the first example after the dense orders. Subsets of $G^2$ can have more forms, but the boundaries are parts of lines $mx + ny + b = 0$. @exr:qelm-no-product uses this to show that the multiplication of $\mathbb{R}$ is not definable from addition and order.

::: check chk:qelm-examples

1. Eliminate the quantifier from $\exists x \, (a < 2x \wedge 3x < b)$ in $\operatorname{DOAG}$.
2. Why must $\operatorname{DOAG}$ exclude the group $0$?
3. Give a definable subset of the plane $\mathbb{Q}^2$, as an ordered group with the lexicographic order, that is infinite with an infinite complement. Is a line definable in this structure?
:::
