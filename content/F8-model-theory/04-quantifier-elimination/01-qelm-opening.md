---
title: The shadow of a set
---

The question about $x^2 + bx + c = 0$ makes sense in each field. The formula stays the same, but the shadow changes. This section computes it over three fields, and over the rational numbers it meets a set that no elimination can describe.

## A quantifier is a projection

Let $\varphi(x, y)$ be a formula, where $x$ is one variable and $y$ is a tuple of $n$ variables. It defines the set $\varphi(\mathfrak{M}) \subseteq M^{1 + n}$. The formula $\exists x \, \varphi(x, y)$ defines the set of all $b \in M^n$ such that $(a, b) \in \varphi(\mathfrak{M})$ for some $a \in M$. This is the image of $\varphi(\mathfrak{M})$ under the projection that forgets the first coordinate. We call it the *shadow* of $\varphi(\mathfrak{M})$.

The other steps in the construction of a formula do not need a projection. The symbols $\neg$, $\wedge$ and $\vee$ give the complement, the intersection and the union. So a formula without quantifiers defines a set that is built from the sets of atomic formulas by these three operations. To eliminate the quantifier $\exists x$ means to describe a shadow in this way.

## Three fields

::: example ex:qelm-three-fields (The solvable quadratic equations)
Let $S = \{(b, c) : x^2 + bx + c = 0 \text{ for some } x\}$, over a field in which $2 \neq 0$. We have
$$ 4 (x^2 + bx + c) = (2x + b)^2 - (b^2 - 4c) . $$
So a solution exists if and only if $b^2 - 4c$ is a square in the field: from $d^2 = b^2 - 4c$ we get the solution $x = (d - b) / 2$.

1. In $\mathbb{C}$ each number is a square, so $S$ is the whole plane. The formula without quantifiers is $b = b$.
2. In $\mathbb{R}$ the squares are the numbers $\geq 0$, so $S$ is the set $b^2 \geq 4c$. The formula uses the order. The formula $\exists x \, (x^2 + bx + c = 0)$ does not.
3. In $\mathbb{Q}$ the number $b^2 - 4c$ must be the square of a rational number. The point $(1, -1)$ satisfies $b^2 \geq 4c$, but it is not in $S$, since $\sqrt{5}$ is not rational.
:::

@fig:qelm-three-fields shows the three answers at the same points.

::: figure fig:qelm-three-fields {fig=f8-qelm-three-fields width=0.98}
The points $(b, c)$ with integers $\lvert b \rvert, \lvert c \rvert \leq 4$. A full point means that $x^2 + bx + c = 0$ has a solution in the field. The curve is $b^2 = 4c$. The picture leaves out the points that are not integers. Over $\mathbb{Q}$ both kinds of points lie close to each point below the curve.
:::

Over $\mathbb{R}$ and $\mathbb{C}$ we could eliminate the quantifier from one formula. That it works for all formulas is the subject of Chapters 5 and 6. Over $\mathbb{Q}$ it fails already for this one.

::: proposition prop:qelm-rational-squares (No elimination over the rational numbers)
In the ordered field $(\mathbb{Q}, +, -, \cdot, 0, 1, <)$ no formula without quantifiers, even with parameters, defines the set $S$ of the pairs $(b, c)$ such that $x^2 + bx + c = 0$ has a solution.
:::

::: proof
Suppose that $\theta(b, c)$ defines $S$. Then $\theta(0, c)$ defines the set $S_0$ of the numbers $c$ such that $-c$ is a rational square. An atomic formula in the one variable $c$, with parameters, is equivalent to $p(c) = 0$ or to $p(c) > 0$ for a polynomial $p$ with rational coefficients. If $p$ is not $0$, it has finitely many real roots, and between two neighboring roots its sign does not change, by the intermediate value theorem in $\mathbb{R}$ (@thm:intermediate-value). Take the roots of all polynomials different from $0$ that occur in $\theta(0, c)$. Let $u$ be smaller than all of them. Then the truth of $\theta(0, c)$ is the same for all rational $c < u$. But this is false for $S_0$. Choose an integer $n \geq 1$ with $-n^2 < u$. Then $-n^2 \in S_0$, and $-2n^2 \notin S_0$, since $\sqrt{2}$ is not rational.
:::

The proof shows a pattern. A formula without quantifiers in one variable can define simple sets only. So a theory eliminates quantifiers only if all its definable sets are simple in the same sense. And if it does eliminate them, we know the definable sets.

## What depends on the language

In the field $\mathbb{R}$ without a symbol for the order, the set $S$ is still definable, but $b^2 \geq 4c$ is not available. Put $b = 0$ again. Without the order an atomic formula in $c$ says $p(c) = 0$, so it defines a finite set or all of $\mathbb{R}$. A formula without quantifiers then defines a finite set or the complement of a finite set. The set of the $c$ with $-c$ a square is the half line $c \leq 0$, and it is neither. So the quantifier cannot be eliminated from this formula in the field $\mathbb{R}$, but it can be in the ordered field. The two structures have the same definable sets, since $u \leq v$ holds if and only if $v - u$ is a square (@ex:dfn-reals). Elimination is a property of the language as well as of the sets.

::: check chk:qelm-opening

1. Over $\mathbb{R}$, find the shadow of the set $xy = 1$ on the axis of $y$, and the shadow of $x^2 + y^2 = 1$. Write both without quantifiers.
2. For which integers $c$ with $\lvert c \rvert \leq 10$ does $x^2 + 3x + c = 0$ have a rational solution?
3. Over the field with two elements, for which $(b, c)$ does $x^2 + bx + c = 0$ have a solution? Why does the formula of @ex:qelm-three-fields not help?
:::
