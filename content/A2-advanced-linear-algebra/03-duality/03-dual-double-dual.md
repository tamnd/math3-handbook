---
title: The double dual
---

The dual space $V^{*}$ is a vector space, so it has a dual space of its own, $V^{**} = (V^{*})^{*}$, the **double dual** of $V$. Its elements are functionals on functionals. This sounds remote, but each vector of $V$ gives one in a direct way, and in finite dimension that is all of them.

## Evaluation at a vector

A vector $v$ can be fed to every functional. The rule "feed $v$ to $\varphi$" is a function of $\varphi$.

::: definition def:dual-evaluation-map (Evaluation map)
For $v$ in $V$, let $\operatorname{ev}_v \colon V^{*} \to F$ be the map $\operatorname{ev}_v(\varphi) = \varphi(v)$. The map
$$ E \colon V \to V^{**}, \qquad E(v) = \operatorname{ev}_v $$
is the evaluation map of $V$.
:::

::: lean def:dual-evaluation-map
:::

Each $\operatorname{ev}_v$ is linear in $\varphi$, since the operations of $V^{*}$ are defined by $(\varphi + \psi)(v) = \varphi(v) + \psi(v)$ and $(c\varphi)(v) = c\,\varphi(v)$. So $\operatorname{ev}_v$ lies in $V^{**}$. The map $E$ is linear in $v$, since each $\varphi$ is linear: $\operatorname{ev}_{u + v}(\varphi) = \varphi(u) + \varphi(v)$, and similarly for multiples.

::: proposition prop:dual-evaluation-injective (The evaluation map is one to one)
For every vector space $V$, of any dimension, the evaluation map $E \colon V \to V^{**}$ is one to one. Equivalently, for each $v \neq 0$ there is a functional $\varphi$ with $\varphi(v) \neq 0$.
:::

::: proof
The two statements say the same thing, since $E(v) = 0$ means $\varphi(v) = 0$ for all $\varphi$. Let $v \neq 0$. The set $\{v\}$ is independent, so it is part of a basis of $V$ by @thm:fld-basis-exists. By @thm:fld-free-on-basis there is a functional with the value 1 on $v$ and 0 on the other vectors of the basis.
:::

::: lean prop:dual-evaluation-injective
:::

In infinite dimension the proof uses Zorn's lemma, through the existence of a basis. For $V = F[x]$ no choice is needed: a nonzero polynomial has a nonzero coefficient, and the functional that reads it does the job.

::: theorem thm:dual-double-dual (The double dual)
If $V$ is finite-dimensional, the evaluation map $E \colon V \to V^{**}$ is an isomorphism.
:::

::: proof
By @thm:dual-basis twice, $\dim V^{**} = \dim V^{*} = \dim V$. By @prop:dual-evaluation-injective, $E$ is one to one, so its kernel is 0. By rank-nullity, its image has dimension $\dim V$, so $E$ is onto.
:::

::: lean thm:dual-double-dual
:::

## No basis needed

The theorem says more than $V \cong V^{**}$. Any two spaces of the same finite dimension are isomorphic, and $V \cong V^{*}$ holds as well, by $b_i \mapsto \varphi_i$. The point is that $E$ is defined without a basis, while the map $V \to V^{*}$ is not. @fig:dual-double-dual shows the three spaces and the three maps.

::: figure fig:dual-double-dual {fig=a2-dual-double-dual width=0.8}
The space $V$, its dual $V^{*}$ and its double dual $V^{**}$. The map $v \mapsto \operatorname{ev}_v$ along the bottom needs no choice. The dashed maps $V \to V^{*}$ and $V^{*} \to V^{**}$, which send a basis to its dual basis, need a basis, and they change when the basis changes.
:::

::: example ex:dual-iso-depends (The map from V to its dual depends on the basis)
In $\mathbb{R}^2$, the standard basis sends $e_1$ to the functional $x$. Now take the basis $b_1 = (2, 1)$, $b_2 = (1, 1)$ of @ex:dual-skew, with dual basis $\varphi_1 = x - y$, $\varphi_2 = -x + 2y$. The map $b_i \mapsto \varphi_i$ sends $e_1 = b_1 - b_2$ to $\varphi_1 - \varphi_2 = 2x - 3y$. Two bases give two different functionals for the same vector $e_1$.
:::

With $E$ this cannot happen. Take any basis $b_1, \dots, b_n$ of $V$, its dual basis $\varphi_1, \dots, \varphi_n$, and the dual basis of that, a basis of $V^{**}$. The evaluation map has $E(b_i)(\varphi_j) = \varphi_j(b_i) = \delta_{ij}$, so it sends $b_i$ to the $i$-th vector of that basis of $V^{**}$. In these coordinates its matrix is $I$, for every basis. Mathematicians call a map like $E$ natural: it commutes with all isomorphisms, a notion that category theory makes precise.

In finite dimension we therefore identify $v$ with $\operatorname{ev}_v$ and write $V^{**} = V$. Then a vector is a functional on functionals: $v(\varphi) = \varphi(v)$. The two spaces $V$ and $V^{*}$ play equal roles, and each statement about $V$ and $V^{*}$ has a mirror statement with the roles exchanged. The next sections use this often.

## Infinite dimension

::: proposition prop:dual-double-dual-infinite (The evaluation map is not onto in infinite dimension)
If $V$ is infinite-dimensional, the evaluation map $E \colon V \to V^{**}$ is not onto.
:::

::: proof
Let $(b_i)_{i \in I}$ be a basis of $V$, with $I$ infinite, and let $\varphi_i$ be the coordinate functionals. Let $\sigma$ be the sum of all coordinates, $\sigma(v) = \sum_i \varphi_i(v)$. Each $v$ has only finitely many nonzero coordinates, so the sum is finite, and $\sigma$ is a functional. It is not in the span $U$ of the $\varphi_i$. A finite combination of the $\varphi_i$ is 0 on each $b_j$ with $j$ outside a finite set, while $\sigma(b_j) = 1$.

So the family $(\varphi_i)_{i \in I}$ together with $\sigma$ is independent in $V^{*}$. Extend it to a basis of $V^{*}$ (@thm:fld-basis-exists). By @thm:fld-free-on-basis there is a $\theta$ in $V^{**}$ with $\theta(\varphi_i) = 0$ for all $i$ and $\theta(\sigma) = 1$. Suppose $\theta = \operatorname{ev}_v$. Then $\varphi_i(v) = 0$ for all $i$, so all coordinates of $v$ are 0 and $v = 0$. But $\operatorname{ev}_0(\sigma) = 0 \neq 1$. So $\theta$ is not in the image of $E$.
:::

::: lean prop:dual-double-dual-infinite
:::

For $V = F[x]$ the functional $\sigma$ is $\operatorname{ev}_1$ of @ex:dual-polys-not-basis. The element $\theta$ of $V^{**}$ in the proof cannot be written down: it comes from Zorn's lemma. This is typical of the duals of infinite-dimensional spaces in pure algebra. Analysis uses a smaller dual, the continuous functionals on a normed space. For many spaces of analysis that dual has a double dual equal to the space again, but that is a different theorem, about a different dual.

::: check chk:dual-double-dual
1. In $V = \mathbb{R}^2$, the vector $v = (1, 2)$ gives $\operatorname{ev}_v$ in $V^{**}$. Find $\operatorname{ev}_v(\varphi)$ for $\varphi(x, y) = 3x - y$.
2. Why does the proof of @thm:dual-double-dual fail for $V = F[x]$?
3. Is $\operatorname{ev}_v + \operatorname{ev}_w = \operatorname{ev}_{v + w}$? Which property of $E$ is this?
:::
