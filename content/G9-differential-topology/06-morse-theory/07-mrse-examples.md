---
title: Four manifolds
---

One function with a short formula can give the homology of a manifold of high dimension. We compute with quadratic functions on projective spaces, with a trace on $SO(3)$ and with a height on sphere bundles.

## Projective spaces

::: example ex:mrse-cpn (Complex projective space)
On $\mathbb{C}P^n$ use representatives $z = (z_0, \dots, z_n)$ with $\sum |z_j|^2 = 1$. The function
$$ f([z]) = \sum_{j=0}^{n} j \, |z_j|^2 $$ {#eq:mrse-cpn}
does not depend on the representative. Where $z_k \neq 0$ we can choose the representative with $z_k > 0$. Then the $z_j$ with $j \neq k$ are $n$ complex coordinates on the open set $z_k \neq 0$, with values in the open unit ball. From $|z_k|^2 = 1 - \sum_{j \neq k} |z_j|^2$ we get
$$ f = k + \sum_{j \neq k} (j - k) \, |z_j|^2 . $$ {#eq:mrse-cpn-chart}
In this chart the only critical point is the origin, that is, the point $p_k$ with $z_k = 1$. It is nondegenerate, and the $k$ coordinates with $j < k$ give $2k$ negative directions. The charts cover $\mathbb{C}P^n$. So $f$ is a Morse function with $n + 1$ critical points of the indices $0, 2, \dots, 2n$. By @cor:mrse-lacunary
$$ H_{2k}(\mathbb{C}P^n; \mathbb{Z}) \cong \mathbb{Z} \quad \text{for } 0 \leq k \leq n , $$
and all other homology is $0$. This agrees with @prop:cell-cpn, but here we have not looked at any attaching map. @fig:mrse-cp2 shows the case $n = 2$.
:::

::: figure fig:mrse-cp2 {fig=g9-mrse-cp2 width=0.62}
The image of $\mathbb{C}P^2$ under $(|z_0|^2, |z_1|^2, |z_2|^2)$ is a triangle, and $f = |z_1|^2 + 2|z_2|^2$ is an affine function on it. The dotted lines are its levels. The index at a corner is twice the number of edges that go down from it.
:::

::: example ex:mrse-rpn (Real projective space)
The same formulas with real $x_j$ in place of $z_j$ give a Morse function on $\mathbb{R}P^n$. Now the coordinates with $j < k$ give $k$ negative directions. So there is one critical point of each index $0, 1, \dots, n$, and the principle of the gap says nothing. All $c_k$ are $1$.

Take $n = 2$. Over $\mathbb{Z}/2$ the Betti numbers of $\mathbb{R}P^2$ are $1, 1, 1$ (@prop:coh-rp2), so $f$ is perfect. Over $\mathbb{Q}$ they are $1, 0, 0$ by @prop:cell-rpn, and
$$ (1 + t + t^2) - 1 = (1 + t) \, t . $$
So the boundary of the $2$-cell is $0$ modulo $2$ but not $0$ over $\mathbb{Q}$: it runs twice through the $1$-cell. No Morse function on $\mathbb{R}P^2$ is perfect over $\mathbb{Q}$, since each has at least three critical points.
:::

In both examples we may replace the coefficients $0, 1, \dots, n$ by any different real numbers $a_0, \dots, a_n$. Then the index of $p_k$ is the number of $j$ with $a_j < a_k$, times two in the complex case.

## The rotation group

::: example ex:mrse-so3 (A trace on SO(3))
Let $D = \operatorname{diag}(1, 2, 3)$ with the entries $d_1, d_2, d_3$, and let $f(X) = \operatorname{tr}(DX)$ on $SO(3)$. For a skew-symmetric matrix $A$ the curve $X\exp(tA)$ runs in $SO(3)$, and each tangent vector at $X$ is the velocity $XA$ of such a curve.

*Critical points.* The derivative $\operatorname{tr}(DXA)$ is $0$ for all skew-symmetric $A$ exactly if $S = DX$ is symmetric. Then $S^2 = SS^T = DXX^TD = D^2$. So $S$ commutes with $D^2 = \operatorname{diag}(1, 4, 9)$, and therefore $S$ is diagonal. Hence $X = D^{-1}S = \operatorname{diag}(e_1, e_2, e_3)$ with $e_i = \pm 1$ and $e_1e_2e_3 = 1$. There are four such matrices.

*Indices.* At such an $X$ we have, by @eq:mrse-second-derivative for the curve $X\exp(tA)$ with $A = (a_{ij})$,
$$ \operatorname{Hess}_X f(XA, XA) = \operatorname{tr}(DXA^2) = -\sum_{i < j} (d_ie_i + d_je_j) \, a_{ij}^2 . $$ {#eq:mrse-so3}
For $i < j$ the sign of $d_ie_i + d_je_j$ is $e_j$, since $d_j > d_i$. So the index is the number of pairs $i < j$ with $e_j = 1$.

| $(e_1, e_2, e_3)$ | $(1, -1, -1)$ | $(-1, 1, -1)$ | $(-1, -1, 1)$ | $(1, 1, 1)$ |
| --- | --- | --- | --- | --- |
| Value | $-4$ | $-2$ | $0$ | $6$ |
| Index | $0$ | $1$ | $2$ | $3$ |

So $SO(3)$ is homotopy equivalent to a complex with one cell in each of the dimensions $0, 1, 2, 3$.

*The same function again.* By @thm:lgp-su2-so3 the unit quaternions $q = q_0 + q_1i + q_2j + q_3k$ map onto $SO(3)$, and $q$ and $-q$ have the same image. The diagonal entries of the rotation matrix are $q_0^2 + q_1^2 - q_2^2 - q_3^2$ and the two similar terms. So
$$ f = 6q_0^2 - 4q_1^2 - 2q_2^2 + 0 \cdot q_3^2 . $$
This is the function of @ex:mrse-rpn on $\mathbb{R}P^3 = SO(3)$ with four different coefficients. The homology in the degrees $0$ to $3$ is $\mathbb{Z}$, $\mathbb{Z}/2$, $0$, $\mathbb{Z}$ by @prop:cell-rpn.
:::

## Sphere bundles over the 4-sphere

Let $\mathbb{H}$ be the quaternions and $S^3 \subset \mathbb{H}$ the unit quaternions. For integers $h$ and $j$ take two copies of $\mathbb{H} \times S^3$ and glue them for $u \neq 0$ by
$$ (u, v) \sim (u', v') = \left( \frac{u}{|u|^2} , \ \frac{u^h v u^j}{|u|^{h+j}} \right) . $$ {#eq:mrse-milnor-bundle}
The first coordinates give $S^4$, two copies of $\mathbb{R}^4$ with the change of coordinates $u \mapsto u/|u|^2$. So the result $M_{h,j}$ is a bundle over $S^4$ with the fibre $S^3$, a closed manifold of dimension $7$. Chapter 10 studies the case $h + j = 1$.

::: example ex:mrse-s3-bundles (The case $h + j = 0$)
Now $v' = u^hvu^{-h}$ has the same real part as $v$. So
$$ f = 2\operatorname{Re}(v) + \frac{1 - |u|^2}{1 + |u|^2} = 2\operatorname{Re}(v') - \frac{1 - |u'|^2}{1 + |u'|^2} $$ {#eq:mrse-bundle-function}
is a smooth function on $M_{h,-h}$. In each copy it is a sum of a function of $u$ and a function of $v$. The height $\operatorname{Re}(v)$ on $S^3$ has the critical points $-1$ of index $0$ and $1$ of index $3$. The second term has in each copy the origin as its only critical point, a nondegenerate maximum in the first copy and a minimum in the second. So there are four critical points.

| Point | $u' = 0$, $v' = -1$ | $u = 0$, $v = -1$ | $u' = 0$, $v' = 1$ | $u = 0$, $v = 1$ |
| --- | --- | --- | --- | --- |
| Value | $-3$ | $-1$ | $1$ | $3$ |
| Index | $0$ | $4$ | $3$ | $7$ |

The indices $3$ and $4$ differ by $1$, so we must find the boundary map $\partial_4 \colon \mathbb{Z} \to \mathbb{Z}$. The point of index $4$ has the lower value. So its cell is attached when only the $0$-cell is there, and $\partial_4 = 0$. The bundle gives a second proof. The points with $v = 1$ and $v' = 1$ form a copy of $S^4$, a section of the bundle. So the projection $M_{h,-h} \to S^4$ has a right inverse, and $H_4(M_{h,-h}) \to H_4(S^4) = \mathbb{Z}$ is surjective. Hence $\partial_4$ is not injective, so it is $0$. It follows that $H_k(M_{h,-h}; \mathbb{Z})$ is $\mathbb{Z}$ for $k = 0, 3, 4, 7$ and $0$ for all other $k$, the same groups as for $S^3 \times S^4$. The function is perfect over each field.
:::

For $h + j \neq 0$ the real parts of $v$ and $v'$ are different, and @eq:mrse-bundle-function has no meaning. Section 10.3 has another function for $h + j = 1$, with only two critical points. By @thm:mrse-reeb those manifolds are homeomorphic to $S^7$, and Section 10.4 shows that some of them are not diffeomorphic to it.

## A manifold of infinite dimension

Morse's own subject was not the height on a surface. He studied the paths between two points $p$ and $q$ of a complete Riemannian manifold $M$, with the integral of $|\gamma'(t)|^2$ as the function. Its critical points are the geodesics from $p$ to $q$. The index of a geodesic is finite. It is the number of points in its interior that are conjugate to $p$ along it, counted with multiplicity. Let $q$ be a point that is not conjugate to $p$ along any geodesic. Then the space of paths has the homotopy type of a CW complex with one cell of dimension $\lambda$ for each geodesic of index $\lambda$ [@milnor1963, Part III]. We state this without a proof, and we do not use it.

Bott applied the theory to paths in the group $SU(2m)$ from $I$ to $-I$. The shortest geodesics form a Grassmannian, and all other geodesics have a large index. The result is a periodicity theorem for the unitary groups: for $n$ large compared with $i$ the group $\pi_i(U(n))$ depends only on the parity of $i$. It is $0$ for even $i$ and $\mathbb{Z}$ for odd $i$ [@bott1959]. We do not prove this.

::: check chk:mrse-examples
1. Which indices do the three critical points of $5|z_0|^2 - |z_1|^2 + 2|z_2|^2$ on $\mathbb{C}P^2$ have?
2. Find the critical points of $\operatorname{tr} X$ on $SO(3)$. Is it a Morse function?
3. Compute $\chi(M_{h,-h})$ from the table of indices. Which theorem of Chapter 4 gives the same number for each closed manifold of dimension $7$?
:::
