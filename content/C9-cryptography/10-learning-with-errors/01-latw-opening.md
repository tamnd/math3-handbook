---
title: Good and bad bases
---

Every public-key system of Part II rests on one of two problems: to factor an integer, or to find a discrete logarithm in a group. A quantum computer that runs Shor's algorithm [@shor1997] solves both problems in polynomial time. Nobody has built such a machine at a useful size. But a message that somebody records today can be decrypted in twenty years, so we need a cipher that rests on a different problem. On what can it rest?

This chapter gives one answer: on short vectors in a lattice. The problems are old, they come from number theory, and the best algorithms for them, classical or quantum, take exponential time. The surprise of the chapter is a theorem of Regev. It says that a cipher built on random instances is secure if the lattice problems are hard in the worst case, on every lattice of a given dimension.

## Lattices and their bases

::: definition def:latw-lattice (Lattice)
Let $b_1, \ldots, b_k$ be linearly independent vectors in $\mathbb{R}^n$. The set of their integer combinations
$$ L = \{ a_1 b_1 + \cdots + a_k b_k : a_1, \ldots, a_k \in \mathbb{Z} \} $$ {#eq:latw-lattice}
is a lattice of rank $k$, and $b_1, \ldots, b_k$ is a basis of $L$. We write the basis as the $k \times n$ matrix $B$ with the rows $b_1, \ldots, b_k$, so that $L = \{ aB : a \in \mathbb{Z}^k \}$. The lattice has full rank when $k = n$. Then its determinant is $\det L = \lvert \det B \rvert$.
:::

A lattice is a subgroup of $\mathbb{R}^n$ under addition. The integer vectors $\mathbb{Z}^n$ form the simplest one, with the standard basis. Most lattices of this chapter have full rank and lie in $\mathbb{Z}^n$. By @prop:latw-bases below, the determinant does not depend on the basis.

Linear independence over $\mathbb{R}$ is part of the definition, and it matters. In $\mathbb{R}$ the numbers $1$ and $\sqrt 2$ are independent over $\mathbb{Q}$ but not over $\mathbb{R}$. Their integer combinations $a + b\sqrt 2$ come arbitrarily close to $0$: the powers $(\sqrt 2 - 1)^j$ are such combinations, and they tend to $0$. So the group $\mathbb{Z} + \sqrt 2\, \mathbb{Z}$ is not a lattice. In a lattice, by contrast, two different points are never closer than a fixed distance (@sec:latw-minkowski).

::: example ex:latw-running (The running lattice)
Let $L$ be the set of integer vectors $(x, y)$ with $y \equiv 3x \pmod{11}$. The vectors $(1, 3)$ and $(3, -2)$ lie in $L$, and so do $(23, 14)$ and $(37, 23)$. Each pair is a basis of $L$. With $B$ the matrix with the rows $(1, 3)$, $(3, -2)$, and $B'$ the matrix with the rows $(23, 14)$, $(37, 23)$, we have $B' = UB$ with
$$ U = \begin{pmatrix} 8 & 5 \\ 13 & 8 \end{pmatrix}, \qquad \det U = 64 - 65 = -1 . $$
Both determinants have the absolute value $11$: $\det B = -2 - 9 = -11$ and $\det B' = 23 \cdot 23 - 14 \cdot 37 = 529 - 518 = 11$.
:::

Why is $L$ the whole set and not a smaller part of it? The rows of $B$ span a subgroup of $\mathbb{Z}^2$ of index $\lvert \det B \rvert = 11$ (A3, @prop:fab-index-det). The map $(x, y) \mapsto y - 3x \bmod 11$ from $\mathbb{Z}^2$ onto $\mathbb{Z}/11$ has a kernel of index $11$, and the kernel contains the span. A subgroup of index $11$ inside another one of index $11$ is equal to it.

We call $(1, 3)$, $(3, -2)$ the good basis and $(23, 14)$, $(37, 23)$ the bad basis. @fig:latw-bases shows both. The good vectors are short and nearly orthogonal. The bad vectors are long and nearly parallel: the angle between them is $0.54°$. They span the same points, but as the chapter shows, the bad basis hides the short vectors and the good basis reveals them.

::: figure fig:latw-bases {fig=c9-latw-bases width=0.86}
The running lattice $y \equiv 3x \pmod{11}$ with the good basis $(1, 3)$, $(3, -2)$ and its cell (accent), and the bad basis $(23, 14)$, $(37, 23)$ and its cell (ink). Both cells have area $11$. The thin cell is long and crosses many lattice points on its way.
:::

::: proposition prop:latw-bases (Two bases of one lattice)
Let $B$ and $B'$ be invertible real $n \times n$ matrices. Their rows span the same lattice if and only if $B' = UB$ for an integer matrix $U$ with $\det U = \pm 1$. In that case $\lvert \det B' \rvert = \lvert \det B \rvert$, and this number is the volume of the cell
$$ \mathcal{P}(B) = \{ t_1 b_1 + \cdots + t_n b_n : 0 \le t_i < 1 \} . $$ {#eq:latw-cell}
:::

::: proof
Suppose that the two lattices agree. Each row of $B'$ lies in the lattice of $B$, so it is an integer combination of the rows of $B$, and $B' = UB$ for an integer matrix $U$. In the same way $B = VB'$ for an integer matrix $V$. Then $B = VUB$, and as $B$ is invertible, $VU = I$. So $\det V \det U = 1$ with two integer factors, and $\det U = \pm 1$.

Conversely, let $B' = UB$ with $U$ an integer matrix of determinant $\pm 1$. By A3, @prop:fab-unimodular, the rows of $U$ form a basis of $\mathbb{Z}^n$. So each standard vector $e_i$ is an integer combination of the rows of $U$, and there is an integer matrix $V$ with $VU = I$. The rows of $B' = UB$ lie in the lattice of $B$, and the rows of $B = VB'$ lie in the lattice of $B'$. So the two lattices agree.

Finally $\det B' = \det U \det B = \pm \det B$. By A1, @thm:det-volume, the parallelepiped on the rows of $B$ has volume $\lvert \det B \rvert$.
:::

The cell tiles space: each $x \in \mathbb{R}^n$ is $x = v + p$ for exactly one $v \in L$ and one $p \in \mathcal{P}(B)$. Write $x = t_1 b_1 + \cdots + t_n b_n$ with real $t_i$. Then $v = \lfloor t_1 \rfloor b_1 + \cdots + \lfloor t_n \rfloor b_n$, and $p$ is the rest. So the determinant is the volume of space for each lattice point. In the plane it is the area of each cell in @fig:latw-bases, and the reciprocal $1/\det L$ is the number of lattice points for each unit of area.

::: pitfall pit:latw-not-basis (Independent vectors that are no basis)
In a vector space, $n$ independent vectors in dimension $n$ form a basis. In a lattice they need not. The vectors $(2, 6)$ and $(3, -2)$ lie in the running lattice and are independent, but $(1, 3)$ is not an integer combination of them. Their matrix has the determinant $-22$, twice $\det L$, so they span a sublattice of index $2$. By the proposition, $n$ independent vectors of a lattice $L$ of full rank form a basis exactly when their determinant is $\pm \det L$.
:::

## The dual lattice

A lattice comes with a second one, which measures it from outside. The dual lattice of Section 10.8 is where Regev's reduction finds its problems.

::: definition def:latw-dual (Dual of a lattice)
Let $L$ be a lattice of full rank in $\mathbb{R}^n$. The **dual of a Euclidean lattice** $L$ is the set
$$ L^* = \{ w \in \mathbb{R}^n : \langle w, v \rangle \in \mathbb{Z} \text{ for all } v \in L \} . $$ {#eq:latw-dual}
:::

Let $B$ be a basis of $L$, and let $D = (B^{-1})^{\mathsf{T}}$. We claim that the rows $d_1, \ldots, d_n$ of $D$ form a basis of $L^*$. The product $DB^{\mathsf{T}}$ is the identity, so $\langle d_i, b_j \rangle = 1$ for $i = j$ and $0$ otherwise. A vector $w$ lies in $L^*$ exactly when each $\langle w, b_j \rangle$ is an integer, because the other points of $L$ are integer combinations of the $b_j$. Write $w = c_1 d_1 + \cdots + c_n d_n$ with real $c_i$, which is possible since $D$ is invertible. Then $\langle w, b_j \rangle = c_j$. So $w \in L^*$ exactly when all $c_j$ are integers.

Three facts follow. The dual is a lattice of full rank. Its determinant is $\lvert \det D \rvert = 1/\det L$. And the dual of $L^*$ is $L$ again, since the matrix $(D^{-1})^{\mathsf{T}}$ is $B$. A large lattice has a small dual: if $L$ is scaled by $c > 0$, its dual is scaled by $1/c$.

::: example ex:latw-dual (The dual of the running lattice)
For the good basis, $\det B = -11$ and
$$ B^{-1} = \frac{1}{11} \begin{pmatrix} 2 & 3 \\ 3 & -1 \end{pmatrix} . $$
This matrix is symmetric, so $D = B^{-1}$, and $L^*$ has the basis $\frac{1}{11}(2, 3)$, $\frac{1}{11}(3, -1)$. Check: $\langle (1, 3), (2, 3) \rangle = 11$ and $\langle (3, -2), (2, 3) \rangle = 0$. In other words, $L^* = \frac{1}{11} \{ (u, v) \in \mathbb{Z}^2 : u + 3v \equiv 0 \pmod{11} \}$, with the determinant $11/121 = 1/11$. Its shortest vectors are $\pm \frac{1}{11}(3, -1)$, of length $\sqrt{10}/11 = 0.2875$.
:::

In the plane the dual has a shape that one can see. The vector $(3, -1)$ is $(1, 3)$ turned by a right angle, and $(2, 3)$ is $(3, -2)$ turned. This is no accident. For a lattice in $\mathbb{R}^2$, turn every point by a right angle and divide by $\det L$, and you get $L^*$ (@exr:latw-dual). @fig:latw-dual shows the two lattices together.

::: figure fig:latw-dual {fig=c9-latw-dual width=0.8}
The running lattice $L$ (ink dots) and $11 L^*$ (accent rings), the dual scaled by $11$ so that both fit one picture. Each point of $11L^*$ is a point of $L$ turned by a right angle about the origin. The grey lines $\langle w, x \rangle = j$ for the dual vector $w = \frac{1}{11}(3, -1)$ (the arrow is $11w$), marked $j = 0, 1, 2$, pass through every point of $L$.
:::

The lines in the figure show what a dual vector does. For $w \in L^*$ the values $\langle w, v \rangle$, $v \in L$, are integers. So $L$ lies on the parallel lines $\langle w, x \rangle = j$, $j \in \mathbb{Z}$, at the distance $1/\lvert w \rvert$ apart. A short dual vector cuts $L$ into layers that are far apart. This is the picture behind the transference bounds of @sec:latw-minkowski and behind the distinguishers of Section 10.8.

::: check chk:latw-opening
1. Is $(5, 4)$ a point of the running lattice? Write it in the good basis.
2. The vectors $(4, 1)$ and $(1, 3)$ lie in $L$. Do they form a basis of $L$?
3. What is the dual of $\mathbb{Z}^n$? What is the dual of $2\mathbb{Z}^n$?
:::
