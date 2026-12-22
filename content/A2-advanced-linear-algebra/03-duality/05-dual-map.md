---
title: The dual map
---

A linear map $T \colon V \to W$ moves vectors from $V$ to $W$. It also moves functionals, but in the other direction: a functional on $W$ becomes a functional on $V$ when we apply $T$ first. This section defines this dual map and shows that its matrix is the transpose.

## Definition

::: definition def:dual-map (Dual map)
Let $T \colon V \to W$ be linear. The **dual map** of $T$ is
$$ T' \colon W^{*} \to V^{*}, \qquad T'(\psi) = \psi \circ T . $$
:::

::: lean def:dual-map
:::

The composite $\psi \circ T$ is linear from $V$ to $F$, so it lies in $V^{*}$. The map $T'$ is linear: $(\psi_1 + \psi_2) \circ T = \psi_1 \circ T + \psi_2 \circ T$, and $(c\psi) \circ T = c(\psi \circ T)$. @fig:dual-map-diagram shows the definition as a diagram. Given $\psi$ on $W$, there is one obvious way to get a functional on $V$, and $T'$ is that way.

::: figure fig:dual-map-diagram {fig=a2-dual-map-diagram width=0.85}
The dual map. A functional $\psi$ on $W$ and the map $T$ combine into the functional $\psi \circ T$ on $V$, the curved arrow. The dual map $T'$ is the rule $\psi \mapsto \psi \circ T$, and it goes from $W^{*}$ back to $V^{*}$.
:::

The dual map is also called the transpose of $T$. Many books write $T^{*}$ or $T^{t}$ for it. This volume keeps $T^{*}$ for the adjoint of Chapter 8, a map that needs an inner product.

::: example ex:dual-map-matrix-example (The dual of a map from R^2 to R^3)
Let $T \colon \mathbb{R}^2 \to \mathbb{R}^3$ be $T(x, y) = (x + y, 2y, x)$, and let $\psi(u, v, w) = u - w$ on $\mathbb{R}^3$. Then
$$ T'(\psi)(x, y) = \psi(x + y, 2y, x) = (x + y) - x = y . $$
In rows: $\psi$ is the row $(1, 0, -1)$, and $T'(\psi)$ is the row $(0, 1)$. That is the row of $\psi$ times the matrix of $T$:
$$ \begin{pmatrix} 1 & 0 & -1 \end{pmatrix} \begin{pmatrix} 1 & 1 \\ 0 & 2 \\ 1 & 0 \end{pmatrix} = \begin{pmatrix} 0 & 1 \end{pmatrix} . $$
:::

In general, if $T$ is the matrix $A$ on columns and $\psi$ is the row $a$, then $T'(\psi)$ is the row $aA$. Written as columns, this is $A^{\mathsf T} a^{\mathsf T}$, so the matrix of $T'$ is $A^{\mathsf T}$. The next theorem says this for any bases.

## The matrix of the dual map

::: theorem thm:dual-map-matrix (The matrix of the dual map is the transpose)
Let $T \colon V \to W$ be linear, let $b_1, \dots, b_n$ be a basis of $V$ and $c_1, \dots, c_m$ a basis of $W$, and let $A$ be the matrix of $T$ in these bases. Then the matrix of $T'$ in the dual bases $\psi_1, \dots, \psi_m$ of $W^{*}$ and $\varphi_1, \dots, \varphi_n$ of $V^{*}$ is $A^{\mathsf T}$.
:::

::: proof
The matrix $A = (a_{ij})$ is defined by $T b_j = \sum_i a_{ij} c_i$. Apply $T'(\psi_i)$ to $b_j$:
$$ T'(\psi_i)(b_j) = \psi_i(T b_j) = \psi_i \Big( \sum_k a_{kj} c_k \Big) = a_{ij} . $$
By @eq:dual-expansions, a functional is the sum of its values on the basis times the dual basis, so $T'(\psi_i) = \sum_j a_{ij} \varphi_j$. The column of the matrix of $T'$ that belongs to $\psi_i$ holds the coordinates $a_{i1}, \dots, a_{in}$, which form row $i$ of $A$. So the matrix of $T'$ is $A^{\mathsf T}$.
:::

::: lean thm:dual-map-matrix
:::

So the [[transpose]] of A1 is not a formal trick. It is the matrix of a map that runs in the opposite direction, between the dual spaces. The rule $(AB)^{\mathsf T} = B^{\mathsf T} A^{\mathsf T}$ of A1 then has a reason, which the next proposition gives.

::: proposition prop:dual-map-rules (Rules for dual maps)
Let $T \colon U \to V$ and $S \colon V \to W$ be linear. Then $(S T)' = T' S'$ and $I_V' = I_{V^{*}}$. If $T$ is an isomorphism, so is $T'$, and $(T^{-1})' = (T')^{-1}$.
:::

::: proof
For $\psi$ in $W^{*}$, $(ST)'(\psi) = \psi \circ S \circ T = T'(\psi \circ S) = T'(S'(\psi))$. The identity is clear. If $T$ has the inverse $T^{-1}$, then $T' (T^{-1})' = (T^{-1} T)' = I'$, and in the same way $(T^{-1})' T' = I'$.
:::

::: lean prop:dual-map-rules
:::

The order reverses because $T'$ goes backwards. To pull a functional on $W$ back to $U$, first pull it back to $V$ through $S$, then to $U$ through $T$.

## The kernel of the dual map

Which functionals does $T'$ send to 0? Those with $\psi \circ T = 0$, that is, those that vanish on every vector $Tv$.

::: proposition prop:dual-map-kernel (The kernel of the dual map)
For every linear map $T \colon V \to W$, of any dimension,
$$ \ker T' = (\operatorname{im} T)^0 . $$ {#eq:dual-kernel}
:::

::: proof
$T'(\psi) = 0$ means $\psi(Tv) = 0$ for all $v$ in $V$, that is, $\psi$ is zero on $\operatorname{im} T$.
:::

::: lean prop:dual-map-kernel
:::

So $T'$ is one to one exactly when $\operatorname{im} T$ has the annihilator 0, that is, when $T$ is onto. Here we use that a subspace other than $W$ has a nonzero annihilator, which the first step of the proof of @prop:dual-annihilator-match shows in any dimension. A level 2 exercise asks for the mirror statement, that $T'$ is onto exactly when $T$ is one to one.

::: example ex:dual-map-derivative (The dual of the derivative)
Let $D$ be the derivative on the space $\mathcal{P}_2$ of polynomials of degree at most 2. Then $D'(\operatorname{ev}_0)$ is the functional $p \mapsto p'(0)$, and $D'(I)$ for $I(p) = \int_0^1 p$ is $p \mapsto \int_0^1 p' = p(1) - p(0)$. So $D'(I) = \operatorname{ev}_1 - \operatorname{ev}_0$: the fundamental theorem of calculus is a statement about a dual map. The image of $D$ is $\mathcal{P}_1$, so $\ker D'$ is $\mathcal{P}_1^0$, the line spanned by the functional that reads the coefficient of $x^2$.
:::

::: check chk:dual-map
1. Let $T(x, y) = (2x - y, x + 3y)$ and $\psi(u, v) = u + v$. Find $T'(\psi)$.
2. A matrix $A$ is $3 \times 5$. Between which spaces does the dual map of $x \mapsto Ax$ go, and what is its matrix in the dual standard bases?
3. If $T$ is the zero map, what is $T'$?
:::
