---
title: Annihilators
---

A subspace $W$ of $V$ can be described from the inside, by vectors that span it, or from the outside, by the functionals that vanish on it. The plane $x + y + z = 0$ in $\mathbb{R}^3$ is given from the outside: it is the set where one functional is zero. This section studies the outside description.

## The annihilator of a subspace

::: definition def:dual-annihilator (Annihilator)
Let $W$ be a subspace of $V$. The **annihilator** of $W$ is the set of the functionals that are zero on $W$:
$$ W^0 = \{ \varphi \in V^{*} : \varphi(w) = 0 \text{ for all } w \in W \} . $$
:::

::: lean def:dual-annihilator
:::

$W^0$ is a subspace of $V^{*}$: if $\varphi$ and $\psi$ are zero on $W$, so are $\varphi + \psi$ and $c\varphi$. Two cases are clear: $\{0\}^0 = V^{*}$, and $V^0 = \{0\}$. The larger the subspace, the more conditions a functional must meet, so the smaller the annihilator: if $W_1 \subseteq W_2$, then $W_2^0 \subseteq W_1^0$.

::: example ex:dual-annihilator-line (The annihilator of a line in R^3)
Let $L$ be the line spanned by $w = (1, 1, 1)$ in $\mathbb{R}^3$. A functional $\varphi(x, y, z) = ax + by + cz$ vanishes on $L$ exactly when $\varphi(w) = a + b + c = 0$. So $L^0$ is the plane $a + b + c = 0$ in the space of rows $(a, b, c)$. It has dimension 2, with the basis $\varphi_1 = x - y$ and $\varphi_2 = y - z$. The kernels of $\varphi_1$ and $\varphi_2$ are two planes through $L$, and $L$ is their intersection.
:::

@fig:dual-annihilator draws both sides of the example. On the left are the line and two of the planes that contain it. On the right is the plane $L^0$ of the functionals. Each point of $L^0$ is a functional whose kernel is a plane through $L$.

::: figure fig:dual-annihilator {fig=a2-dual-annihilator width=1}
A line and its annihilator. (a) The line $L$ spanned by $(1, 1, 1)$ in $V = \mathbb{R}^3$, and the kernels of $\varphi_1 = x - y$ and $\varphi_2 = y - z$, two planes that contain $L$. (b) The plane $L^0$ of the functionals $ax + by + cz$ with $a + b + c = 0$, drawn in the coordinates $(a, b, c)$ of $V^{*}$, with the points $\varphi_1$ and $\varphi_2$.
:::

## The dimension of the annihilator

In the example, $\dim L + \dim L^0 = 1 + 2 = 3$. This holds for every subspace of a finite-dimensional space. The cleanest proof goes through the quotient $V/W$.

::: theorem thm:dual-annihilator-dimension (The dimension of an annihilator)
Let $W$ be a subspace of $V$, and let $q \colon V \to V/W$ be the quotient map. Then $\psi \mapsto \psi \circ q$ is an isomorphism
$$ (V/W)^{*} \cong W^0 . $$
If $V$ is finite-dimensional, then
$$ \dim W + \dim W^0 = \dim V . $$ {#eq:dual-annihilator-dimension}
:::

::: proof
For $\psi$ in $(V/W)^{*}$, the functional $\psi \circ q$ is zero on $W$, since $q$ is. So the map $\psi \mapsto \psi \circ q$ goes into $W^0$, and it is linear. It is one to one: if $\psi \circ q = 0$, then $\psi$ is zero on every coset $q(v)$, so $\psi = 0$. It is onto: a functional $\varphi$ that is zero on $W$ factors as $\varphi = \bar{\varphi} \circ q$ by @thm:quo-universal. In finite dimension, @thm:dual-basis and @thm:quo-dimension give $\dim W^0 = \dim (V/W)^{*} = \dim V/W = \dim V - \dim W$.
:::

::: lean thm:dual-annihilator-dimension
:::

A basis of $W^0$ is easy to write down from a suitable basis of $V$. Extend a basis $b_1, \dots, b_k$ of $W$ to a basis $b_1, \dots, b_n$ of $V$, and let $\varphi_1, \dots, \varphi_n$ be the dual basis. Then $\varphi_{k+1}, \dots, \varphi_n$ is a basis of $W^0$. A level 3 exercise asks for the proof. In @ex:dual-annihilator-line, the basis $(1, 1, 1)$, $(0, 1, 1)$, $(0, 0, 1)$ of $\mathbb{R}^3$ has the dual basis $x$, $y - x$, $z - y$, and the last two span $L^0$.

## Subspaces of V and of its dual

The annihilator turns subspaces of $V$ into subspaces of $V^{*}$. In the other direction, a set $S$ of functionals has a common zero set
$$ Z(S) = \{ v \in V : \varphi(v) = 0 \text{ for all } \varphi \in S \} , $$
a subspace of $V$. For a set of rows, $Z(S)$ is the solution set of the homogeneous system with these rows. In finite dimension the two operations undo each other.

::: proposition prop:dual-annihilator-match (Subspaces of V and of its dual match)
Let $V$ have dimension $n$. Then $W \mapsto W^0$ is a one to one match of the subspaces of $V$ with the subspaces of $V^{*}$. Its inverse is $U \mapsto Z(U)$. It reverses inclusion, it sends dimension $k$ to dimension $n - k$, and
$$ (W_1 + W_2)^0 = W_1^0 \cap W_2^0 , \qquad (W_1 \cap W_2)^0 = W_1^0 + W_2^0 . $$
:::

::: proof
First, $Z(W^0) = W$. Each vector of $W$ is a common zero of $W^0$, so $W \subseteq Z(W^0)$. If $v \notin W$, then $v + W \neq 0$ in $V/W$. By @prop:dual-evaluation-injective, applied to $V/W$, some $\psi$ in $(V/W)^{*}$ has $\psi(v + W) \neq 0$. Then $\psi \circ q$ lies in $W^0$ and is not zero at $v$, so $v \notin Z(W^0)$.

Next, $Z(U)^0 = U$ for each subspace $U$ of $V^{*}$. Each functional of $U$ vanishes on $Z(U)$, so $U \subseteq Z(U)^0$. For the dimensions, apply @thm:dual-annihilator-dimension to $U$ inside $V^{*}$: $\dim U^0 = n - \dim U$, where $U^0$ lies in $V^{**}$. The evaluation map $E$ of @thm:dual-double-dual is an isomorphism, and $E(v)$ lies in $U^0$ exactly when $v$ lies in $Z(U)$. So $\dim Z(U) = n - \dim U$, and by @eq:dual-annihilator-dimension $\dim Z(U)^0 = \dim U$. A subspace of $Z(U)^0$ with the same dimension is all of it.

So the two maps are inverse to each other. A functional vanishes on $W_1 + W_2$ exactly when it vanishes on $W_1$ and on $W_2$, which gives the first formula. The second is a level 3 exercise.
:::

::: lean prop:dual-annihilator-match
:::

The proposition is a dictionary. A subspace of dimension $k$ in $V$ is the same thing as a subspace of dimension $n - k$ in $V^{*}$: the space of the equations that cut it out. Lines in $\mathbb{R}^3$ match planes of functionals, and planes match lines of functionals. Large subspaces of $V$ need few equations.

::: pitfall pit:dual-annihilator-not-complement (The annihilator is not the orthogonal complement)
In $\mathbb{R}^n$ with the dot product, the rows of $W^0$ have the same entries as the vectors of the orthogonal complement $W^{\perp}$ of A1. Still, $W^0$ lives in $V^{*}$ and $W^{\perp}$ lives in $V$. Over $\mathbb{F}_2$, the line $W$ spanned by $(1, 1)$ has $W^{\perp} = W$, since $(1, 1) \cdot (1, 1) = 0$, so $W \cap W^{\perp} \neq 0$. The annihilator has no such problem. $W^0$ is the line of the functional $x + y$ in $V^{*}$, and the dimension formula holds over every field. The question of $W \cap W^0$ does not arise, since the two live in different spaces.
:::

::: check chk:dual-annihilators
1. Find a basis of the annihilator of the plane $W = \{(x, y, z) : x - 2y + z = 0\}$ in $\mathbb{R}^3$.
2. Let $W$ be the span of $(1, 0, 1, 0)$ and $(0, 1, 0, 1)$ in $\mathbb{R}^4$. What is $\dim W^0$?
3. What are $\{0\}^0$ and $V^0$, and how does the dimension formula read for them?
:::
