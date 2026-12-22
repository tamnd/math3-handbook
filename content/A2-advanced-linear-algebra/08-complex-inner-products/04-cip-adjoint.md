---
title: The adjoint
---

For a complex matrix $A$, formula @eq:cip-move moves $A$ from one slot of the inner product to the other: $\langle Az, w \rangle = \langle z, A^*w \rangle$. This section does the same for a linear map $T : V \to W$ of finite-dimensional complex inner product spaces. The adjoint $T^*$ goes back from $W$ to $V$, and in orthonormal bases its matrix is the conjugate transpose. The rest of the chapter, and Chapter 9, classifies operators by how $T$ and $T^*$ relate.

## Existence

Fix $w$ in $W$. The map $v \mapsto \langle w, Tv \rangle$ is a linear functional on $V$, since $T$ is linear and the second slot is linear. By @thm:cip-riesz it has a Riesz vector in $V$. We call that vector $T^*w$.

::: theorem thm:cip-adjoint-exists (Existence of the adjoint)
Let $V$ and $W$ be finite-dimensional complex inner product spaces and let $T : V \to W$ be linear. There is exactly one map $T^* : W \to V$ such that
$$ \langle T^*w, v \rangle = \langle w, Tv \rangle \quad \text{for all } v \text{ in } V \text{ and } w \text{ in } W . $$ {#eq:cip-adjoint}
The map $T^*$ is linear.
:::

::: proof
For each $w$, the Riesz vector of $v \mapsto \langle w, Tv \rangle$ is the only vector that @eq:cip-adjoint allows for $T^*w$. So $T^*$ exists and is unique. For linearity, take $w_1$, $w_2$ in $W$ and a scalar $c$. For every $v$,
$$ \langle T^*(w_1 + cw_2), v \rangle = \langle w_1 + cw_2, Tv \rangle = \langle w_1, Tv \rangle + \overline{c}\,\langle w_2, Tv \rangle = \langle T^*w_1 + cT^*w_2, v \rangle . $$
The two conjugates from the first slot cancel. So $T^*(w_1 + cw_2) = T^*w_1 + cT^*w_2$.
:::

::: lean thm:cip-adjoint-exists
:::

::: definition def:cip-adjoint (Adjoint)
The map $T^*$ of @thm:cip-adjoint-exists is the **adjoint** of $T$.
:::

::: lean def:cip-adjoint
:::

The conjugate of @eq:cip-adjoint gives the same rule with the slots swapped: $\langle v, T^*w \rangle = \langle Tv, w \rangle$.

## The matrix of the adjoint

Let $e_1, \dots, e_n$ be an orthonormal basis of $V$ and $f_1, \dots, f_m$ an orthonormal basis of $W$. By @eq:cip-coordinates, the coordinate $j$ of $Te_k$ is $\langle f_j, Te_k \rangle$, so the matrix $A$ of $T$ has the entries $a_{jk} = \langle f_j, Te_k \rangle$. In the same way the matrix of $T^*$ has the entries
$$ \langle e_j, T^*f_k \rangle = \overline{\langle T^*f_k, e_j \rangle} = \overline{\langle f_k, Te_j \rangle} = \overline{a_{kj}} . $$
So the matrix of $T^*$ is $A^*$, the conjugate transpose of the matrix of $T$. On $\mathbb{C}^n$ with the standard basis this is @eq:cip-move again.

::: pitfall pit:cip-adjoint-basis (A basis that is not orthonormal)
The rule "adjoint means conjugate transpose" holds only in orthonormal bases. On $\mathbb{C}^2$ take the product $\langle z, w \rangle = \overline{z_1}w_1 + 2\overline{z_2}w_2$ of @ex:cip-weighted. Let $Te_1 = 0$ and $Te_2 = e_1$. The conjugate transpose suggests $T^*e_1 = e_2$, but $\langle e_2, e_2 \rangle = 2 \neq 1 = \langle e_1, Te_2 \rangle$. The correct value is $T^*e_1 = \tfrac12 e_2$. First change to an orthonormal basis, here $e_1$ and $e_2/\sqrt2$.
:::

## Rules

The adjoint obeys the rules of the conjugate transpose:
$$ (S + T)^* = S^* + T^*, \quad (cT)^* = \overline{c}\,T^*, \quad (T^*)^* = T, \quad (ST)^* = T^*S^*, \quad I^* = I . $$ {#eq:cip-adjoint-rules}
Each rule follows from the uniqueness in @thm:cip-adjoint-exists. For $ST$, $\langle w, STu \rangle = \langle S^*w, Tu \rangle = \langle T^*S^*w, u \rangle$, so $T^*S^*$ has the property that defines $(ST)^*$. If $T$ is invertible, then $T^*(T^{-1})^* = (T^{-1}T)^* = I^* = I$, so $(T^{-1})^* = (T^*)^{-1}$.

::: check chk:cip-adjoint-scalar
Let $T = 3iI$ on $\mathbb{C}^n$. Find $T^*$, and find the scalars $c$ for which $(cI)^* = cI$.
:::

## Kernels and ranges

A1 showed that the null space of a real matrix is the orthogonal complement of its row space. The adjoint gives this for any linear map $T : V \to W$. A vector $w$ is in $\ker T^*$ if and only if $\langle T^*w, v \rangle = 0$ for every $v$, that is, $\langle w, Tv \rangle = 0$ for every $v$. So
$$ \ker T^* = (\operatorname{range} T)^{\perp}, \qquad \operatorname{range} T^* = (\ker T)^{\perp} , $$ {#eq:cip-kernel-range}
and the same two equations hold with $T$ and $T^*$ swapped. @exr:cip-kernel-range asks you to prove the second equation from the first. @fig:cip-adjoint-diagram draws the four subspaces for a real map of rank 1.

::: figure fig:cip-adjoint-diagram {fig=a2-cip-adjoint-diagram width=0.95}
The four subspaces of the map $T$ of $\mathbb{R}^2$ with the matrix $\frac15\begin{pmatrix} 2 & 4 \\ 1 & 2 \end{pmatrix}$ of rank 1. In $V$ the line $\ker T$ is perpendicular to the line $\operatorname{range} T^*$, and in $W$ the line $\operatorname{range} T$ is perpendicular to $\ker T^*$. The vector $v = (1, 1)$ (coloured) splits as $v_0 + v_1$ with $v_0$ in $\ker T$ and $v_1$ in $\operatorname{range} T^*$, and $Tv = Tv_1 = (1.2, 0.6)$.
:::

With rank-nullity, the second equation shows that $T$ and $T^*$ have the same rank.

## An adjoint on functions

::: example ex:cip-derivative (The derivative on trigonometric polynomials)
Let $V$ be the span of the functions $e_k(x) = e^{ikx}$ for $-N \le k \le N$, with the inner product @eq:cip-integral, and let $D f = f'$. Since $D e_k = ik\,e_k$, the map $D$ sends $V$ into $V$. For $f$ and $g$ in $V$, integration by parts gives
$$ \langle Df, g \rangle = \frac{1}{2\pi}\Big[\overline{f(x)}\,g(x)\Big]_0^{2\pi} - \frac{1}{2\pi}\int_0^{2\pi} \overline{f(x)}\,g'(x)\,dx = -\langle f, Dg \rangle , $$
because $f$ and $g$ have the same values at 0 and $2\pi$. So $D^* = -D$. In the basis $e_{-N}, \dots, e_N$ the matrix of $D$ is diagonal with the entries $ik$, which agrees. The map $-iD$ has $(-iD)^* = i(-D) = -iD$, so it equals its own adjoint. In quantum mechanics $-iD$ is the operator of momentum, and @sec:cip-self-adjoint shows why such an operator has real eigenvalues.
:::

## The adjoint and the dual map

Chapter 3 defined the dual map $T' : W^* \to V^*$ of a linear map $T : V \to W$ by $T'(\psi) = \psi \circ T$ (@def:dual-map). The adjoint is the dual map seen through the Riesz representation. If $\psi = \langle w, \cdot \rangle$, then $T'(\psi)$ is $v \mapsto \langle w, Tv \rangle$, with the Riesz vector $T^*w$. In dual bases the matrix of $T'$ is $A^{\mathsf T}$, and the conjugates of $A^*$ come from the two Riesz maps, which are conjugate linear.
