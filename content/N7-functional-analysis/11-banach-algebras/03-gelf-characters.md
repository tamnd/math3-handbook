---
title: Characters
---

The evaluation $f \mapsto f(s)$ at a point $s$ of $K$ is a linear map on $C(K)$ that respects products. Gelfand's idea is to find such maps on each commutative Banach algebra, and to treat them as the points of a space. In this section $A$ is a commutative Banach algebra with unit.

::: definition def:gelf-character (Character)
A **character** of $A$ is a linear map $\varphi \colon A \to \mathbb{C}$, not identically $0$, with $\varphi(a b) = \varphi(a) \varphi(b)$ for all $a, b \in A$.
:::

::: lean def:gelf-character
:::

On $\ell^1(\mathbb{Z})$ the map $\varphi(x) = \sum_n x_n$ is a character, since the sum of the convolution @eq:gelf-convolution is the product of the sums. In terms of $W$, this is the evaluation at $t = 0$. The next result shows that characters are bounded, with no hypothesis of continuity.

::: lemma lem:gelf-character-norm (Characters have norm 1)
Let $\varphi$ be a character of $A$. Then $\varphi(1) = 1$, $\varphi(a) \in \sigma(a)$ for each $a \in A$, and $\varphi$ is bounded with $\lVert \varphi \rVert = 1$.
:::

::: proof
Take $a$ with $\varphi(a) \ne 0$. From $\varphi(a) = \varphi(a 1) = \varphi(a) \varphi(1)$ we get $\varphi(1) = 1$. If $b$ is invertible, then $1 = \varphi(b) \varphi(b^{-1})$, so $\varphi(b) \ne 0$. Now $\varphi(\varphi(a) - a) = \varphi(a) - \varphi(a) = 0$, so $\varphi(a) - a$ is not invertible, and $\varphi(a) \in \sigma(a)$. By @prop:gelf-spectrum, $|\varphi(a)| \le \lVert a \rVert$. So $\lVert \varphi \rVert \le 1$, and $\varphi(1) = 1 = \lVert 1 \rVert$ gives equality.
:::

::: lean lem:gelf-character-norm
:::

## Ideals

An ideal of $A$ is a linear subspace $J$ with $a j \in J$ for all $a \in A$ and $j \in J$. It is proper if $J \ne A$. A maximal ideal is a proper ideal that lies in no larger proper ideal. A proper ideal contains no invertible element $u$, since otherwise $a = (a u^{-1}) u \in J$ for each $a$. So a proper ideal does not meet the open ball of radius $1$ about $1$, by part 1 of @prop:gelf-units-open. Its closure is again an ideal, and it is proper, since it does not contain $1$. So each maximal ideal is closed.

For a character $\varphi$, the kernel $\ker \varphi$ is an ideal. It is proper, since $\varphi(1) = 1$. For $C(K)$ and the evaluation at $s$, the kernel is the ideal of the functions that vanish at $s$.

::: proposition prop:gelf-maximal (Characters and maximal ideals)
1. The map $\varphi \mapsto \ker \varphi$ is a bijection from the characters of $A$ onto the maximal ideals of $A$.
2. Each proper ideal of $A$ lies in a maximal ideal. So $a \in A$ is invertible if and only if $\varphi(a) \ne 0$ for each character $\varphi$.
:::

::: proof
For part 1, let $\varphi$ be a character. Each $a$ is $a = (a - \varphi(a) 1) + \varphi(a) 1$ with $a - \varphi(a) 1 \in \ker \varphi$. So $A = \ker \varphi + \mathbb{C} 1$. An ideal $J$ that contains $\ker \varphi$ and an element $b$ with $\varphi(b) \ne 0$ also contains $1 = (b - (b - \varphi(b) 1)) / \varphi(b)$. So $J = A$, and $\ker \varphi$ is maximal. If $\ker \varphi = \ker \psi$, then $a - \varphi(a) 1 \in \ker \psi$, so $\psi(a) = \varphi(a)$. The map is one to one.

Let $J$ be a maximal ideal. It is closed, so the quotient $A / J$ is a Banach space with the quotient norm, by @thm:bsp-quotient-banach. The product $(a + J)(b + J) = a b + J$ is well defined, since $J$ is an ideal. For $j, k \in J$, $(a + j)(b + k) \in a b + J$, so $\lVert a b + J \rVert \le \lVert a + j \rVert \lVert b + k \rVert$. Take the infimum over $j$ and $k$: the quotient norm satisfies the inequality of @def:gelf-banach-algebra. Also $\lVert 1 + J \rVert \le \lVert 1 \rVert = 1$, and $1 + J \ne 0$ satisfies $\lVert 1 + J \rVert \le \lVert 1 + J \rVert^2$. So $\lVert 1 + J \rVert = 1$, and $A / J$ is a commutative Banach algebra with unit.

Let $a \notin J$. The set $J + a A$ is an ideal that is larger than $J$, so it is $A$, and $1 = j + a b$ for some $j \in J$ and $b \in A$. Then $(a + J)(b + J) = 1 + J$. So each nonzero element of $A / J$ is invertible, and @thm:gelf-mazur gives $A / J = \{ z (1 + J) \}$. Let $\varphi(a)$ be the number with $a + J = \varphi(a) (1 + J)$. Then $\varphi$ is linear and multiplicative, $\varphi(1) = 1$, and $\ker \varphi = J$.

For part 2, let $J_0$ be a proper ideal. The proper ideals that contain $J_0$, ordered by inclusion, have the property that each chain has an upper bound, its union. The union is proper, since it does not contain $1$. Zorn's lemma gives a maximal element, which is a maximal ideal. If $a$ is not invertible, then $a A$ is an ideal that does not contain $1$. It lies in a maximal ideal $\ker \varphi$, so $\varphi(a) = 0$. Conversely, if $a$ is invertible, then $\varphi(a) \ne 0$ by the proof of @lem:gelf-character-norm.
:::

::: lean prop:gelf-maximal
:::

## The character space

::: definition def:gelf-character-space (Character space)
The **character space** $\Delta(A)$ of $A$ is the set of the characters of $A$, with the weak-star topology of $A^*$ (@def:wtop-weak-star). By @prop:gelf-maximal it is in bijection with the set of the maximal ideals, and it is also called the **maximal ideal space** of $A$.
:::

::: lean def:gelf-character-space
:::

A net $(\varphi_\alpha)$ of characters converges to $\varphi$ in $\Delta(A)$ exactly when $\varphi_\alpha(a) \to \varphi(a)$ for each $a \in A$. This gives the set of the characters of a commutative Banach algebra the weak-star topology, and the Banach-Alaoglu theorem makes it a compact space.

::: theorem thm:gelf-compact-space (The character space is compact)
The character space $\Delta(A)$ is a nonempty compact Hausdorff space.
:::

::: proof
By @lem:gelf-character-norm, $\Delta(A)$ lies in the closed unit ball of $A^*$. This ball is weak-star compact by @thm:wtop-alaoglu, whose proof for complex scalars uses discs in place of intervals. Let $\psi$ lie in the weak-star closure of $\Delta(A)$. For fixed $a, b$, the maps $\varphi \mapsto \varphi(a b) - \varphi(a) \varphi(b)$ and $\varphi \mapsto \varphi(1)$ are weak-star continuous on $A^*$. They take the values $0$ and $1$ on $\Delta(A)$, so they take the same values at $\psi$. Thus $\psi$ is multiplicative and $\psi(1) = 1$, so $\psi \in \Delta(A)$. So $\Delta(A)$ is a closed subset of a compact space, and it is compact. The weak-star topology is Hausdorff (Section 7.4). The ideal $\{0\}$ is proper, so by @prop:gelf-maximal it lies in a maximal ideal, and there is a character.
:::

::: lean thm:gelf-compact-space
:::

## The characters of C(K)

For $s \in K$, let $\delta_s(f) = f(s)$ on $C(K)$. Each $\delta_s$ is a character. There are no others.

::: proposition prop:gelf-ck-characters (The characters of $C(K)$)
Let $K$ be a compact Hausdorff space. The characters of $C(K)$ are the evaluations $\delta_s$, $s \in K$, and $s \mapsto \delta_s$ is a homeomorphism of $K$ onto $\Delta(C(K))$.
:::

::: proof
Let $\varphi$ be a character, and $J = \ker \varphi$. Suppose that for each $s \in K$ some $f_s \in J$ has $f_s(s) \ne 0$. The open sets $\{ f_s \ne 0 \}$ cover $K$, so finitely many of them, for $s_1, \dots, s_m$, cover it. The function $g = \sum_i \overline{f_{s_i}} \, f_{s_i} = \sum_i |f_{s_i}|^2$ lies in $J$ and is positive on $K$. So $g$ is invertible in $C(K)$, which is impossible in a proper ideal. Hence there is an $s$ with $f(s) = 0$ for each $f \in J$, so $J \subseteq \ker \delta_s$. Both ideals are maximal, so $J = \ker \delta_s$ and $\varphi = \delta_s$ by @prop:gelf-maximal. The map $s \mapsto \delta_s$ is a homeomorphism onto its image by @prop:wtop-dirac, and its image is all of $\Delta(C(K))$.
:::

::: lean prop:gelf-ck-characters
:::

So the space $K$ can be read off the algebra $C(K)$. @fig:gelf-characters shows the copy of $K = [0, 1]$ in the dual. Each functional $\varphi$ is drawn as the point $(\varphi(u_1), \varphi(u_2))$, with $u_1(s) = s$ and $u_2(s) = s^2$.

::: figure fig:gelf-characters {fig=n7-gelf-characters width=0.95}
Left: the functions $u_1(s) = s$ and $u_2(s) = s^2$ on $K = [0, 1]$, with a point $s$. Right: the functionals on $C[0, 1]$ drawn by their values at $u_1$ and $u_2$. The characters $\delta_s$ give the arc $(s, s^2)$, a copy of $K$. The functional $u \mapsto \int_0^1 u \, ds$ has norm $1$ and gives the point $(\frac12, \frac13)$ off the arc. It is not a character.
:::

The integral is not multiplicative, since $\int_0^1 s^2 \, ds = \frac13$ and $\big( \int_0^1 s \, ds \big)^2 = \frac14$. In the figure, the multiplicative condition $\varphi(u_2) = \varphi(u_1)^2$ is the parabola itself.

::: check chk:gelf-characters
1. Show that the kernel of a character is closed, with no use of @lem:gelf-character-norm.
2. Find the maximal ideal of $C[0, 1]$ that contains $f(s) = s - \frac12$.
3. Is the ideal of the $f \in C[0, 1]$ that vanish on $[0, \frac12]$ maximal?
:::
