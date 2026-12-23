---
title: Solutions
---

## Check yourself

::: answer chk:scc-opening
1. One class, since each translation takes two corners to two others. The sum is $4 \cdot 90° = 360°$.
2. The opposite face is turned by $36°$. A turn by $72°$ leaves this difference, so the pentagon does not fall on the other pentagon.
3. No. The curvatures are $\frac{1}{4}$ and $1$, and a local isometry keeps the curvature.
:::

::: answer chk:scc-killing-hopf
1. For $\exp_p$ to be defined on the whole ball $B$. An open disc in $\mathbb{R}^2$ has $K = 0$. It is not complete, so it is no quotient of $\mathbb{R}^2$ by such a group.
2. The first map $F$ is not defined at $-\bar{p}$.
3. Only $M_k^n$, the sphere of radius $1/\sqrt{k}$, since $\Gamma \cong \pi_1(M)$ is trivial.
:::

::: answer chk:scc-models
1. Infinitely many. The line is $\mathbb{H}^3 \cap U$ with $\dim U = 2$, and each linear subspace of dimension $3$ that contains $U$ gives a hyperplane.
2. $\cos c = \cos a \cos b$, the theorem of Pythagoras on the sphere.
3. By @eq:scc-angle-law $\cosh c = (\cos\frac{\pi}{4} + \cos^2\frac{\pi}{4})/\sin^2\frac{\pi}{4} = 1 + \sqrt{2}$.
:::

::: answer chk:scc-spherical
1. Only $S^4$. The dimension is even, and $\mathbb{R}P^4$ is not orientable.
2. No. The square of the rotation is the identity in the plane of $x_3$, $x_4$ and has fixed points on $S^3$, but it is not $1$.
3. No. Only $-1$ can have order $2$.
:::

::: answer chk:scc-lens
1. $L(8, 3) \cong L(8, 5)$, since $5 \equiv -3$. $L(8, 1)$ is not isometric to them, because $3 \not\equiv \pm 1$ modulo $8$.
2. Four. There are $120$ cells, $120 \cdot 12/2 = 720$ faces and $120 \cdot 30/3 = 1200$ edges. The Euler characteristic of $S^3$ is $0$, so there are $1200 - 720 + 120 = 600$ vertices. Each cell has $20$ corners, and $120 \cdot 20/600 = 4$.
3. The commutator subgroup of $Q_8$ is $\{1, -1\}$, not $Q_8$. The image $\rho(Q_8)$ is abelian. So $H_1 = Q_8/\{1, -1\} \cong (\mathbb{Z}/2)^2$.
:::

::: answer chk:scc-bieberbach
1. The quotient is not compact, since the distance from the axis stays the same.
2. In Step 1, where the commutators $h_i$ are finitely many elements, and in Step 3, where the translations by $(A - 1)^kc$ tend to $0$. Also in Step 4, for the index $m$.
3. $L = \mathbb{Z}^2$, spanned by $\alpha^2$ and $\beta$, with the index $2$.
:::

::: answer chk:scc-flat
1. $a = b = 1$, and the area is $\frac{1}{2}$.
2. The rectangular lattices. The point is $it$, where $t \ge 1$ is the ratio of the sides.
3. $1 = |v_1|^2\operatorname{Im} z$ with $|v_1| = \frac{1}{2}$. So $\operatorname{Im} z = 4$.
:::

::: answer chk:scc-hyperbolic
1. Two classes of three vertices. Each has the sum $3 \cdot 120° = 360°$, so the condition is satisfied. The result is a flat torus.
2. All four vertices are in one class, and $4 \cdot 90° = 360°$. So the condition is satisfied. The word is not orientable and $\chi = 1 - 2 + 1 = 0$, so the surface is a Klein bottle. For $aabbcc$ all six vertices are in one class, so the angle must be $60°$. Such a hexagon is in $\mathbb{H}^2$.
3. $\chi = 1 - 6 + 1 = -4$, so the genus is $3$. The angle is $\frac{2\pi}{12} = 30°$.
:::

::: answer chk:scc-computing
1. $\cosh\ell = 7$, so $\ell = 2.63392$.
2. No, since $m = 2$ is even.
3. $z = 5 + i$, and $z - 5 = i$ lies in $D$. It is the square lattice.
:::

## Exercises

::: solution exr:scc-volume
$\mathrm{vol}(S^3) = 2\pi^2$, so $\mathrm{vol}\,L(p, q) = \frac{2\pi^2}{p}$ and $\mathrm{vol}(\mathbb{R}P^3) = \pi^2$. By @thm:lgp-su2-so3 the element $\cos\frac{\theta}{2} + \sin\frac{\theta}{2}\,\mathbf{n}$ of $S^3$ belongs to the rotation by $\theta$. Its distance from $1$ is $\frac{\theta}{2}$, and from $-1$ it is $\pi - \frac{\theta}{2} \ge \frac{\theta}{2}$. So with $K = 1$ the rotation has the distance $\frac{\theta}{2}$ from $1$. All lengths must be doubled. The volume becomes $8\pi^2$, and $K = \frac{1}{4}$.
:::

::: solution exr:scc-area
1. By the theorem of Gauss and Bonnet $K \cdot \text{area} = 2\pi\chi = 4\pi(1 - g)$. So the area is $4\pi(g - 1)$ for $K = -1$ and $4\pi(g - 1)/|k|$ for $K = k$.
2. One triangle has the area $\pi - \frac{3\pi}{7} = \frac{4\pi}{7}$, and the surface has the area $8\pi$. So $N = 14$. Check: the triangles have $21$ edges and $14 \cdot 3/14 = 3$ vertices, and $3 - 21 + 14 = -4 = \chi$.
:::

::: solution exr:scc-seven
The classes of the units modulo $7$ under $q \mapsto -q$ and $q \mapsto q^{-1}$ are $\{1, 6\}$ and $\{2, 5, 4, 3\}$, because $2 \cdot 4 \equiv 1$ and $3 \cdot 5 \equiv 1$. By @prop:scc-lens-isometry there are two different spaces: $L(7, 1) \cong L(7, 6)$ and $L(7, 2) \cong L(7, 3) \cong L(7, 4) \cong L(7, 5)$.
:::

::: solution exr:scc-spherical-triangle
1. If $\alpha + \beta \ge \pi$, the claim is true since $\gamma > 0$. Otherwise $\cos c < 1$ and @eq:scc-angle-law give $\cos\gamma < -\cos\alpha\cos\beta + \sin\alpha\sin\beta = \cos(\pi - \alpha - \beta)$. The cosine decreases on $[0, \pi]$, so $\gamma > \pi - \alpha - \beta$.
2. By @thm:lgb-girard the area is $3 \cdot \frac{2\pi}{3} - \pi = \pi$. Four such triangles fill the sphere, whose area is $4\pi$. They are the faces of a tetrahedron, projected to the sphere from its centre. The side has $\cos c = (-\frac{1}{2} + \frac{1}{4})/\frac{3}{4} = -\frac{1}{3}$, so $c = 1.91063$, or $109.47°$.
:::

::: solution exr:scc-hyperboloid
Let $p \in \mathbb{H}^2$ be the vertex with the angle $\gamma$, and let $u$, $v$ be the unit vectors at $p$ along the sides. By @eq:rgeo-models the other vertices are $x = \cosh a\,p + \sinh a\,u$ and $y = \cosh b\,p + \sinh b\,v$. Two points $x$ and $y = \cosh t\,x + \sinh t\,w$ of a geodesic have $\langle x, y \rangle = -\cosh t$. So $\cosh c = -\langle x, y \rangle$. With $\langle p, p \rangle = -1$, $\langle p, u \rangle = \langle p, v \rangle = 0$ and $\langle u, v \rangle = \cos\gamma = 1 - 2\sin^2\frac{\gamma}{2}$ we get
$$ \cosh c = \cosh a\cosh b - \sinh a\sinh b\cos\gamma = \cosh(a - b) + 2\sinh a\sinh b\sin^2\tfrac{\gamma}{2} . $$
Put $\cosh t = 1 + 2\sinh^2\frac{t}{2}$ on both sides, subtract $1$ and divide by $2$.
:::

::: solution exr:scc-orientable
Let $n$ be odd and $A \in O(n+1)$ with $\det A = -1$. Since $n + 1$ is even,
$$ \det(A - 1) = \det A\,\det(1 - A^T) = -\det(1 - A) = -\det(A - 1) . $$
So $\det(A - 1) = 0$, and $A$ has a fixed point on $S^n$. Hence $\Gamma$ contains no such $A$, and $\Gamma \subset SO(n+1)$. The elements of $\Gamma$ keep the orientation of $S^n$, so $S^n/\Gamma$ has an orientation. This is part 2 of @thm:svar-synge for $K = 1$.
:::

::: solution exr:scc-rpn
Each $A \in O(n+1)$ commutes with $-1$, so it induces an isometry of $\mathbb{R}P^n$. This gives a homomorphism from $O(n+1)$ to the isometry group. It is onto, because by the proof of @thm:scc-killing-hopf each isometry of the quotient lifts to an isometry of $S^n$. Let $A$ induce the identity. Then $Ax = \pm x$ for each $x \in S^n$, and the sign is constant because $S^n$ is connected. So $A = \pm 1$, and the kernel is $\{1, -1\}$.

For even $n$ the matrix $-1$ has the determinant $-1$. So each class $\{A, -A\}$ contains exactly one element of $SO(n+1)$, and $SO(n+1) \to O(n+1)/\{1, -1\}$ is an isomorphism.
:::

::: solution exr:scc-even-order
1. For $g \ne 1$ the Lefschetz number $L(g) = \sum_k (-1)^k\operatorname{tr}\big(g \mid H_k(X; \mathbb{Q})\big)$ is $0$ by @prop:lef-free-action, and $L(1) = \chi(X)$. So
$$ \frac{\chi(X)}{|G|} = \frac{1}{|G|}\sum_{g \in G} L(g) = \sum_k (-1)^k\,\frac{1}{|G|}\sum_{g \in G}\operatorname{tr}\big(g \mid H_k(X; \mathbb{Q})\big) = \sum_k (-1)^k\dim H_k(X; \mathbb{Q})^G , $$
which is an integer.
2. $\chi(S^n) = 2$ and $\chi(S^n \times S^n) = 4$. So $|G|$ divides $2$ and $4$. The homeomorphism of order $2$ of $S^n$ need not be $-1$ here, since no isometry is assumed.
3. The four maps $(x, y) \mapsto (\pm x, \pm y)$ are isometries. Each of them except $1$ changes $x$ to $-x$ or $y$ to $-y$, so it has no fixed point.
:::

::: solution exr:scc-klein-group
1. $\alpha^{-1}(x, y) = (x - \frac{a}{2}, -y)$, so $\alpha\beta\alpha^{-1}(x, y) = \alpha(x - \frac{a}{2}, -y + b) = (x, y - b) = \beta^{-1}(x, y)$. So $\alpha\beta = \beta^{-1}\alpha$ and $\alpha^{-1}\beta = \beta^{-1}\alpha^{-1}$. With these rules all powers of $\alpha$ move to the right. The map $\beta^l\alpha^m$ is $(x, y) \mapsto (x + \frac{ma}{2}, (-1)^my + lb)$, so it determines $l$ and $m$.
2. $\alpha^2$ and $\beta$ are the translations by $(a, 0)$ and $(0, b)$. They generate the translations by a lattice. These are the elements $\beta^l\alpha^m$ with even $m$, so the index is $2$.
3. $\alpha$ and $\beta^2$ are the generators of $K_{a,2b}$. The elements of $\langle \alpha, \beta^2 \rangle$ are the $\beta^l\alpha^m$ with even $l$, so the index is $2$. So $K_{a,2b}$ covers $K_{a,b}$ with two sheets, and the Klein bottle covers itself as a topological space.
:::

::: solution exr:scc-quaternion
1. $\mathrm{vol}(M) = \frac{2\pi^2}{8} = \frac{\pi^2}{4}$. Since $iji^{-1}j^{-1} = -1$, the commutator subgroup of $Q_8$ is $\{1, -1\}$, so $H_1(M) \cong (\mathbb{Z}/2)^2$. A multiplication from the right by a unit quaternion commutes with the multiplications from the left, so it induces an isometry of $M$. On $S^3$ these maps are transitive, so they are transitive on $M$.

2. As in @thm:scc-killing-hopf the isometries of $M$ are induced by the $\psi \in O(4)$ that normalize the group of the maps $\lambda_g(x) = gx$, $g \in Q_8$. For $\psi(x) = pxq^{-1}$ we have $\psi\lambda_g\psi^{-1} = \lambda_{pgp^{-1}}$. So $p$ must lie in $N = \{p : pQ_8p^{-1} = Q_8\}$, and $q$ is free. For $\psi(x) = p\bar{x}q^{-1}$ a computation gives $\psi\lambda_g\psi^{-1}(x) = x\,qg^{-1}q^{-1}$. If this is $\lambda_h$, then $x = 1$ gives $h = qg^{-1}q^{-1}$, and $hx = xh$ for all $x$, so $h = \pm 1$. This is false for $g = i$. So these $\psi$ do not occur.

A map $x \mapsto pxq^{-1}$ induces the identity of $M$ exactly if it is one of the $\lambda_g$. Then $x = 1$ gives $g = pq^{-1}$, and $gx = pxq^{-1}$ for all $x$ gives $qx = xq$, so $q = \pm 1$ and $p \in Q_8$. So the isometry group is $(N \times S^3)/(Q_8 \times \{1, -1\}) \cong N/Q_8 \times SO(3)$.

The element $p$ is in $N$ exactly if $\rho(p)$ maps the three coordinate axes to themselves in some order. So $\rho(N)$ is the group of the $24$ rotations of the cube, and $|N| = 48$. The group $N/Q_8$ has $6$ elements. It acts on the three axes. An element that keeps each axis is in $\rho(Q_8)$, so the action is injective and $N/Q_8 \cong S_3$.
:::

::: solution exr:scc-noncompact
$M = \mathbb{R}^2/\Gamma$, and $\Gamma$ is discrete and acts freely. Let $L$ be the group of its translations. If $L$ had two independent translations, the quotient would be compact. So $L$ is trivial or generated by one translation $t \ne 1$. As in the proof of @prop:scc-flat-surfaces, the other elements of $\Gamma$ are glide reflections, and the square of a glide reflection is a translation that is not $1$.

If $L = 1$, then $\Gamma = 1$ and $M$ is the plane. If $\Gamma = L \ne 1$, then $M$ is the cylinder with $c$ the length of $t$. Otherwise let $\gamma(x, y) = (x + s, -y)$ be in $\Gamma$. Then $\gamma^2 \in L$ is along the $x$-axis, so $L$ consists of the translations by the multiples of some $(c', 0)$, and $2s \in c'\mathbb{Z}$. If $s \in c'\mathbb{Z}$, then a translation of $L$ times $\gamma$ has fixed points. So $s \in \frac{c'}{2} + c'\mathbb{Z}$, and after a change of $\gamma$ by $L$ we have $s = \frac{c'}{2}$. Then $\gamma^2$ generates $L$, and $\Gamma = L \cup L\gamma = \langle\gamma\rangle$. So $M$ is the Möbius band with $c = \frac{c'}{2}$.

The plane retracts to a point. In the other cases the maps $f_t(x, y) = (x, (1 - t)y)$, $0 \le t \le 1$, commute with $\Gamma$. So they define a deformation retraction of $M$ onto the image of the line $y = 0$, a closed geodesic of the length $c$.
:::

::: solution exr:scc-hw-homology
We write $H_1$ additively. The proof of @prop:scc-hantzsche-wendt gives $2[e_i] = 0$, $2[a] = [e_1]$, $2[b] = [e_2]$, $2[c] = [e_3]$ and $[a] + [b] = -[e_3] + [c] = -[c]$. So $[a]$ and $[b]$ generate $H_1$, and both have an order that divides $4$. Hence $H_1$ is a quotient of $(\mathbb{Z}/4)^2$.

Now define $f \colon \Gamma \to \mathbb{Z}/4$ by $f(vw) = 2(v_1 + v_3) + f(w)$ for $v \in \mathbb{Z}^3$ and $w \in \{1, a, b, c\}$, with $f(1) = 0$, $f(a) = 1$, $f(b) = 0$ and $f(c) = -1$. The rotation parts change only signs of $v$, and $2 = -2$ in $\mathbb{Z}/4$. So $f(wv) = f(vw)$, and it is enough to check the products of $a$, $b$, $c$:

| Product | $a^2$ | $b^2$ | $c^2$ | $ab$ | $ba$ | $ac$ | $ca$ | $bc$ | $cb$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Translation $v$ | $e_1$ | $e_2$ | $e_3$ | $(0,0,-1)$ | $(-1,1,0)$ | $(1,0,-1)$ | $(0,-1,0)$ | $(-1,0,0)$ | $(0,-1,1)$ |
| Element $w$ | $1$ | $1$ | $1$ | $c$ | $c$ | $b$ | $b$ | $a$ | $a$ |
| $f$ | $2$ | $0$ | $2$ | $1$ | $1$ | $0$ | $0$ | $-1$ | $-1$ |

In each column the last row is the sum of the values of the two factors. So $f$ is a homomorphism. The cyclic change $x \to y \to z \to x$ of the coordinates takes $a$ to $b$, $b$ to $c$ and $c$ to $a$. So there is also a homomorphism $f'$ with $f'(b) = 1$, $f'(c) = 0$ and $f'(a) = -1$. The map $(f, f')$ takes $a$ to $(1, -1)$ and $b$ to $(0, 1)$, so it is onto $(\mathbb{Z}/4)^2$. Hence $H_1 \cong (\mathbb{Z}/4)^2$.
:::

::: solution exr:scc-opposite
Let $s_j = v_jv_{j+1}$, modulo $N$. The translation takes $s_{j+N/2}$ to $s_j$ and $v_{j+N/2}$ to $v_{j+1}$. So $v_i$ is glued to $v_{i - (N/2 - 1)}$, and the number of classes is the greatest common divisor of $\frac{N}{2} - 1$ and $N$. It is that of $\frac{N}{2} - 1$ and $2$, because $N = 2(\frac{N}{2} - 1) + 2$. The pairings by translations give an orientable word.

1. $\frac{N}{2} - 1 = 2g - 1$ is odd, so there is one class, and the angle is $\frac{2\pi}{4g} = \frac{\pi}{2g}$. By @eq:scc-regular $\cosh R = \cot^2\frac{\pi}{4g}$. Further $\chi = 1 - 2g + 1$, so the genus is $g$.
2. $\frac{N}{2} - 1 = 2g$ is even, so there are two classes, each with $2g + 1$ vertices. The angle is $\frac{2\pi}{2g + 1}$. Further $\chi = 2 - (2g + 1) + 1 = 2 - 2g$, so the genus is $g$. For $g = 1$ the angle is $120°$, and we have the hexagon of $\mathbb{R}^2$ and a flat torus.
:::

::: solution exr:scc-seifert-weber
The neighbours of $1$ are $0$, $2$, $5$, $3'$, $4'$, and those of the other faces $2, \dots, 5$ come from this by steps in the cycle $1, 2, 3, 4, 5$. We use the direction of the turn for which the gluing $0' \to 0$ takes the edge with the neighbour $2'$ to the edge with the neighbour $1$. Then it takes $(i + 1)'$ to $i$. The gluing $1' \to 1$ takes the neighbours $0', 2', 3, 4, 5'$ of $1'$ to the neighbours $2, 4', 5, 3', 0$ of $1$. The other gluings come by steps in the cycle. The other direction of the turn is the mirror image.

Write $fg$ for the edge between the faces $f$ and $g$. Cross the second face each time. We get the chain
$$ 01 \to 1'5' \to 53' \to 32 \to 2'0' \to 01 , $$
so these five edges are one class. The steps in the cycle give four more classes of this form. They contain the five edges $0i$, the five edges $0'i'$, the five edges $i(i+1)$, the five edges $i'(i+1)'$, and five of the ten edges $ij'$. The other five are the last class
$$ 13' \to 35' \to 52' \to 24' \to 41' \to 13' . $$
The program `Dodecahedron` finds the same numbers. By @thm:scc-gluing the result $X$ is a closed manifold of dimension $3$, so $\chi(X) = 0$ by @thm:pdual-closed. It has one cell of dimension $3$, six faces and six edges. So the number $V$ of vertices satisfies $V - 6 + 6 - 1 = 0$, and $V = 1$.
:::

::: solution exr:scc-buser
Let $\mu = |A - 1| \le \frac12$. The matrix $(A - 1)^T(A - 1) = 2 - A - A^T$ is symmetric and commutes with $A$. $E$ is its eigenspace for the greatest eigenvalue $\mu^2$. So $A$ keeps $E$ and $E^\perp$, and there is a $\mu' < \mu$ with $|(A - 1)x| \le \mu'|x|$ on $E^\perp$. Choose $\eta > 0$ with $\eta < \frac{1}{12}(\mu - \mu')$. In particular $\eta < \frac{1}{24}$. Write $b = b' + b''$ with $b' \in E$ and $b'' \in E^\perp$.

Let $S$ be the set of the $h \in \Gamma$ with $|B - 1| \le \eta$ and $|b''| < |b'|$. By Step 2 with a unit vector $u \in E$ it is not empty. Since $\Gamma$ is discrete, there is an $h \in S$ with the least $|b|$, and $b \ne 0$. Let $[g, h]$ have the parts $C$ and $c$. By @eq:scc-commutator $|C - 1| \le 2\mu\eta \le \eta$. By @eq:scc-commutator-shift $c = (A - 1)b + e$ with $|e| \le \eta|a| + 2\mu\eta(|a| + |b|)$. If $B = 1$, then $e = 0$. If $B \ne 1$, then $h$ also has a small rotation part that is not $1$, so $|a| \le |b|$ by the choice of $g$, and $|e| \le 3\eta|b|$. In both cases
$$ |c'| - |c''| \ge \mu|b'| - \mu'|b''| - 2|e| \ge (\mu - \mu')|b'| - 6\eta|b| \ge (\mu - \mu' - 12\eta)|b'| > 0 , $$
because $|b| \le \sqrt{2}\,|b'| \le 2|b'|$. So $[g, h] \in S$. But $|c| \le (\frac12 + 3\eta)|b| < |b|$, a contradiction to the choice of $h$.

So each element with $|A - 1| \le \frac12$ is a translation. This proof uses two shortest elements and one commutator, and no lemma on commuting matrices. The proof of the text uses many commutators, shows first that small rotation parts commute, and needs $|A - 1| < \frac14$. When you read the paper, look for three things: which rotations count as small, which element is chosen as the shortest, and where the compact quotient is used.
:::

::: solution exr:scc-wolf
The groups are, up to isomorphism, the following ones and their direct products with a cyclic group $\mathbb{Z}/m$ whose order is prime to the order of the group.

1. The trivial group. With the factor $\mathbb{Z}/m$ it gives all cyclic groups.
2. The groups $Q_{4n}$, $n \ge 2$, of order $4n$, generated by $e^{i\pi/n}$ and $j$ in $SU(2)$.
3. The preimages $\mathcal{T}^*$, $\mathcal{O}^*$, $\mathcal{I}^*$ in $SU(2)$ of the rotation groups of the tetrahedron, the cube and the icosahedron, of the orders $24$, $48$ and $120$.
4. The groups $D_{2^k(2n+1)} = \langle x, y \mid x^{2^k} = y^{2n+1} = 1,\ xyx^{-1} = y^{-1} \rangle$ with $k \ge 3$ and $n \ge 1$.
5. The groups $T'_{8 \cdot 3^r}$ with $r \ge 2$. They are generated by $Q_8$ and an element $z$ of order $3^r$ with $ziz^{-1} = j$, $zjz^{-1} = k$, $zkz^{-1} = i$.

That the list is complete is the theorem in the source. We check the actions. The map $x \mapsto pxq$ with unit quaternions $p$, $q$ has a fixed point $x$ exactly if $p = xq^{-1}x^{-1}$, that is, if $\operatorname{Re} p = \operatorname{Re} q$. Then $p$ and $q$ have the same order.

*Groups 1 to 3* are subgroups of $SU(2)$ and act by multiplication from the left.

*Group 4.* Let $y$ act by $p = e^{2\pi i/(2n+1)}$ from the left, and $x$ by $p = j$ from the left and $q = e^{2\pi i/2^k}$ from the right. The relations hold, since $j^{2^k} = 1$ for $k \ge 2$. Consider $y^sx^t$. If $t$ is odd, then $p$ is orthogonal to $1$ and has the order $4$, but $q$ has the order $2^k \ge 8$. If $t$ is even, then $p = \pm e^{2\pi is/(2n+1)}$ and the order of $q$ is a power of $2$. If the orders are equal, then $p = \pm 1$, so $q = p$. Now $p = (-1)^{t/2}$, and $q = e^{2\pi it/2^k}$. If $q = 1$, then $2^k$ divides $t$, and the element is $1$. If $q = -1$, then $t$ is an odd multiple of $2^{k-1}$, so $\frac{t}{2}$ is even and $p = 1$, a contradiction. So the action is free, and it is faithful.

*Group 5.* Let $Q_8$ act from the left. Let $z$ act by $p = -\frac{1}{2}(1 + i + j + k)$ from the left, which has the order $3$ and gives $pip^{-1} = j$, $pjp^{-1} = k$, $pkp^{-1} = i$, and by $q = e^{2\pi i/3^r}$ from the right. Consider $hz^t$ with $h \in Q_8$. If $3$ does not divide $t$, then $p \in \mathcal{T}^*$ has the order $3$ or $6$, and $q$ has the order $3^r \ge 9$. If $3$ divides $t$, then $p = h$ has the order $1$, $2$ or $4$, and the order of $q$ is a power of $3$. So both are $1$, and the element is $1$.

*The factor* $\mathbb{Z}/m$ acts by $e^{2\pi i/m}$ from the right. This commutes with the other maps, because their right factors are complex numbers. For a product of $g$ and an element of $\mathbb{Z}/m$ we compare $p$ with $qq'$, where $q'$ is an $m$-th root of $1$. The orders of $p$ and $q$ are prime to $m$. So equal orders of $p$ and $qq'$ give $q' = 1$, and then $g$ has a fixed point, so $g = 1$.
:::

::: solution exr:scc-words
Use `Lengths(8)` of the package `examples/G8/spaceforms`. It runs over $8(1 + 7 + \dots + 7^7) = 7\,686\,400$ words. The numbers $\alpha$ and $\beta/\sqrt{u}$ of @prop:scc-octagon-lengths are kept as integer combinations of $1, \varepsilon, \varepsilon^2, \varepsilon^3$, so equal lengths are recognized exactly.

| $(m, n)$ | $\ell$ | letters | | $(m, n)$ | $\ell$ | letters |
| --- | --- | --- | --- | --- | --- | --- |
| $(1, 1)$ | $3.05714$ | $1$ | | $(9, 6)$ | $7.10738$ | $4$ |
| $(3, 2)$ | $4.89690$ | $2$ | | $(9, 7)$ | $7.26316$ | $4$ |
| $(5, 3)$ | $5.82807$ | $2$ | | $(11, 8)$ | $7.59569$ | $4$ |
| $(5, 4)$ | $6.11428$ | $2$ | | $(13, 9)$ | $7.88069$ | $3$ |
| $(7, 5)$ | $6.67201$ | $3$ | | $(15, 10)$ | $8.13008$ | $4$ |

By @prop:scc-octagon-lengths each length belongs to a pair with $m$ odd and $|m - n\sqrt{2}| \le 1$. The function `Candidates` lists these pairs in the order of $m + n\sqrt{2}$. The ten pairs of the table are its first ten, and each occurs. So the list has no gap. Words of at most $4$ letters are already enough. The length $6.11428$ is twice the least one: it is the least geodesic run twice.
:::

::: solution exr:scc-lean
From $AA^T = 1$ we get $A - 1 = A(1 - A)^T$. The determinant of a transpose is the same, and a matrix of size $3$ has $\det(-X) = -\det X$.

```lean
open Matrix in
example (A : Matrix (Fin 3) (Fin 3) ℝ) (h : A * Aᵀ = 1) (hd : A.det = 1) :
    (A - 1).det = 0 := by
  have h₁ : A - 1 = A * (1 - A)ᵀ := by
    rw [transpose_sub, transpose_one, mul_sub, mul_one, h]
  have h₂ : (A - 1).det = (1 - A).det := by
    conv_lhs => rw [h₁, det_mul, hd, one_mul, det_transpose]
  have h₃ : (1 - A).det = -(A - 1).det := by
    rw [← neg_sub A 1, det_neg]
    norm_num
  linarith
```
:::
