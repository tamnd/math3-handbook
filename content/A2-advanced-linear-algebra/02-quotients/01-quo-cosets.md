---
title: Cosets
---

In this chapter $V$ is a vector space over a field $F$ and $W$ is a subspace of $V$. A1 met the sets $v + W$ already: the solutions of a linear system are one solution plus the null space (@thm:solution-structure). This section gives these sets a name and proves that they cut $V$ into disjoint pieces.

## Cosets and the relation behind them

::: definition def:quo-coset (Coset)
For $v$ in $V$, the **coset** of $W$ through $v$ is the set
$$ v + W = \{v + w : w \in W\} . $$
:::

::: lean def:quo-coset
:::

For a line $W$ in $\mathbb{R}^2$ the cosets are the lines parallel to $W$, as in @fig:quo-opening. For a plane $W$ in $\mathbb{R}^3$ they are the planes parallel to $W$ (@fig:quo-cosets-planes). The coset $0 + W$ is $W$ itself.

::: figure fig:quo-cosets-planes {fig=a2-quo-cosets-planes width=0.75}
The cosets of the plane $W$ given by $z = 0$ in $\mathbb{R}^3$ are the planes $z = c$. The vectors $v$ and $v'$ end on the same plane, so $v + W = v' + W$. The top plane is $2v + W$.
:::

Write $u \sim v$ when $u - v$ is in $W$. This is an equivalence relation in the sense of F1 (@def:equivalence-relation). It is reflexive, since $v - v = 0$ is in $W$. It is symmetric, since $v - u = -(u - v)$. It is transitive, since $u - x = (u - v) + (v - x)$. Each of these steps uses one rule of a subspace: $W$ contains 0, and it is closed under negatives and under sums. The cosets are the classes of this relation.

::: proposition prop:quo-coset-equal (Equal cosets)
For $u$ and $v$ in $V$ the following are equivalent: (1) $u + W = v + W$; (2) $u$ lies in $v + W$; (3) $u - v$ lies in $W$. Two cosets are either equal or disjoint, and the cosets of $W$ cover $V$.
:::

::: proof
If (1) holds, then $u = u + 0$ lies in $u + W = v + W$, which is (2). If (2) holds, then $u = v + w$ for some $w$ in $W$, and $u - v = w$, which is (3). If (3) holds, then $u + W$ is the class of $u$ for the relation $\sim$, $v + W$ is the class of $v$, and $u \sim v$; so the classes are equal (@thm:equivalence-partition). Classes of an equivalence relation are equal or disjoint, and each $v$ lies in its own class $v + W$.
:::

::: lean prop:quo-coset-equal
:::

So a coset has many names. Each vector of the coset is a [representative]{.idx} of it, and $v + W = v' + W$ exactly when $v - v'$ is in $W$. In @fig:quo-cosets-planes the vectors $v$ and $v'$ differ by a vector of the plane $z = 0$, so they name the same plane.

::: example ex:quo-solution-set (The solution set of a system)
Let $A$ be an $m \times n$ matrix over $F$, with null space $N(A)$, and let $x_p$ be one solution of $Ax = b$. By @thm:solution-structure the solution set is the coset $x_p + N(A)$. For example, over $\mathbb{R}$ the solutions of $x + y + z = 3$ form the plane $(1, 1, 1) + W$, where $W$ is the plane $x + y + z = 0$. The representative $(3, 0, 0)$ names the same coset, since $(3, 0, 0) - (1, 1, 1) = (2, -1, -1)$ is in $W$.
:::

A coset of a subspace is also called an [affine subspace]{.idx}. A1 drew the solution sets of systems as lines and planes that miss the origin; these are the affine subspaces.

::: pitfall pit:quo-coset-not-subspace (A coset is rarely a subspace)
The coset $v + W$ is a subspace only when it is $W$. A subspace contains 0, and 0 lies in $v + W$ exactly when $-v$, and so $v$, lies in $W$. Then $v + W = W$ by @prop:quo-coset-equal. The plane $x + y + z = 3$ is not a subspace of $\mathbb{R}^3$, but it is an element of the quotient space of the next section.
:::

::: check chk:quo-cosets
1. Let $W$ be the span of $(1, 2)$ in $\mathbb{R}^2$. Is $(3, 1) + W = (5, 5) + W$? Is $(3, 1) + W = (4, 4) + W$?
2. Describe the cosets of the line spanned by $(0, 0, 1)$ in $\mathbb{R}^3$.
3. Over $\mathbb{F}_2$, how many cosets does a subspace of dimension 2 of $\mathbb{F}_2^4$ have, and how many vectors does each hold?
:::
