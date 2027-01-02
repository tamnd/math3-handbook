---
title: Two orbits of $\mathrm{SL}_2$
---

Let $G = \mathrm{SL}_2$ act on $k^2$ by $g \cdot v = gv$. We find its orbits, and then the orbits of $G$ on the nilpotent matrices of $\mathfrak{sl}_2$.

## The orbits on the plane

The orbit of $0$ is $\{0\}$. Let $w = (a, c) \neq 0$. If $a \neq 0$, then the matrix with the rows $(a, 0)$ and $(c, a^{-1})$ has determinant $1$ and maps $e_1$ to $w$. If $c \neq 0$, then the matrix with the rows $(a, -c^{-1})$ and $(c, 0)$ does the same. So $k^2 \setminus \{0\}$ is one orbit.

This orbit is open, since a point is closed. It is not closed: $k^2$ is irreducible, so each nonempty open subset is dense (@prop:avar-dense), and the closure of the orbit is $k^2$. The closed orbit $\{0\}$ has dimension $0$ and the open orbit has dimension $2$. The stabilizer of $e_1$ is the group of the matrices with the rows $(1, b)$ and $(0, 1)$, of dimension $1$. Here $\dim G = 3 = 2 + 1$, and Section 2.7 shows that this sum is not an accident.

## The nilpotent cone

Now let $G$ act on $\mathfrak{sl}_2$ by $g \cdot X = gXg^{-1}$. This action keeps the nilpotent matrices. For $X$ with the rows $(a, b)$ and $(c, -a)$ we have
$$ X^2 = (a^2 + bc) \cdot 1 , $$ {#eq:lnag-square}
so $X$ is nilpotent exactly when $a^2 + bc = 0$. These matrices form the *nilpotent cone* $\mathcal{N} = V(a^2 + bc)$ in $\mathfrak{sl}_2 = k^3$. The polynomial $a^2 + bc$ is irreducible, so $\mathcal{N}$ is irreducible, and it has dimension $2$ by @thm:vdim-hypersurface.

Let $e = E_{12}$, and let $X \in \mathcal{N}$ be nonzero. Choose $v$ with $Xv \neq 0$. Then $X(Xv) = X^2v = 0$, so $Xv$ and $v$ are linearly independent. Let $P$ be the matrix with the columns $Xv$ and $v$. Both $XP$ and $Pe$ have the columns $0$ and $Xv$, so $P^{-1}XP = e$. If we replace $v$ by $sv$, then $\det P$ becomes $s^2 \det P$; with $s^2 = 1/\det P$ we get $P \in G$. So $\mathcal{N} \setminus \{0\}$ is the orbit of $e$, and $\mathcal{N}$ is the union of two orbits.

The orbit of $e$ is dense in the irreducible set $\mathcal{N}$, since it is the complement of a point. So its closure adds the orbit $\{0\}$ (@fig:lnag-orbit-closure). A matrix $g$ with the rows $(x, y)$ and $(z, w)$ commutes with $e$ exactly when $z = 0$ and $x = w$. So the stabilizer of $e$ is the set of the matrices $\pm(1 + yE_{12})$. It has dimension $1$. It has two components when $\operatorname{char} k \neq 2$, and one when $\operatorname{char} k = 2$, since then $-1 = 1$. In both cases $3 = 2 + 1$.

::: figure fig:lnag-orbit-closure {fig=a11-lnag-orbit-closure width=0.55}
The real points of the nilpotent cone $a^2 + bc = 0$ in $\mathfrak{sl}_2$, with the coordinates $b = u + v$ and $c = u - v$. Over $k$ the cone minus its vertex is one orbit, and the vertex is the closed orbit $\{0\}$.
:::

Over $\mathbb{R}$ the step $s^2 = 1/\det P$ needs $\det P > 0$, and the real points of the cone minus its vertex form two orbits of $\mathrm{SL}_2(\mathbb{R})$, those of $e$ and $-e$. Over $k$ there is one.

In both examples one orbit is closed and has the least dimension, and each other orbit is open in its closure. The closure adds orbits of smaller dimension. The question of this chapter is whether this holds for each action of an algebraic group on a variety, and how the dimension of an orbit is computed. Section 2.4 answers the first part, and Section 2.7 answers the second.

::: check chk:lnag-opening
1. Find $g \in \mathrm{SL}_2$ with $ge_1 = (0, 2)$.
2. Find the stabilizer of $e_2$ in $\mathrm{SL}_2$.
3. Let $X$ have the rows $(1, 1)$ and $(-1, -1)$. Show that $X$ is nilpotent, and find $P \in \mathrm{SL}_2$ with $P^{-1}XP = e$.
:::
