---
title: The space of Lagrangian subspaces
---

In the plane the Lagrangian subspaces are the lines through $0$. A line that turns by the angle $\pi$ is back at its start, so the set of all lines is a circle, and each loop of lines makes a whole number of half turns. This section finds the same integer for loops of Lagrangian subspaces in all dimensions. Chapter 12 uses such numbers to grade the periodic orbits of a Hamiltonian system.

## Lagrangian subspaces and unitary matrices

::: definition def:slin-lagrangian-grassmannian (Lagrangian Grassmannian)
The **Lagrangian Grassmannian** $\Lambda(n)$ is the set of all Lagrangian subspaces of $(\mathbb{R}^{2n}, \omega_0)$.
:::

Let $u_1, \dots, u_n$ be an orthonormal basis of a Lagrangian subspace $L$, for the usual inner product. By @eq:slin-hermitian the Hermitian product of $u_j$ and $u_k$ is $\delta_{jk} - i \cdot 0$. So the $u_j$ are the columns of a unitary matrix $u$, and $L = u\mathbb{R}^n$. Conversely $u\mathbb{R}^n$ is Lagrangian for each $u \in U(n)$, because $u$ is symplectic. If $u\mathbb{R}^n = \mathbb{R}^n$, then the columns of $u$ are real and $u \in O(n)$. So $U(n)$ acts transitively on $\Lambda(n)$, and the stabilizer of $\mathbb{R}^n$ is $O(n)$.

To get a smooth structure, we describe $L$ by the matrix $\Pi_L$ of the orthogonal projection onto $L$. The orthogonal complement of $L$ is $J_0L$, by @eq:slin-hermitian. We write $L_A = \{ x + iAx : x \in \mathbb{R}^n \}$ for the graph of a symmetric matrix $A$ (@ex:slin-graphs).

::: proposition prop:slin-lagrangian-grassmannian (The manifold of Lagrangian subspaces) {lean="none: Mathlib has no quotient manifolds of Lie groups"}
The set of the matrices $\Pi_L$ with $L \in \Lambda(n)$ is a compact connected submanifold of the space of the symmetric $2n \times 2n$ matrices. Its dimension is $n(n + 1)/2$. The group $U(n)$ acts smoothly and transitively on it, so $\Lambda(n) = U(n)/O(n)$. The map $A \mapsto L_A$ is a chart of the open set of all $L$ with $L \cap i\mathbb{R}^n = 0$.
:::

::: proof
For $u \in U(n)$ we have $\Pi_{uL} = u\,\Pi_L\,u^{-1}$. So the set is the orbit of one matrix under a compact and connected group, and it is compact and connected.

If $L \cap i\mathbb{R}^n = 0$, then $L$ projects isomorphically to $\mathbb{R}^n$, and $L = L_A$ with a symmetric $A$. Let $\Pi_{11}$ be the upper left block of $\Pi_L$, and $\Pi_{21}$ the lower left one. For $L = L_A$ they are $(1 + A^2)^{-1}$ and $A(1 + A^2)^{-1}$. So $A = \Pi_{21}\Pi_{11}^{-1}$, and $A \mapsto \Pi_{L_A}$ is smooth with a smooth inverse.

The image is the set of all $\Pi_L$ for which $\Pi_{11}$ is invertible, an open subset. Indeed, let $\Pi_{11}x = 0$ with $x \ne 0$. Then $|\Pi_L(x, 0)|^2 = \langle \Pi_L(x, 0), (x, 0) \rangle = 0$, so $(x, 0)$ is orthogonal to $L$ and lies in $J_0L$. Then $(0, x) = J_0(x, 0)$ lies in $L$, and $L \cap i\mathbb{R}^n \ne 0$. So the set of all $\Pi_L$ is an embedded submanifold near $\Pi_{\mathbb{R}^n}$, with the dimension of the space of the symmetric $n \times n$ matrices. The maps $\Pi \mapsto u\,\Pi\,u^{-1}$ carry this to every other point. Now @thm:lgp-homogeneous identifies the orbit with $U(n)/O(n)$.
:::

For $n = 1$ this is the circle of all lines, and for $n = 2$ the dimension is $3$.

## The square of the determinant

If $u\mathbb{R}^n = u'\mathbb{R}^n$, then $u' = ur$ with $r \in O(n)$, so $\det u' = \pm\det u$. The square does not see the sign. So
$$ \rho(L) = \det(u)^2 , \qquad L = u\mathbb{R}^n , $$ {#eq:slin-rho}
is a continuous map $\rho \colon \Lambda(n) \to S^1$. If the columns of the complex matrix $Z$ are any real basis of $L$, then $Z = uG$ with a real invertible $G$. This gives $\rho(L) = \det(Z)^2/|\det Z|^2$, which is good for computing.

::: theorem thm:slin-maslov (Loops of Lagrangian subspaces) {lean="none: Mathlib does not have the fundamental group of the unitary group"}
The map $\rho$ induces an isomorphism $\pi_1(\Lambda(n), \mathbb{R}^n) \to \pi_1(S^1, 1) \cong \mathbb{Z}$ for each $n \ge 1$.
:::

::: proof
The loop $e^{\pi it}\mathbb{R} \oplus \mathbb{R}^{n-1}$ with $0 \le t \le 1$ has $\rho = e^{2\pi it}$, so the homomorphism is onto.

Let $L(t)$ be a loop at $\mathbb{R}^n$. We first find a path $u(t)$ in $U(n)$ with $u(0) = I$ and $u(t)\mathbb{R}^n = L(t)$. The matrix $s(L_A) = (1 + iA)(1 + A^2)^{-1/2}$ is unitary, it depends continuously on $L_A$, and it maps $\mathbb{R}^n$ onto $L_A$. Let $\Lambda_0$ be the domain of this chart. The sets $v\Lambda_0$ with $v \in U(n)$ are open and cover $\Lambda(n)$. So there are times $0 = t_0 < \dots < t_N = 1$ such that $L$ maps $[t_{k-1}, t_k]$ into a set $v_k\Lambda_0$. On this interval $v_ks(v_k^{-1}L(t))$ is a path as wanted. We multiply it from the right by a constant element of $O(n)$, so that it begins where the path before it ends.

Now let $\rho \circ L$ have the degree $0$. Then $\det u(t) = e^{2\pi i\theta(t)}$ with $\theta(0) = 0$, and $\rho(L(t)) = e^{4\pi i\theta(t)}$ gives $\theta(1) = 0$. So $u(1) \in O(n)$ has the determinant $1$. The group $SO(n)$ is connected: by @cor:spec-real-normal-form each element is a block matrix of plane rotations in some orthonormal basis, and we can turn the angles to $0$. Two eigenvalues $-1$ count as a rotation by $\pi$. Let $r(t)$ be a path in $SO(n)$ from $I$ to $u(1)^{-1}$. Then $u(t)r(t)$ is a loop at $I$ in $U(n)$, it also satisfies $u(t)r(t)\mathbb{R}^n = L(t)$, and its determinant $e^{2\pi i\theta(t)}$ has the degree $0$. By @thm:slin-pi1 it is homotopic to a constant loop. The images of $\mathbb{R}^n$ under this homotopy shrink the loop $L$.
:::

We define the Maslov index $\mu(L)$ of a loop $L \colon [0, 1] \to \Lambda(n)$ as the degree of $\rho \circ L$.

::: proposition prop:slin-maslov-rules (Rules for the index) {lean="none: Mathlib does not have the fundamental group of the unitary group"}
1. Two loops in $\Lambda(n)$ are homotopic through loops exactly if they have the same index.
2. For loops $L$ in $\Lambda(m)$ and $L'$ in $\Lambda(n)$, the loop $L \oplus L'$ in $\Lambda(m + n)$ has the index $\mu(L) + \mu(L')$.
3. If $P$ is a loop in $\operatorname{Sp}(2n)$ and $L$ is a loop in $\Lambda(n)$, then $\mu(PL) = \mu(L) + 2\mu(P)$.
:::

::: proof
The degree does not change in a homotopy. Conversely, a path in $U(n)$ that brings $L(0)$ to $\mathbb{R}^n$ moves the loop $L$ to a loop at $\mathbb{R}^n$ with the same index, and then @thm:slin-maslov applies. This is rule 1. For rule 2 a unitary matrix for $L \oplus L'$ has the blocks $u$ and $u'$, so $\rho(L \oplus L') = \rho(L)\rho(L')$. For rule 3 the retraction @eq:slin-retraction gives a homotopy from $PL$ to $UL$, where $U$ is the unitary part of $P$. If $L = u\mathbb{R}^n$, then $UL = (Uu)\mathbb{R}^n$ and $\rho(UL) = \det(U)^2\rho(L)$. The degree of $\det(U)^2$ is $2\mu(P)$.
:::

::: example ex:slin-loops (Loops with a small index)
The line $e^{\pi it}\mathbb{R}$ turns counterclockwise by $\pi$ and has the index $1$. If it turns clockwise, the index is $-1$. A line that swings to one side and back has the index $0$ (@fig:slin-maslov). In $\mathbb{C}^2$ the loop $e^{\pi it}\mathbb{R} \oplus \mathbb{R}$ has the index $1$. The loop $e^{\pi it}\mathbb{R}^2$ has $\rho = e^{4\pi it}$ and the index $2$, the sum of two half turns. By rule 3 a loop $P(t)\mathbb{R}^n$ with $P$ a loop in $\operatorname{Sp}(2n)$ has an even index.
:::

::: figure fig:slin-maslov {fig=g16-slin-maslov width=1.0}
Two loops of lines in the plane and the values of $\rho$ on the unit circle. (a) The line turns counterclockwise by $\pi$, and (b) $\rho$ runs around the circle once, so the index is $1$. (c) The line swings to both sides and comes back. (d) The value $\rho$ moves on an arc and returns, and the index is $0$. The numbers $0, 1, \dots$ give the order of the positions.
:::

::: check chk:slin-lagrangian-grassmannian
1. Find $\rho$ for the line spanned by $1 + i$ in $\mathbb{C}$ and for the subspace $i\mathbb{R}^2$ of $\mathbb{C}^2$.
2. Find the index of the loop $e^{2\pi it}\mathbb{R} \oplus e^{-\pi it}\mathbb{R}$, $0 \le t \le 1$.
3. What is the dimension of $\Lambda(3)$?
4. The flow of $\pi|z|^2$ on $\mathbb{R}^{2n}$ moves $\mathbb{R}^n$ in a loop for $0 \le t \le 1$. Find its index in two ways.
:::
