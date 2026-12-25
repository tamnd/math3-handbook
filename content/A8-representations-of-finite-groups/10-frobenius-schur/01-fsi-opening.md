---
title: Which representations are real
---

## Two groups with one table

Let $D_4$ act on the square with the vertices $(\pm 1, 0)$ and $(0, \pm 1)$, as in @sec:rgal-examples. The rotation $r$ and the reflection $s$ act by the real matrices
$$ \rho(r) = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}, \qquad \rho(s) = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}. $$
Its character is $\psi = (2, -2, 0, 0, 0)$ on the classes of $1$, $r^2$, $r$, $s$ and $rs$. The quaternion group $Q_8$ has a representation of degree $2$ with the matrices
$$ \sigma(i) = \begin{pmatrix} i & 0 \\ 0 & -i \end{pmatrix}, \qquad \sigma(j) = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}, \qquad \sigma(k) = \begin{pmatrix} 0 & i \\ i & 0 \end{pmatrix}. $$
Its character is $(2, -2, 0, 0, 0)$ on the classes of $1$, $-1$, $i$, $j$ and $k$. Under the matching of @prop:ctab-d4-q8 the two characters are equal. @fig:fsi-opening shows the two groups side by side.

Can a change of basis make the matrices of $\sigma$ real? Suppose that all $P\sigma(g)P^{-1}$ are real. Averaging a real inner product as in @thm:msk-invariant-inner-product, we may take them in the orthogonal group $O(2)$. The six matrices $\pm\sigma(i)$, $\pm\sigma(j)$, $\pm\sigma(k)$ are distinct and have order $4$, so $O(2)$ would contain six elements of order $4$. An element of $O(2)$ with determinant $-1$ is a reflection, of order $2$. An element with determinant $1$ is a rotation, and only the rotations by $\pm \pi/2$ have order $4$. So $O(2)$ has exactly two elements of order $4$, a contradiction. So no basis makes $\sigma$ real.

The table cannot see this difference, but a count of squares can. In $D_4$ the elements with $x^2 = 1$ are $1$, $r^2$ and the four reflections. In $Q_8$ they are $1$ and $-1$. @sec:fsi-square-roots links these counts to the types.

## Three types

A representation by real matrices has a real valued character. The converse fails for $Q_8$, so there are three cases.

::: definition def:fsi-type (Real, complex and quaternionic type)
Let $V$ be an irreducible representation of $G$ over $\mathbb{C}$ with the character $\chi$.

1. $V$ has **real type** if some basis of $V$ makes all the matrices $\rho(g)$ real.
2. $V$ has **complex type** if $\chi$ is not real valued.
3. $V$ has **quaternionic type** if $\chi$ is real valued and $V$ does not have real type.
:::

::: lean def:fsi-type
:::

Each irreducible representation has exactly one type. We also say that $\chi$ has the type of $V$. The trivial character has real type, and so does every character with values $\pm 1$. The character $\psi$ of $D_4$ has real type, and the character $\psi$ of $Q_8$ has quaternionic type, by the argument above. The name comes from @thm:fsi-real-realizable: a representation of quaternionic type is a module over the quaternions $\mathbb{H}$.

The cyclic group $C_3 = \langle g \rangle$ has the characters $1$, $\chi_1$ and $\chi_2$ with $\chi_1(g) = \omega$ and $\chi_2(g) = \omega^2$, where $\omega = e^{2\pi i/3}$. The last two have complex type. Their sum is the character of the rotation of the plane by $2\pi/3$:
$$ R = \begin{pmatrix} -\frac{1}{2} & -\frac{\sqrt 3}{2} \\ \frac{\sqrt 3}{2} & -\frac{1}{2} \end{pmatrix}, \qquad \operatorname{tr} R = -1 = \omega + \omega^2 . $$
Over $\mathbb{R}$ this representation is irreducible, since $R$ has no real eigenvector. Over $\mathbb{C}$ it splits into the eigenlines of $\omega$ and $\omega^2$, as @fig:fsi-rotation shows. Chapter 2 met this example in @sec:msk-fields.

::: figure fig:fsi-rotation {fig=a8-fsi-rotation width=0.9}
Left: the rotation $R$ of order $3$ moves every line of $\mathbb{R}^2$. Right: over $\mathbb{C}$ the lines of $(1, -i)$ and $(1, i)$ are invariant, and $R$ multiplies them by $\omega$ and $\omega^2$.
:::

So a real representation that is irreducible over $\mathbb{R}$ can split over $\mathbb{C}$ into two representations of complex type. @sec:fsi-real-algebra shows that this is one of three things that can happen, one for each type.

::: check chk:fsi-opening
1. Find the type of the sign character of $S_3$.
2. Show that every element of order $4$ in $D_4$ is $r$ or $r^3$.
3. Let $\chi$ have complex type. Show that $\overline{\chi}$ is an irreducible character different from $\chi$.
:::
