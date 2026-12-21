---
title: When the field matters
---

Maschke's theorem holds over every field whose characteristic does not divide $|G|$. But the irreducible pieces depend on the field, and over $\mathbb{F}_p$ with $p \mid |G|$ the theorem fails.

The rotation $r$ by $120^\circ$ gives a representation of $C_3$ on $\mathbb{R}^2$. Its characteristic polynomial $x^2 + x + 1$ has no real root, so $r$ has no real eigenline, and $\mathbb{R}^2$ is irreducible over $\mathbb{R}$. Over $\mathbb{C}$ the roots $\omega$ and $\omega^2$ give two invariant lines, spanned by $(1, -i)$ and $(1, i)$, as @fig:msk-real-complex shows. The polynomial $x^2 + x + 1$ is irreducible over $\mathbb{Q}$ too, so the integer matrix $\begin{pmatrix} 0 & -1 \\ 1 & -1 \end{pmatrix}$ gives an irreducible representation of $C_3$ of degree $2$ over $\mathbb{Q}$. By the Chinese remainder theorem, $\mathbb{Q}[C_3] \cong \mathbb{Q}[x]/(x^3 - 1) \cong \mathbb{Q} \times \mathbb{Q}(\omega)$, and this plane is the factor $\mathbb{Q}(\omega)$.

::: figure fig:msk-real-complex {fig=a8-msk-real-complex width=0.95}
Left: the rotation by $120^\circ$ moves every line of $\mathbb{R}^2$. Right: over $\mathbb{C}$ it has the eigenvalues $\omega$ and $\omega^2$ on the unit circle, with eigenvectors $(1, -i)$ and $(1, i)$.
:::

Now take the plane of the triangle, with the integer matrices of $S_3$, over fields of different characteristics. @fig:msk-fields lists the answers.

- Characteristic $0$: $k[S_3] \cong k \times k \times M_2(k)$ for $k = \mathbb{Q}, \mathbb{R}, \mathbb{C}$ (A6, @prop:artw-cs3), and the plane is irreducible over each.
- $\mathbb{F}_5$ and $\mathbb{F}_7$: $p \nmid 6$, so $k[S_3]$ is semisimple. A search of all lines shows that the plane has no invariant line.
- $\mathbb{F}_2$: $2 \mid 6$, so $\mathbb{F}_2[S_3]$ is not semisimple by @prop:msk-converse. The sign representation equals the trivial one, since $-1 = 1$. The plane has no invariant line.
- $\mathbb{F}_3$: the vector $v_1 - v_2$ is fixed by $r$, since $r(v_1 - v_2) = v_2 - v_3 = v_1 + 2v_2 = v_1 - v_2$. Each reflection sends it to its negative, so its line is the sign representation. It is the only invariant line, so it has no invariant complement. Over $\mathbb{F}_3$ this plane is not $V_0$: in $V_0$ the invariant line is that of $(1, 1, 1)$, which is trivial.

::: figure fig:msk-fields {fig=a8-msk-fields width=0.95}
The plane of $S_3$ over a field of characteristic $p$. For $p = 0, 5, 7$ the algebra $k[S_3]$ is semisimple and the plane is irreducible. For $p = 2$ the sign equals the trivial representation; for $p = 3$ the plane has an invariant line with no complement.
:::

Two questions remain. Over $\mathbb{R}$, an irreducible representation can have $\operatorname{End}_G$ equal to $\mathbb{R}$, $\mathbb{C}$ or the quaternions; Chapter 10 tells them apart with a test on characters. When $p$ divides $|G|$, representations over $\mathbb{F}_p$ need not split, and Chapter 11 takes a first look at them.

::: check chk:msk-fields
1. Is the rotation by $90^\circ$ irreducible over $\mathbb{R}$? Over $\mathbb{C}$?
2. Over $\mathbb{F}_3$, which vectors of the plane does $s_3$ fix?
3. Over $\mathbb{F}_3$, does the sign representation of $S_3$ differ from the trivial one?
:::
