---
title: Lattice-ordered groups
---

::: definition def:ogh-l-group (Lattice-ordered group) {lean="none: Mathlib states this with Lattice, MulLeftMono and MulRightMono at commit fc4f59e577f; the tie waits for Math3/A14/Ch05OrderedGroups.lean"}
A **lattice-ordered group**, or **l-group**, is a partially ordered group whose order is a lattice order. So any two elements $x, y$ have a least upper bound $x \vee y$ and a greatest lower bound $x \wedge y$.
:::

Each ordered group is an l-group, with $x \vee y = \max(x, y)$ and $x \wedge y = \min(x, y)$. The group $\mathbb{Z}^n$ with the order by coordinates is an l-group, and so is $C(X)$, with the maximum and the minimum taken at each point.

In a partially ordered group, the maps $x \mapsto cx$ and $x \mapsto xc$ are bijections that keep the order, and so are their inverses $x \mapsto c^{-1} x$ and $x \mapsto x c^{-1}$. So they keep least upper bounds and greatest lower bounds. In an l-group this gives
$$ c (x \vee y) = cx \vee cy , \qquad (x \vee y) c = xc \vee yc , $$ {#eq:ogh-translate}
and the same rules for $\wedge$.

::: theorem thm:ogh-l-group-distributive (l-groups are distributive) {lean="none: Mathlib has inf_mul_sup and CommGroup.toDistribLattice for abelian groups at commit fc4f59e577f; the tie waits for Math3/A14/Ch05OrderedGroups.lean"}
Let $G$ be an l-group and $x, y \in G$.

1. $x \wedge y = x (x \vee y)^{-1} y$.
2. The lattice $(G, \vee, \wedge)$ is distributive.
:::

::: proof
(1) Put $m = x \vee y$. From $y \le m$ we get $m^{-1} y \le 1$, so $x m^{-1} y \le x$. From $x \le m$ we get $x m^{-1} \le 1$, so $x m^{-1} y \le y$. So $x m^{-1} y$ is a lower bound of $x$ and $y$.

Let $z \le x$ and $z \le y$. From $z \le y$ we get $1 \le y z^{-1}$, so $x \le y z^{-1} x$. From $z \le x$ we get $1 \le z^{-1} x$, so $y \le y z^{-1} x$. Hence $m \le y z^{-1} x$. Multiply on the left by $m^{-1}$, then on the right by $x^{-1} z$: this gives $x^{-1} z \le m^{-1} y$. Multiply on the left by $x$: $z \le x m^{-1} y$. So $x m^{-1} y$ is the greatest lower bound.

(2) We use @prop:mdi-cancellation. By (1), each $y$ satisfies
$$ y = (x \vee y) \, x^{-1} \, (x \wedge y) . $$ {#eq:ogh-recover}
Let $x \wedge y = x \wedge z$ and $x \vee y = x \vee z$. Then @eq:ogh-recover for $y$ and for $z$ has the same right side, so $y = z$. Hence the lattice is distributive.
:::

::: example ex:ogh-functions (Continuous functions)
In $C([0, 1])$ the identity (1) reads $x \wedge y = x - (x \vee y) + y$. At each point it says $\min(a, b) = a + b - \max(a, b)$ for real numbers $a$ and $b$. Take $x(t) = t$ and $y(t) = 1 - t$. Then $(x \vee y)(t) = \max(t, 1 - t)$, and at $t = 1/4$ the right side is $1/4 - 3/4 + 3/4 = 1/4 = \min(1/4, 3/4)$. In $\mathbb{Z}^2$ with the order by coordinates, @fig:ogh-l-group shows the identity for $x = (1, 3)$ and $y = (4, 1)$.
:::

::: figure fig:ogh-l-group {fig=a14-ogh-l-group width=0.6}
In $\mathbb{Z}^2$ with the order by coordinates, $x = (1, 3)$ and $y = (4, 1)$ give $x \vee y = (4, 3)$ and $x \wedge y = (1, 1)$. The four points are the corners of a rectangle, and $x - (x \vee y) + y = (1, 1)$.
:::

::: example ex:ogh-increasing (Increasing bijections of ℝ)
Let $A$ be the set of the strictly increasing bijections $\mathbb{R} \to \mathbb{R}$, with $(fg)(t) = f(g(t))$. The inverse of such a map is strictly increasing too, so $A$ is a group. Put $f \le g$ when $f(t) \le g(t)$ for all $t \in \mathbb{R}$. Let $f \le g$ and $h \in A$. Then $f(h(t)) \le g(h(t))$ and $h(f(t)) \le h(g(t))$ for each $t$, so $fh \le gh$ and $hf \le hg$. So $A$ is a partially ordered group.

Let $u(t) = \max(f(t), g(t))$. Then $u$ is strictly increasing. It is also onto. For $y \in \mathbb{R}$, let $s$ be the smaller of $f^{-1}(y)$ and $g^{-1}(y)$, say $s = f^{-1}(y)$. Then $g(s) \le g(g^{-1}(y)) = y = f(s)$, so $u(s) = y$. Hence $u \in A$. Each $h \in A$ with $f \le h$ and $g \le h$ has $u(t) \le h(t)$ for all $t$, so $u = f \vee g$. In the same way the pointwise minimum is $f \wedge g$, and $A$ is an l-group.

The group $A$ is not abelian. For $f(t) = t + 1$ and $g(t) = 2t$ we get $(fg)(t) = 2t + 1$ and $(gf)(t) = 2t + 2$. Here $(f \vee g)(t)$ is $t + 1$ for $t \le 1$ and $2t$ for $t \ge 1$. Let us test (1) of @thm:ogh-l-group-distributive, which says $f (f \vee g)^{-1} g = f \wedge g$. At $t = 3$ we have $g(3) = 6$, the map $f \vee g$ takes the value $6$ at $3$, and $f(3) = 4 = \min(4, 6)$. At $t = 0$ we have $g(0) = 0$, the map $f \vee g$ takes the value $0$ at $-1$, and $f(-1) = 0 = \min(1, 0)$.
:::

::: proposition prop:ogh-torsion-free (No elements of finite order) {lean="none: for linearly ordered groups Mathlib gives IsMulTorsionFree through HasUniqueRoots at commit fc4f59e577f; this book found no form for l-groups; the tie waits for Math3/A14/Ch05OrderedGroups.lean"}
Let $G$ be an l-group, $a \in G$ and $n \ge 1$ with $a^n = 1$. Then $a = 1$.
:::

::: proof
Let $c = 1 \vee a \vee a^2 \vee \dots \vee a^{n-1}$. By @eq:ogh-translate and induction on the number of terms,
$$ a c = a \vee a^2 \vee \dots \vee a^{n} = a \vee \dots \vee a^{n-1} \vee 1 = c . $$ {#eq:ogh-shift}
Multiply on the right by $c^{-1}$: $a = 1$.
:::

This argument is in the first section of Levi's paper of 1913, in the language of greatest common divisors [@levi1913, Section 1, p. 226]. Each ordered group is an l-group, so an ordered group has no elements of finite order other than $1$ either.

For $g$ in an l-group, the positive part and the negative part of $g$ are
$$ g^+ = g \vee 1 , \qquad g^- = g^{-1} \vee 1 . $$ {#eq:ogh-parts}
In $C(X)$ they are $f^+ = \max(f, 0)$ and $f^- = \max(-f, 0)$, and $f = f^+ - f^-$. @exr:ogh-parts proves the general form $g = g^+ (g^-)^{-1}$.

::: check chk:ogh-l-groups

1. In $\mathbb{Z}^2$ with the order by coordinates, compute $u^+$ and $u^-$ for $u = (2, -3)$.
2. Show that the only partial order on $\mathbb{Z}/3\mathbb{Z}$ that addition keeps is equality. Why does this agree with @prop:ogh-torsion-free?
:::
