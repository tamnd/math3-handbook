---
title: Four kinds of subspaces
---

An inner product treats all planes through $0$ alike. A symplectic form does not: the plane of $q_1$ and $p_1$ carries an area form, and on the plane of $q_1$ and $q_2$ the form is zero. This section sorts all subspaces. The tool is the symplectic form of an orthogonal complement. The new result, compared with A2, is a symplectic basis of $V$ that is adapted to a given subspace. In this section $(V, \omega)$ is a symplectic vector space of dimension $2n$.

## The complement for the form

::: definition def:slin-complement (Symplectic complement)
The **symplectic complement** of a subspace $W \subseteq V$ is
$$ W^\omega = \{ v \in V : \omega(v, w) = 0 \text{ for all } w \in W \} . $$ {#eq:slin-complement}
:::

::: proposition prop:slin-complement (Rules for the complement) {lean="none: planned for the Lean file of this chapter"}
Let $W$ and $U$ be subspaces of $V$. Then

1. $\dim W + \dim W^\omega = 2n$ and $W^{\omega\omega} = W$;
2. if $U \subseteq W$, then $W^\omega \subseteq U^\omega$;
3. $(U + W)^\omega = U^\omega \cap W^\omega$ and $(U \cap W)^\omega = U^\omega + W^\omega$.
:::

::: proof
The map $V \to W^*$ that sends $v$ to $\omega(v, \cdot)|_W$ has the kernel $W^\omega$. It is onto: a linear function on $W$ extends to $V$, and each linear function on $V$ is $\omega(v, \cdot)$ for some $v$. So $2n = \dim W^\omega + \dim W$. Each $w \in W$ satisfies $\omega(w, v) = 0$ for all $v \in W^\omega$, so $W \subseteq W^{\omega\omega}$. Both have the dimension $2n - \dim W^\omega$, so they are equal.

Rule 2 and the first half of rule 3 follow from the definition. For the second half apply the first half to $U^\omega$ and $W^\omega$. This gives $(U^\omega + W^\omega)^\omega = U \cap W$, and the complement of both sides is the claim.
:::

So far this is like an orthogonal complement. The difference is that $W \cap W^\omega$ need not be zero. A line $W$ satisfies $W \subset W^\omega$ if $n \ge 1$, since $\omega(v, v) = 0$. The extreme cases have names.

::: definition def:slin-subspaces (Four kinds of subspaces)
A subspace $W$ of $V$ is

- an **isotropic subspace of a symplectic space** if $W \subseteq W^\omega$, that is, if $\omega$ is zero on $W$;
- a **coisotropic subspace** if $W^\omega \subseteq W$;
- a **Lagrangian subspace** if $W = W^\omega$;
- a symplectic subspace if $W \cap W^\omega = 0$, that is, if the restriction of $\omega$ to $W$ is not degenerate.
:::

By @prop:slin-complement an isotropic subspace has the dimension $n$ at most, and a coisotropic one has the dimension $n$ at least. An isotropic subspace is Lagrangian exactly if its dimension is $n$. The complement of an isotropic subspace is coisotropic, and the complement of a symplectic subspace is symplectic. In $\mathbb{R}^{2n}$ the subspace $p = 0$, which we write as $\mathbb{R}^n$, is Lagrangian, and so is the subspace $q = 0$.

::: example ex:slin-graphs (Graphs of symmetric matrices)
Let $A$ be a real $n \times n$ matrix and $L = \{ (x, Ax) : x \in \mathbb{R}^n \}$. Then $\omega_0((x, Ax), (y, Ay)) = \langle x, Ay \rangle - \langle Ax, y \rangle$. So $L$ is Lagrangian exactly if $A$ is symmetric. The graph of the derivative $dS$ of a function has such tangent spaces, because second derivatives are symmetric. This is why Lagrangian subspaces are common in mechanics.
:::

@fig:slin-subspaces shows all kinds of subspaces of $\mathbb{R}^4$. A plane is Lagrangian or symplectic, and there is no third case. The reason is that an alternating form on a plane is zero or not degenerate.

::: figure fig:slin-subspaces {fig=g16-slin-subspaces width=0.9}
The kinds of subspaces of $\mathbb{R}^4$, sorted by the dimension. Each small square stands for a symplectic basis $e_1, f_1$ (upper row) and $e_2, f_2$ (lower row), and the filled cells span the subspace. An arrow joins a kind of subspace to the kind of its symplectic complement.
:::

## A basis that fits a subspace

The restriction of $\omega$ to $W$ is an alternating form, so its rank is an even number $2k$. Its kernel is $W \cap W^\omega$. Let $r$ be the dimension of this kernel, so $\dim W = 2k + r$. The next theorem says that $k$ and $r$ are all that we can know about $W$.

::: theorem thm:slin-adapted-basis (Adapted symplectic bases) {lean="none: Mathlib has no symplectic bases adapted to a subspace"}
Let $W \subseteq V$ be a subspace, let $\omega|_W$ have the rank $2k$, and let $r = \dim(W \cap W^\omega)$. Then $k + r \le n$, and $V$ has a symplectic basis $e_1, \dots, e_n, f_1, \dots, f_n$ with
$$ W = \operatorname{span}(e_1, \dots, e_{k+r}, f_1, \dots, f_k) , \qquad W^\omega = \operatorname{span}(e_{k+1}, \dots, e_n, f_{k+r+1}, \dots, f_n) . $$ {#eq:slin-adapted}
Each symplectic basis of $W$ for the form $\omega|_W$ extends to such a basis of $V$. If $W'$ is a second subspace with the same dimension and the same rank, then a symplectic isomorphism of $V$ maps $W$ onto $W'$.
:::

::: proof
By @thm:form-symplectic-basis the space $W$ has a basis $e_1, \dots, e_k, f_1, \dots, f_k, z_1, \dots, z_r$ that is symplectic for $\omega|_W$, and the $z_j$ span $W \cap W^\omega$. We start from any such basis. Let $S$ be the span of the $e_i$ and $f_i$. It is a symplectic subspace, so $S \cap S^\omega = 0$, and the dimensions give $V = S \oplus S^\omega$. The space $V' = S^\omega$ is symplectic of dimension $2(n - k)$, and it contains the vectors $z_j$. They span an isotropic subspace.

We claim that independent vectors $z_1, \dots, z_r$ of a symplectic space $V'$ with $\omega(z_i, z_j) = 0$ are the first vectors $e$ of a symplectic basis of $V'$. We use induction on $r$, and for $r = 0$ the claim is @thm:form-symplectic-basis. Let $r \ge 1$. There is a linear function on $V'$ with the value $1$ on $z_1$ and $0$ on $z_2, \dots, z_r$. It has the form $\omega(\cdot, f)$ with $f \in V'$, because $\omega$ is not degenerate. The plane $S_1$ of $z_1$ and $f$ is symplectic, and the vectors $z_2, \dots, z_r$ lie in the symplectic space $V' \cap S_1^\omega$. By induction this space has a symplectic basis that starts with them. Together with $z_1$ and $f$ it is the basis that we want.

The claim gives a symplectic basis of $V'$ of the form $e_{k+1} = z_1, \dots, e_{k+r} = z_r, e_{k+r+1}, \dots, e_n, f_{k+1}, \dots, f_n$. So $k + r \le n$, and with the basis of $S$ we have a symplectic basis of $V$. The first formula of @eq:slin-adapted holds. The vectors on the right of the second formula are orthogonal to $W$ for $\omega$, and there are $(n - k) + (n - k - r) = 2n - \dim W$ of them. So they span $W^\omega$.

For the last statement take adapted bases for $W$ and $W'$, with the same $k$ and $r$. The linear map that sends the first basis to the second is symplectic, and it maps $W$ onto $W'$.
:::

In terms of $k$ and $r$ the four kinds are as follows: $W$ is isotropic if $k = 0$, coisotropic if $k + r = n$, Lagrangian if $k = 0$ and $r = n$, and symplectic if $r = 0$. If $W$ is isotropic, then $W \subseteq \operatorname{span}(e_1, \dots, e_n)$. So each isotropic subspace lies in a Lagrangian one.

::: example ex:slin-coordinate-planes (A subspace that is none of the four)
In $\mathbb{R}^6$ let $W$ be spanned by the vectors of $q_1$, $p_1$ and $q_2$. Here $k = 1$, $r = 1$ and $n = 3$. The complement is the span of the vectors of $q_2$, $q_3$ and $p_3$. None of the four conditions holds. In $\mathbb{R}^4$ each subspace is of one of the four kinds, because $k + r \le 2$ leaves only the cases of @fig:slin-subspaces.
:::

## Reduction

A coisotropic subspace $W$ has a smaller symplectic space inside it. The directions of $W^\omega$ are invisible for the form on $W$, so we divide by them. Chapter 6 does the same with the level set of a moment map.

::: proposition prop:slin-reduction (Linear reduction) {lean="none: planned for the Lean file of this chapter"}
Let $W \subseteq V$ be coisotropic with $\dim W = 2n - r$. Then $\bar\omega([v], [w]) = \omega(v, w)$ is a well-defined symplectic form on $\bar V = W/W^\omega$, and $\dim \bar V = 2n - 2r$. If $L \subseteq V$ is Lagrangian, then its image
$$ \bar L = (L \cap W + W^\omega)/W^\omega $$ {#eq:slin-reduced-lagrangian}
is a Lagrangian subspace of $\bar V$.
:::

::: proof
If we add vectors of $W^\omega$ to $v, w \in W$, the value $\omega(v, w)$ does not change. If $\omega(v, w) = 0$ for all $w \in W$, then $v \in W^\omega$ and $[v] = 0$. So $\bar\omega$ is well defined and not degenerate. By @prop:slin-complement $\dim W^\omega = r$, and this gives the dimension.

The form $\bar\omega$ is zero on $\bar L$, because $\omega$ is zero on $L$. The dimension of $\bar L$ is $\dim(L \cap W) - \dim(L \cap W^\omega)$, since $L \cap W \cap W^\omega = L \cap W^\omega$. By rule 3 and $L^\omega = L$ we have $(L \cap W)^\omega = L + W^\omega$. So
$$ \dim(L \cap W) = 2n - \dim(L + W^\omega) = 2n - n - r + \dim(L \cap W^\omega) . $$
This gives $\dim \bar L = n - r$, which is half of $\dim \bar V$.
:::

No condition on the position of $L$ is needed. For example, let $W$ be the hyperplane $p_1 = 0$ of $\mathbb{R}^4$. Then $W^\omega$ is the line of $q_1$, and $\bar V$ is the plane of $q_2$ and $p_2$. The Lagrangian subspace $q_1 = q_2 = 0$ goes to the line of $p_2$, and so does the Lagrangian subspace $p_1 = q_2 = 0$ that contains $W^\omega$.

::: check chk:slin-subspaces
1. Find the symplectic complement of the line spanned by $(1, 0, 0, 1)$ in $\mathbb{R}^4$ with the order $(q_1, q_2, p_1, p_2)$.
2. Is the span of $(1, 0, 0, 1)$ and $(0, 1, 1, 0)$ Lagrangian or symplectic?
3. A subspace $W$ of $\mathbb{R}^{10}$ has the dimension $5$, and $\omega_0|_W$ has the rank $2$. Find $\dim(W \cap W^\omega)$. Can the rank be $3$?
4. Which kinds of subspaces does $\mathbb{R}^2$ have?
:::
