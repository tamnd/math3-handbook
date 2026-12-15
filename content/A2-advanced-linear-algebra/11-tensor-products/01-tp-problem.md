---
title: Turning bilinear maps into linear ones
---

Take $v \in F^2$ and $w \in F^3$, and the matrix
$$ M = \begin{bmatrix} 1 & 0 & 2 \\ 0 & 1 & -1 \end{bmatrix}. $$
The number $\beta(v, w) = v^{\mathsf T} M w = v_1 w_1 + 2 v_1 w_3 + v_2 w_2 - v_2 w_3$ depends on six numbers, the coordinates of $v$ and $w$. It is not a linear function of these six numbers: $\beta(2v, 2w) = 4\beta(v, w)$. But if you fix $w$, it is a linear function of $v$, and if you fix $v$, it is a linear function of $w$. Each term is a coordinate of $v$ times a coordinate of $w$.

::: definition def:tp-bilinear (Bilinear map)
Let $V$, $W$ and $U$ be vector spaces over $F$. A map $\beta : V \times W \to U$ is a **bilinear map** if it is linear in each variable when the other is fixed:
$$ \beta(v + v', w) = \beta(v, w) + \beta(v', w), \qquad \beta(cv, w) = c\,\beta(v, w), $$
$$ \beta(v, w + w') = \beta(v, w) + \beta(v, w'), \qquad \beta(v, cw) = c\,\beta(v, w), $$
for all $v, v' \in V$, $w, w' \in W$ and $c \in F$.
:::

When $U = F$ and $W = V$, this is a bilinear form, the subject of Chapter 10. Here the two spaces can differ and the values can lie in any space $U$.

::: example ex:tp-bilinear-maps (Products are bilinear)
Each of these maps is bilinear. The checks are the distributive laws and the rules for scalars of A1.

1. The dot product $F^n \times F^n \to F$, $(v, w) \mapsto v^{\mathsf T} w$.
2. The outer product $F^m \times F^n \to F^{m \times n}$, $(v, w) \mapsto v w^{\mathsf T}$, whose value is the $m \times n$ matrix with entries $v_i w_j$.
3. The product of matrices $F^{m \times n} \times F^{n \times p} \to F^{m \times p}$, $(A, B) \mapsto AB$.
4. The product of polynomials $P_a \times P_b \to P_{a+b}$, where $P_d$ is the space of polynomials of degree at most $d$.
5. The cross product $\mathbb{R}^3 \times \mathbb{R}^3 \to \mathbb{R}^3$.

The map $F^n \times F^n \to F^n$, $(v, w) \mapsto v + w$, is not bilinear. It is linear as a map on the space $F^n \times F^n$ of pairs, but with $w$ fixed and $w \ne 0$ it does not send $0$ to $0$, so it is not linear in $v$.
:::

A bilinear map is not a linear map on the space $V \times W$ of pairs. The pair $(v, w)$ is the sum $(v, 0) + (0, w)$, and $\beta(v, 0) = \beta(0, w) = 0$, so a linear map would give $\beta(v, w) = 0$. The two notions agree only for the zero map. Still, a bilinear map has a description by a finite table of values, as a linear map does.

::: proposition prop:tp-bilinear-basis (A bilinear map is fixed by its values on basis pairs)
Let $e_1, \dots, e_m$ be a basis of $V$ and $f_1, \dots, f_n$ a basis of $W$. For any $mn$ vectors $u_{ij}$ in $U$ there is exactly one bilinear map $\beta : V \times W \to U$ with $\beta(e_i, f_j) = u_{ij}$ for all $i$ and $j$. It is
$$ \beta(v, w) = \sum_{i=1}^{m} \sum_{j=1}^{n} v_i w_j\, u_{ij}, \qquad v = \sum_i v_i e_i, \quad w = \sum_j w_j f_j. $$ {#eq:tp-bilinear-coordinates}
:::

::: proof
If $\beta$ is bilinear, expand $v$ in the first slot and then $w$ in the second slot: $\beta(v, w) = \sum_i v_i \beta(e_i, w) = \sum_i \sum_j v_i w_j \beta(e_i, f_j)$. So the values $\beta(e_i, f_j)$ fix $\beta$. Conversely, the right side of @eq:tp-bilinear-coordinates is bilinear, since the coordinates $v_i$ are linear in $v$ and the $w_j$ are linear in $w$, and it takes the value $u_{ij}$ at $(e_i, f_j)$.
:::

So the bilinear maps $V \times W \to U$ form a vector space of dimension $mn \dim U$, with the same dimension as the linear maps from a space of dimension $mn$ to $U$. The bilinear maps $V \times W \to F$ are the tables of $mn$ numbers: for the map $\beta$ above, $u_{ij}$ is the entry $M_{ij}$. This suggests the problem of the chapter.

*The problem.* Find a space $T$ of dimension $mn$ and one bilinear map $\otimes : V \times W \to T$ with this property: every bilinear map $\beta : V \times W \to U$ is a linear map on $T$ composed with $\otimes$.

For $V = F^m$ and $W = F^n$ the outer product of @ex:tp-bilinear-maps is a candidate, with $T$ the space of $m \times n$ matrices. A bilinear map $\beta$ with values $u_{ij}$ on basis pairs gives the linear map $L(X) = \sum_{i, j} X_{ij} u_{ij}$ on matrices, and $L(v w^{\mathsf T}) = \sum v_i w_j u_{ij} = \beta(v, w)$. So $\beta = L \circ \otimes$. The next section turns this into a definition that does not depend on bases.

The image of the outer product is not a subspace. It is the set of matrices $v w^{\mathsf T}$, which are the matrices of rank at most 1, and the sum of two such matrices can have rank 2:
$$ e_1 e_1^{\mathsf T} + e_2 e_2^{\mathsf T} = \begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix} + \begin{bmatrix} 0 & 0 \\ 0 & 1 \end{bmatrix} = I. $$
So the space $T$ is spanned by the values $v \otimes w$, but most of its elements are not of this form. @fig:tp-rank-one-cone draws this for the symmetric $2 \times 2$ matrices. The matrices of rank at most 1 form a cone, and the sum of two points of the cone lies inside it.

::: figure fig:tp-rank-one-cone {fig=a2-tp-rank-one-cone width=0.5}
The real symmetric matrices $\begin{bmatrix} a & b \\ b & c \end{bmatrix}$ as the points $\bigl(\tfrac{a - c}{2}, b, \tfrac{a + c}{2}\bigr)$ of space. Those of rank at most 1 with $a, c \ge 0$, the matrices $v v^{\mathsf T}$, fill the cone $ac = b^2$. The points $P = e_1 e_1^{\mathsf T}$ and $Q = e_2 e_2^{\mathsf T}$ lie on the cone, but $P + Q = I$ lies inside it and has rank 2.
:::

::: check chk:tp-problem
1. Is $(v, w) \mapsto v_1 w_2 - v_2 w_1$ on $F^2 \times F^2$ bilinear? Is $(v, w) \mapsto v_1 v_2$?
2. Give the values $\beta(e_i, f_j)$ of the map $\beta(v, w) = v^{\mathsf T} M w$ at the start of the section.
3. What is the dimension of the space of bilinear maps $F^2 \times F^3 \to F^4$?
:::
