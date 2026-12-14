---
title: Volume scaling
---

We started with areas and volumes, and we end with them. A real $n \times n$ matrix $A$ is a map $\mathbf{x} \mapsto A\mathbf{x}$ of $\mathbb{R}^n$. It sends the unit cube to the parallelepiped on the columns of $A$, and every other set $S$ to a set $A(S)$, the set of the points $A\mathbf{x}$ for $\mathbf{x}$ in $S$. The determinant tells how the volume changes.

::: theorem thm:det-volume (A matrix multiplies volumes by its determinant)
Let $A$ be a real $n \times n$ matrix, and let $S$ be a set in $\mathbb{R}^n$ that has a volume. Then $A(S)$ has a volume, and
$$ \operatorname{vol} A(S) = |\det A| \operatorname{vol} S . $$ {#eq:volume-scaling}
In particular, the parallelepiped on the columns of $A$, and so also the parallelepiped on its rows, has volume $|\det A|$.
:::

What "a set that has a volume" means, and what the volume of a curved set is, belongs to the theory of measure in a later volume. There the theorem is proved for all such sets. The Lean proof, which the Lean box after the proof names, uses that theory from Mathlib and covers every set. Here we prove it for boxes, the sets $[p_1, q_1] \times \dots \times [p_n, q_n]$ whose volume is the product of the lengths $q_i - p_i$, and we explain why the rest follows.

::: proof
First let $A$ be singular. Its columns do not span $\mathbb{R}^n$ (@sec:product-rule), so all points $A\mathbf{x}$ lie in a subspace of smaller dimension, which has volume 0 in $\mathbb{R}^n$. Both sides of @eq:volume-scaling are 0.

Now let $A$ be invertible. Then $A = E_1 \cdots E_k$ with elementary matrices, and $A(S) = E_1(E_2(\cdots E_k(S)))$. By the product rule $|\det A| = |\det E_1| \cdots |\det E_k|$. So it is enough to prove @eq:volume-scaling for one elementary matrix $E$ at a time, and for each set that has a volume.

Take a box $S$. The exchange $P_{ij}$ exchanges the coordinates $i$ and $j$ of each point, so $P_{ij}(S)$ is a box with the same side lengths in another order: the volume stays, and $|\det P_{ij}| = 1$. The scaling $D_i(c)$ multiplies coordinate $i$ by $c$, so $D_i(c)(S)$ is a box with side $i$ multiplied by $|c|$: the volume is multiplied by $|c| = |\det D_i(c)|$. The shear $E_{ij}(c)$ adds $c x_j$ to coordinate $i$ and keeps the other coordinates. Cut the box by fixing all coordinates other than $i$ and $j$. Each cut is a rectangle in the $(x_i, x_j)$ plane, and the shear turns it into a parallelogram with the same base and the same height, so with the same area, as in @fig:shear-preserves-area. The volume of $E_{ij}(c)(S)$ is the sum of the areas of these cuts over the other coordinates, so it equals the volume of $S$, and $|\det E_{ij}(c)| = 1$.

For a general set $S$ with a volume, cover $\mathbb{R}^n$ by a grid of small cubes. The cubes inside $S$ and the cubes that meet $S$ give two unions of boxes, one inside $S$ and one around it. Their volumes come as close to $\operatorname{vol} S$ as we wish when the grid is fine. The map $E$ sends them to sets inside $E(S)$ and around $E(S)$, and their volumes are $|\det E|$ times as large, because the images of different cubes overlap only on their boundaries. So $\operatorname{vol} E(S)$ is $|\det E| \operatorname{vol} S$. Making this last step exact is the work that measure theory does.
:::

::: lean thm:det-volume
:::

In the plane, @fig:volume-scaling shows the theorem for a disk. The image of the unit disk under an invertible matrix is an ellipse, and its area is $|\det A|\,\pi$. The grid squares show why: each unit square goes to a parallelogram of area $|\det A|$, and the disk is made of many small squares.

::: figure fig:volume-scaling {fig=a1-volume-scaling width=0.95}
A matrix multiplies all areas by one number. (a) The unit disk on the grid of squares. (b) Its image under $A = \begin{bmatrix} 2 & 1 \\ 0.5 & 1.5 \end{bmatrix}$ is an ellipse on the grid of parallelograms. Each square of area 1 goes to a parallelogram of area $\det A = 2.5$, and the ellipse has the area $2.5\pi \approx 7.85$.
:::

## Orientation

The absolute value forgets the sign of $\det A$. The sign says whether the map keeps the orientation of space or turns it over. In the plane, $\det A > 0$ means that the turn from $A\mathbf{e}_1$ to $A\mathbf{e}_2$ goes counterclockwise, as the turn from $\mathbf{e}_1$ to $\mathbf{e}_2$ does, and $\det A < 0$ means that the map acts as a mirror, as in @fig:determinants-opening. In every dimension we use the sign to give a name.

::: remark rem:orientation (Orientation)
An ordered list of $n$ vectors $\mathbf{v}_1, \dots, \mathbf{v}_n$ in $\mathbb{R}^n$ is [positively oriented]{.idx} if the matrix with these rows has a positive determinant, and [negatively oriented]{.idx} if it has a negative one. In $\mathbb{R}^3$ a positively oriented list is also called right-handed. If the vectors move continuously and never become dependent, the determinant moves continuously and is never 0, so it keeps its sign.
:::

This is the exact form of the right-hand rule of @rem:right-hand. Let $\mathbf{u} \times \mathbf{v} \neq \mathbf{0}$. By @eq:det-triple and @prop:triple-product,
$$ \det \begin{bmatrix} \mathbf{u} \\ \mathbf{v} \\ \mathbf{u} \times \mathbf{v} \end{bmatrix} = \mathbf{u} \cdot (\mathbf{v} \times (\mathbf{u} \times \mathbf{v})) = (\mathbf{u} \times \mathbf{v}) \cdot (\mathbf{u} \times \mathbf{v}) = \lVert \mathbf{u} \times \mathbf{v} \rVert^2 > 0 . $$
So $\mathbf{u}$, $\mathbf{v}$, $\mathbf{u} \times \mathbf{v}$ is always right-handed, as $\mathbf{e}_1$, $\mathbf{e}_2$, $\mathbf{e}_3$ is. The rule with the fingers of the right hand only names the orientation of $\mathbf{e}_1$, $\mathbf{e}_2$, $\mathbf{e}_3$ in our drawings.

The cross product itself is a determinant. For each $\mathbf{x}$ in $\mathbb{R}^3$, @eq:det-triple gives $\mathbf{x} \cdot (\mathbf{v} \times \mathbf{w}) = \det[\mathbf{x}; \mathbf{v}; \mathbf{w}]$, the determinant with the rows $\mathbf{x}$, $\mathbf{v}$, $\mathbf{w}$. Expand it along the first row: the coefficients of $x_1$, $x_2$, $x_3$ are the cofactors $C_{11}$, $C_{12}$, $C_{13}$, so these are the coordinates of $\mathbf{v} \times \mathbf{w}$. This is the reason for the memory aid
$$ \mathbf{v} \times \mathbf{w} = \begin{vmatrix} \mathbf{e}_1 & \mathbf{e}_2 & \mathbf{e}_3 \\ v_1 & v_2 & v_3 \\ w_1 & w_2 & w_3 \end{vmatrix} , $$
where the first row holds vectors, and the expansion along that row is the only meaning of the bars.

## Beyond linear maps

A map that is not linear stretches different places by different factors. Near a point, a smooth map acts almost as a linear map, its derivative, which is a matrix. The determinant of that matrix is the local factor for volumes. This is the rule for a change of variables in integrals of several variables, the subject of a later volume. The factor $r$ in $dx\,dy = r\,dr\,d\theta$ for polar coordinates is such a determinant.

::: pitfall pit:volume-not-dimension
@thm:det-volume is about $n \times n$ matrices and volumes in $\mathbb{R}^n$. A $3 \times 2$ matrix maps the plane onto a plane in space, and areas change by a factor too, but that factor is $\sqrt{\det(A^{\mathsf T}A)}$, not a determinant of $A$, which is not square. Chapter 11 meets the matrix $A^{\mathsf T}A$.
:::

::: check chk:volume-scaling
1. A matrix $A$ has $\det A = -3$. What is the area of the image of a triangle of area 2 under $A$? Does $A$ keep the orientation?
2. Find the area of the ellipse $\{(2x, 3y) : x^2 + y^2 \le 1\}$ as the image of the unit disk.
3. Is the list $(1, 0, 0)$, $(0, 0, 1)$, $(0, 1, 0)$ right-handed?
:::
