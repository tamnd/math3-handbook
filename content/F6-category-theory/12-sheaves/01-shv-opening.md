---
title: Functions on open sets
---

This section looks at functions defined on the open sets of $\mathbb{R}$, and asks when functions defined on the pieces of a cover come from one function on the union. The answer depends on the class of functions, and the rest of the chapter turns it into a definition.

## Restriction and gluing

For an open set $U \subseteq \mathbb{R}$, let $C(U)$ be the set of the continuous functions $U \to \mathbb{R}$. When $V \subseteq U$ is open, each $f \in C(U)$ has the restriction $f|_V \in C(V)$. Restriction to $U$ itself changes nothing, and for $W \subseteq V \subseteq U$ restricting to $V$ and then to $W$ is the same as restricting to $W$ at once.

Let $U$ be the union of open sets $U_i$, and let $f_i \in C(U_i)$ be functions such that
$$ f_i|_{U_i \cap U_j} = f_j|_{U_i \cap U_j} \quad \text{for all } i, j . $$ {#eq:shv-compatible}
Then there is exactly one $f \in C(U)$ with $f|_{U_i} = f_i$ for each $i$. For $x \in U$ we pick some $i$ with $x \in U_i$ and set $f(x) = f_i(x)$, and @eq:shv-compatible says that the choice of $i$ does not matter. The function $f$ is continuous: for an open set $W \subseteq \mathbb{R}$, the preimage $f^{-1}(W)$ is the union of the sets $f_i^{-1}(W)$, and each of them is open in $U_i$, hence in $\mathbb{R}$. It is the only such function, since its value at each point is fixed.

The left side of @fig:shv-opening shows the function $x^2$ on $(-2, 1)$ and a function $g$ on $(-1, 2)$ that is $x^2$ up to $1$ and the tangent line $2x - 1$ after $1$. They agree on $(-1, 1)$, so they glue to one continuous function on $(-2, 2)$.

## Three more kinds of function

The same two steps, restriction and gluing, make sense for other kinds of function. They behave differently.

::: example ex:shv-four-kinds (Differentiable, bounded and constant functions)
1. *Differentiable functions.* Let $D(U)$ be the set of the differentiable functions $U \to \mathbb{R}$ (@def:derivative). The derivative at $x$ depends only on the values of the function near $x$, so functions $f_i \in D(U_i)$ that satisfy @eq:shv-compatible glue to a differentiable function on $U$. The function $g$ of @fig:shv-opening is differentiable at $1$, since both formulas have the derivative $2$ there, so $f$ and $g$ glue to a differentiable function on $(-2, 2)$.
2. *Bounded functions.* Let $B(U)$ be the set of the bounded continuous functions on $U$. Restriction keeps a function bounded. But the right side of @fig:shv-opening shows the restrictions of the function $x$ to the intervals $(n - 1, n + 1)$ for $n \in \mathbb{Z}$. Each restriction is bounded by $|n| + 1$, and two of them agree on their overlap, yet the only function that they glue to is $x$, which is not bounded on $\mathbb{R}$.
3. *Constant functions.* Let $K(U)$ be the set of the constant functions $U \to \mathbb{R}$. On $U = (0, 1) \cup (2, 3)$, the constant $0$ on $(0, 1)$ and the constant $1$ on $(2, 3)$ agree on the empty overlap, but no constant function on $U$ restricts to both. The function that they glue to is *locally constant*: each point has an open neighbourhood on which it is constant.
:::

In each of the three kinds, a function on $U$ is still fixed by its restrictions to the pieces of a cover, since it is a function. What can fail is the existence of the glued function inside the kind.

## Local and global conditions

Call a condition on functions *local* if a function $f$ on $U$ satisfies it whenever each point of $U$ has an open neighbourhood $V \subseteq U$ such that $f|_V$ satisfies it. Continuity, differentiability and local constancy are local conditions. Boundedness and constancy are not, since they speak about all the values at once. Functions with a local condition glue, by the argument for $C(U)$: the glued function satisfies the condition near each point.

A related question asks for a function with given local behaviour that exists near each point and not on the whole space. Let $p \colon \mathbb{R} \to S^1$ wrap the line around the circle, $p(t) = (\cos 2 \pi t, \sin 2 \pi t)$. Over each open arc $A \ne S^1$ there are continuous maps $s \colon A \to \mathbb{R}$ with $p \circ s = 1_A$, the branches of the angle divided by $2 \pi$. Two branches that agree at one point of an arc agree on the whole arc, and so branches glue along overlaps that are connected. Yet there is no continuous $s \colon S^1 \to \mathbb{R}$ with $p \circ s = 1_{S^1}$. @sec:shv-etale returns to this map.

The chapter makes these observations precise. A presheaf (@sec:shv-presheaves) records the sets $C(U)$, $D(U)$, $B(U)$ or $K(U)$ with their restrictions, and a sheaf (@sec:shv-sheaves) is a presheaf in which gluing always works. The question of the chapter is which local data glue to global data, and how to repair a presheaf in which they do not.

::: check chk:shv-opening
1. Let $P(U)$ be the set of the continuous functions $U \to \mathbb{R}$ with only positive values. Do functions $f_i \in P(U_i)$ that satisfy @eq:shv-compatible glue to a function in $P(U)$?
2. How many locally constant functions $(0, 1) \cup (2, 3) \cup (4, 5) \to \{0, 1\}$ are there, and how many of them are constant?
3. Show that bounded continuous functions glue along each cover by finitely many open sets.
:::
