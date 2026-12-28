---
title: Subgroups in dimension two
---

The number of fixed points on the projective line sorts the elements of $\mathrm{PSL}_2(q)$ into three kinds. This simple remark gives a picture of the whole group.

::: theorem thm:pslq-partition (Three kinds of subgroups) {lean="none: not in Mathlib"}
Let $G = \mathrm{PSL}_2(q)$, let $q$ be a power of the prime $p$, and let $d = \gcd(2, q - 1)$. Consider these subgroups:

1. the $q + 1$ Sylow $p$-subgroups $U_x$ for the points $x \in X$. They are isomorphic to the additive group of $\mathbb{F}_q$. The elements of $U_x$ other than 1 fix $x$ and no other point.
2. the $q(q + 1)/2$ stabilizers $G_{x,y}$ of two points. They are cyclic of order $(q - 1)/d$. Their elements other than 1 fix $x$, $y$ and no other point.
3. $q(q - 1)/2$ cyclic groups of order $(q + 1)/d$. Their elements other than 1 have no fixed points.

Each element of $G$ other than 1 lies in exactly one of these subgroups.
:::

For $q = 2$ and $q = 3$ the groups in 2 are all trivial, and their number counts the pairs $\{x, y\}$.

::: proof
*Plan of the proof.* An element with a fixed point can be moved to $\infty$, where we know the stabilizer. A matrix without eigenvalues in $\mathbb{F}_q$ generates a field with $q^2$ elements, and this field gives the cyclic group.

Let $1 \ne g \in G$ be the image of $M \in \mathrm{SL}_2(q)$. The fixed points of $g$ are the lines spanned by eigenvectors of $M$. As $M$ is not scalar, there are at most two of them.

*One fixed point.* As $G$ is transitive, we may assume that it is $\infty$. By @eq:pslq-stabilizers $g(x) = sx + b$. If $s \ne 1$, then $b/(1 - s)$ is a second fixed point. So $g(x) = x + b$ with $b \ne 0$. Conversely these maps fix only $\infty$. Together with 1 they form the group $U_\infty$ of order $q$. It is the image of the group $A_\infty$ of @eq:pslq-root-group. It is a Sylow $p$-subgroup, because $q$ is the largest power of $p$ in $|G| = q(q^2 - 1)/d$. For other points take conjugates.

*Two fixed points.* As $G$ is 2-transitive, we may assume that they are $0$ and $\infty$. The stabilizer $G_{0,\infty}$ consists of the maps $x \mapsto sx$ with $s \in S$, and it is cyclic of order $(q - 1)/d$. For $s \ne 1$ there is no third fixed point.

*No fixed point.* The characteristic polynomial $m$ of $M$ has no root in $\mathbb{F}_q$, and its degree is 2. So it is irreducible, and $K = \{a + bM : a, b \in \mathbb{F}_q\} \cong \mathbb{F}_q[x]/(m)$ is a field with $q^2$ elements inside the ring of $2 \times 2$ matrices. We claim $\det k = k^{q+1}$ for each $k \in K$. If $k$ is the scalar $a$, then $\det k = a^2 = a^{q+1}$. If not, then $k - \lambda \ne 0$ has an inverse in $K$ for each $\lambda \in \mathbb{F}_q$. So $k$ has no eigenvalue in $\mathbb{F}_q$, and its characteristic polynomial is irreducible. It has the root $k$ in $K$. The map $y \mapsto y^q$ is an automorphism of $K$ that fixes the elements of $\mathbb{F}_q$, so $k^q$ is also a root. It is different from $k$, because the $q$ roots of $y^q - y$ are the scalars. The determinant is the product of the two roots.

So $K \cap \mathrm{SL}_2(q) = \{k \in K : k^{q+1} = 1\}$. This is a subgroup of the cyclic group $K^\times$ of order $q^2 - 1$, and it has $q + 1$ elements. It contains the $d$ scalars $\lambda$ with $\lambda^2 = 1$. Its image $C_K$ in $G$ is cyclic of order $(q + 1)/d$, and $g \in C_K$. If $k \in K$ is not a scalar, then we saw that it has no eigenvalue in $\mathbb{F}_q$, so its image has no fixed point. In this case also $K = \{a + bk\}$, so the image of $k$ determines $K$. Hence each element without fixed points lies in exactly one group $C_K$.

*The number of the groups* $C_K$. It is the number of elements without fixed points, divided by $(q + 1)/d - 1$. This divisor is not 0, since $q + 1 > d$. The number of elements without fixed points is
$$
\frac{q(q^2 - 1)}{d} - 1 - (q + 1)(q - 1) - \frac{q(q + 1)}{2}\Bigl(\frac{q - 1}{d} - 1\Bigr) = \frac{q(q - 1)}{2}\Bigl(\frac{q + 1}{d} - 1\Bigr) .
$$ {#eq:pslq-no-fixed}
So there are $q(q - 1)/2$ groups $C_K$.
:::

::: example ex:pslq-partition-seven (The group of order 168 once more)
For $q = 7$ there are 8 groups of order 7, 28 groups of order 3 and 21 cyclic groups of order 4. The elements other than 1 are counted by
$$
8 \cdot 6 + 28 \cdot 2 + 21 \cdot 3 = 48 + 56 + 63 = 167 .
$$
Each cyclic group of order 4 has one element of order 2 and two of order 4. So there are 21 elements of order 2 and 42 of order 4. These are the numbers of $\mathrm{GL}_3(2)$ in @ex:pslq-gl3. For $q = 8$ we get $9 \cdot 7 + 36 \cdot 6 + 28 \cdot 8 = 503$.
:::

@fig:pslq-partition shows this count.

::: figure fig:pslq-partition {fig=a15-pslq-partition width=0.95}
The 167 elements of $\mathrm{PSL}_2(7)$ other than 1. Each cell is one subgroup of the partition, and each dot is one element. From left to right: elements with one fixed point on the projective line, with two, and with none. In the last kind the darker dots are the elements of order 2.
:::

## All subgroups

With the partition and a careful count one can find all subgroups. We state the result. The proof is in the books of Huppert and Dickson.

::: theorem thm:pslq-dickson (Dickson, stated) {lean="none: not in Mathlib"}
Let $q = p^f$ and $d = \gcd(2, q - 1)$. Each subgroup of $\mathrm{PSL}_2(q)$ is isomorphic to one of the following groups, and each of them occurs:

1. an elementary abelian $p$-group of order at most $q$;
2. a cyclic group of order $z$, where $z$ divides $(q - 1)/d$ or $(q + 1)/d$;
3. a dihedral group of order $2z$ with $z \ge 2$ as in 2;
4. $A_4$ if $p > 2$ or $f$ is even, $S_4$ if $16$ divides $q^2 - 1$, and $A_5$ if $p = 5$ or $5$ divides $q^2 - 1$;
5. the group of the maps $x \mapsto sx + b$ with $s^t = 1$ and $b \in W$. Here $1 \le m \le f$, and $t$ divides $p^m - 1$ and $(q - 1)/d$. The set $W \subseteq \mathbb{F}_q$ is an additive subgroup of order $p^m$ with $sW = W$ for all these $s$;
6. $\mathrm{PSL}_2(p^m)$ if $m$ divides $f$, and $\mathrm{PGL}_2(p^m)$ if $2m$ divides $f$.
:::

The theorem is [@huppert1967, Hauptsatz II.8.27] and, in an older language, [@dickson1901, § 260]. It is not proved in this book, and no proof here uses it. For $q = 7$ the list agrees with @exr:pslq-subgroups-seven, where we find all subgroups by hand.

## A theorem of Galois

The group $\mathrm{PSL}_2(p)$ acts on $p + 1$ points, so it has subgroups of index $p + 1$. Can the index be smaller? Galois knew the answer in 1832. He wrote it in the letter to Chevalier on the evening before his duel, without a proof [@galois1846].

::: theorem thm:pslq-galois (Galois) {lean="none: not in Mathlib"}
Let $p \ge 5$ be a prime and $G = \mathrm{PSL}_2(p)$.

1. Each subgroup of $G$ other than $G$ has an index of at least $p$.
2. $G$ has a subgroup of index $p$ if and only if $p = 5$, $7$ or $11$.
:::

::: proof
*Plan of the proof.* Part 1 is a remark on factorials. For part 2 we extend the projective line to a larger field, where each element other than 1 of a subgroup $H$ of index $p$ has two fixed points. Then we count fixed points, as for the finite groups of rotations of a sphere.

*Part 1.* Let $H$ have the index $k > 1$. Then $G$ acts on the $k$ cosets of $H$ (@prop:act-coset-action). As $G$ is simple by @thm:pslq-simple, the action is faithful. So $|G|$ divides $k!$. As $p$ divides $|G|$, we get $k \ge p$.

*Part 2, the three groups.* For $p = 5$ the group $G \cong A_5$ contains $A_4$ with index 5. For $p = 7$ the group $G \cong \mathrm{GL}_3(2)$ is transitive on 7 nonzero vectors, and the stabilizer of a vector has index 7. For $p = 11$ see @ex:pslq-eleven.

*Part 2, two fixed points.* Now let $H$ be a subgroup of index $p$. Its order is $N = (p^2 - 1)/2$, which is not divisible by $p$. Let $Y$ be the projective line over the field $L = \mathbb{F}_{p^2}$. It contains $X$, and $G$ acts on $Y$, because the entries of the matrices lie in $\mathbb{F}_p \subset L$. Let $1 \ne h \in H$. As $p$ does not divide the order of $h$, @thm:pslq-partition says that $h$ has two fixed points in $X$ or none. In the first case these are all its fixed points in $Y$, because a matrix that is not scalar has at most two. In the second case the characteristic polynomial of the matrix is irreducible over $\mathbb{F}_p$. By the proof of that theorem it has two different roots in a field with $p^2$ elements. So each $h \ne 1$ in $H$ has exactly two fixed points in $Y$.

*Part 2, small stabilizers.* We show that $|H_y| \le (p + 1)/2$ for each $y \in Y$. If $y \in X$, then $H_y \cap U_y = 1$, because $p$ does not divide $|H|$. So $|H_y| \le |G_y : U_y| = (p - 1)/2$. If $y \notin X$, let $y$ be spanned by $v \in L^2$. For a matrix $M \in \mathrm{SL}_2(p)$ that fixes $y$ let $Mv = \lambda(M)v$ with $\lambda(M) \in L$. If we take the $p$-th power of all coordinates, we get $M\bar{v} = \lambda(M)^p\bar{v}$. As $y \notin X$, the vectors $v$ and $\bar{v}$ are linearly independent. So $\lambda$ is an injective homomorphism, and $1 = \det M = \lambda(M)^{p+1}$. Hence at most $p + 1$ matrices fix $y$. They contain $1$ and $-1$, and so $|G_y| \le (p + 1)/2$.

*Part 2, the count.* Let $O_1, \dots, O_r$ be the orbits of $H$ on the set of the points of $Y$ that are fixed by some $h \ne 1$ in $H$. Let $e_i \ge 2$ be the order of the stabilizer of a point in $O_i$, so $|O_i| = N/e_i$. We count the pairs $(h, y)$ with $1 \ne h \in H$ and $hy = y$ in two ways: $2(N - 1) = \sum_i (N/e_i)(e_i - 1)$. So
$$
2 - \frac{2}{N} = \sum_{i=1}^{r}\Bigl(1 - \frac{1}{e_i}\Bigr) .
$$ {#eq:pslq-two-fixed}
Here $N \ge 12$, so the left side is larger than 1 and smaller than 2. Each term on the right is at least $1/2$ and smaller than 1. So $r = 2$ or $r = 3$.

If $r = 2$, then $2/N = 1/e_1 + 1/e_2$ with $e_i \le N$. So $e_1 = e_2 = N$. But $e_i \le (p + 1)/2 < N$, a contradiction.

If $r = 3$, let $e_1 \le e_2 \le e_3$. Now $1/e_1 + 1/e_2 + 1/e_3 = 1 + 2/N > 1$, so $e_1 = 2$ and $e_2 \le 3$. For $e_2 = 2$ we get $N = 2e_3 \le p + 1$, but $N = (p + 1)(p - 1)/2 \ge 2(p + 1)$. So $e_2 = 3$ and $1/e_3 = 1/6 + 2/N$. Hence $e_3 = 3, 4, 5$ and $N = 12, 24, 60$. Then $p^2 = 2N + 1 = 25, 49, 121$, and $p = 5, 7, 11$.
:::

So for $p > 11$ the smallest index of a subgroup other than $G$ is $p + 1$. For $p = 11$ we must still find a subgroup.

::: example ex:pslq-eleven (A subgroup of index eleven)
Let $H$ be generated by the images of the two matrices
$$
R = \begin{pmatrix} 5 & 0 \\ 0 & 9 \end{pmatrix}, \qquad M = \begin{pmatrix} 1 & -2 \\ 1 & -1 \end{pmatrix}
$$
in $G = \mathrm{PSL}_2(11)$, that is, by $r(x) = 3x$ and $t(x) = (x - 2)/(x - 1)$. We have $t = (\infty\,1)(0\,2)(3\,6)(4\,8)(5\,9)(7\,10)$. The orbits of $r$ are $\{\infty\}$, $\{0\}$, the set $S = \{1, 3, 4, 5, 9\}$ of the nonzero squares and the set $\{2, 6, 7, 8, 10\}$ of the other numbers. So $H$ is transitive on the 12 points.

Now make a graph on the 12 points. Join $\infty$ to the nonzero squares, and $0$ to the numbers that are not squares. Join each nonzero square $x$ also to $5x, 6x, 8x, 9x$, and each number $x$ that is not a square also to $2x, 5x, 7x, 9x$. Each point has five neighbours. This is the graph of the corners and edges of an icosahedron. The map $r$ preserves the graph. So does $t$: for example the neighbours $1, 3, 4, 5, 9$ of $\infty$ go to $\infty, 6, 8, 9, 5$, and these are the neighbours of $1$. A test of this chapter checks all 30 edges.

An element of $H_\infty$ maps the neighbours of $\infty$ to themselves. The point $0$ is the only point other than $\infty$ that is no neighbour of $\infty$ and has no neighbour in common with it. So $H_\infty$ fixes $0$. By @eq:pslq-stabilizers $G_{0,\infty}$ has order 5, so $|H_\infty| = 5$ and $|H| = 12 \cdot 5 = 60$. The index of $H$ is $660/60 = 11$.

We also see which group $H$ is. The matrix $R^2M$ has trace $-1$, so $r^2t$ has order 3. In the abelian group $H/H'$ the image of $r^2t$ has an order that divides 3 and 10, so it is 1. Then the images of $r^2$ and $t$ are equal up to inversion, with orders dividing 5 and 2. So both are 1, and $H$ is perfect. A quotient of $H$ by a maximal normal subgroup is a nonabelian simple group of order at most 60. By @thm:tnsf-below-168 it is $A_5$, with 60 elements. So the normal subgroup is 1, and $H \cong A_5$.
:::

::: check chk:pslq-subgroups
1. How many cyclic groups of order 5 has $\mathrm{PSL}_2(9)$? To which kind do they belong?
2. The theorem of Galois leaves out $p = 2$ and $p = 3$. Do these groups have a subgroup of index $p$?
3. Where does the proof for $r = 2$ in @eq:pslq-two-fixed use that $H$ has index $p$?
:::
